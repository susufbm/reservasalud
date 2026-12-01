from tests.caracterizacion.conftest import dia_laborable, solicitud
import pytest

def test_cardiologia_dura_45_minutos(cliente):
    inicio = dia_laborable(hora=9)

    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert r.status_code == 201
    assert r.json()["fin"] == inicio.replace(minute=45).isoformat()
    assert r.json()["profesional"] == "Dra. Lucía Ferrer"

def test_hora_ocupada_asigna_siguiente_profesional(cliente):
    inicio = dia_laborable(hora=10)

    r1 = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )
    r2 = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert r1.status_code == 201
    assert r2.status_code == 201
    assert r1.json()["profesional"] == "Dra. Lucía Ferrer"
    assert r2.json()["profesional"] == "Dr. Andrés Molina"

def test_todos_ocupados_devuelve_409(cliente, buzon_sms):
    r1 = cliente.post("/citas", json=solicitud())
    r2 = cliente.post("/citas", json=solicitud())
    r3 = cliente.post("/citas", json=solicitud())

    assert r1.status_code == 201
    assert r2.status_code == 201
    assert r3.status_code == 409
    assert r3.json() == {"detail": "No hay profesionales libres"}
    assert len(buzon_sms.mensajes()) == 2

def test_telefono_con_espacios_se_normaliza(cliente, buzon_sms):
    r = cliente.post("/citas", json=solicitud(telefono="+34 600 111 222"))

    assert r.status_code == 201
    sms = buzon_sms.mensajes()
    assert sms[0]["para"] == "34600111222@sms.reservasalud.test"
def test_texto_exacto_del_sms(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert r.status_code == 201
    sms = buzon_sms.mensajes()
    assert (
        sms[0]["texto"]
        == f"ReservaSalud: cita de dermatologia el {inicio.strftime('%d/%m/%Y')} a las 10:00 con Dr. Pablo Santos. Ref. 1"
    )


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        ({"especialidad": "traumatologia"}, "Especialidad desconocida"),
        ({"paciente": ""}, "Faltan datos del paciente"),
        ({"telefono": "12345"}, "Teléfono no válido"),
        ({"telefono": "600-111-222"}, "Teléfono no válido"),
        ({"inicio": "no-es-una-fecha"}, "Fecha no válida"),
        ({"inicio": "2020-01-08T10:00:00"}, "No se puede reservar en el pasado"),
    ],
)
def test_datos_no_validos_devuelven_422_sin_sms(cliente, buzon_sms, cambios, detalle):
    r = cliente.post("/citas", json=solicitud(**cambios))
    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []

def test_cardiologia_10_00_y_10_15(cliente):
    a = dia_laborable(hora=10)
    b = dia_laborable(hora=10, minuto=15)

    r1 = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=a.isoformat())
    )
    r2 = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=b.isoformat())
    )

    assert r1.status_code == 201
    assert r1.json()["profesional"] == "Dra. Lucía Ferrer"
    assert r2.status_code == 201
    assert r2.json()["profesional"] == "Dra. Lucía Ferrer"