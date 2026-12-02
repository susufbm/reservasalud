"""Pruebas unitarias de los casos de uso: sin base de datos, sin red, sin reloj real."""

from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.citas import CancelarCita, ReservarCita
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    OperacionNoPermitida,
    SinDisponibilidad,
)
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2026, 11, 23, 9, 0)  # lunes
LUNES_10 = "2026-11-30T10:00:00"


@pytest.fixture
def repo():
    return RepositorioEnMemoria()


@pytest.fixture
def espia():
    return NotificadorEspia()


@pytest.fixture
def reservar(repo, espia):
    return ReservarCita(repo, espia, RelojFijo(AHORA))


def test_reserva_asigna_primer_profesional_libre_y_notifica(reservar, espia):
    cita = reservar("Paciente Uno", "600 111 222", "dermatologia", LUNES_10)
    assert (cita.id, cita.profesional.nombre) == (1, "Dr. Pablo Santos")
    assert cita.fin == datetime(2026, 11, 30, 10, 30)
    assert espia.enviados == [
        (
            "600111222",
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
            " con Dr. Pablo Santos. Ref. 1",
        )
    ]


def test_segunda_reserva_a_la_misma_hora_va_al_siguiente(reservar):
    reservar("A", "600111222", "dermatologia", LUNES_10)
    assert reservar("B", "600111333", "dermatologia", LUNES_10).profesional.id == 5


def test_sin_profesionales_libres_lanza_sin_disponibilidad_y_no_notifica(reservar, espia):
    reservar("A", "600111222", "dermatologia", LUNES_10)
    reservar("B", "600111333", "dermatologia", LUNES_10)
    with pytest.raises(SinDisponibilidad):
        reservar("C", "600111444", "dermatologia", LUNES_10)
    assert len(espia.enviados) == 2


@pytest.mark.parametrize(
    "antelacion",
    [timedelta(hours=24, minutes=1), timedelta(hours=24)],
    ids=["24h_y_1min", "24h_exactas"],
)
def test_cancelar_con_24h_o_mas_se_permite(reservar, repo, espia, antelacion):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)
    cancelar = CancelarCita(repo, espia, RelojFijo(cita.inicio - antelacion))
    cancelar(cita.id)
    assert repo.obtener(cita.id).estado == "cancelada"
    assert espia.enviados[-1][1] == "Cita cancelada"


def test_cancelar_con_menos_de_24h_se_rechaza(reservar, repo, espia):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)
    reloj = RelojFijo(cita.inicio - timedelta(hours=23, minutes=59))
    cancelar = CancelarCita(repo, espia, reloj)
    with pytest.raises(OperacionNoPermitida, match="24 horas"):
        cancelar(cita.id)
    assert repo.obtener(cita.id).estado == "activa"


def test_cancelar_cita_inexistente_lanza_cita_no_encontrada(repo, espia):
    cancelar = CancelarCita(repo, espia, RelojFijo(AHORA))
    with pytest.raises(CitaNoEncontrada):
        cancelar(99)
    assert espia.enviados == []


def test_cancelar_cita_pasada_lanza_operacion_no_permitida(reservar, repo, espia):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)
    despues_de_la_cita = RelojFijo(datetime(2026, 12, 1, 9, 0))
    cancelar = CancelarCita(repo, espia, despues_de_la_cita)
    with pytest.raises(OperacionNoPermitida, match="ya ha pasado"):
        cancelar(cita.id)
    assert len(espia.enviados) == 1
