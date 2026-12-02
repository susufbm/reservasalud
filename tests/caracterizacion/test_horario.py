from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    ("hora", "minuto", "codigo"),
    [
        (7, 30, 422),
        (10, 0, 201),
        (20, 0, 422),
        (10, 5, 422),
        (7, 45, 422),
        (8, 0, 201),
        (8, 15, 201),
        (19, 15, 201),
        (19, 30, 201),
        (19, 45, 422),
    ],
    ids=["07:30", "10:00", "20:00", "10:05", "07:45", "08:00", "08:15", "19:15", "19:30", "19:45"],
)
def test_horario_y_tramos_de_15_minutos(cliente, hora, minuto, codigo):
    inicio = dia_laborable(hora=hora, minuto=minuto)

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert r.status_code == codigo


def test_sabado_devuelve_422_sin_sms(cliente, buzon_sms):
    d = dia_laborable(dias_vista=14)
    sabado = d + timedelta(days=5 - d.weekday())

    r = cliente.post("/citas", json=solicitud(inicio=sabado.isoformat()))

    assert r.status_code == 422
    assert r.json() == {"detail": "La consulta no abre en fin de semana"}
    assert buzon_sms.mensajes() == []


def test_cardiologia_19_30_fin(cliente):
    inicio = dia_laborable(hora=19, minuto=30)

    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert r.status_code == 201
    assert r.json()["fin"] == inicio.replace(hour=20, minute=15).isoformat()
