from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cancelar_con_antelacion_envia_sms(cliente, buzon_sms):
    r = cliente.post("/citas", json=solicitud())
    assert r.status_code == 201
    id_ = r.json()["id"]

    res = cliente.delete(f"/citas/{id_}")
    assert res.status_code == 204
    assert buzon_sms.mensajes()[-1]["asunto"] == "Cita cancelada"


def test_cancelar_dos_veces_devuelve_409(cliente):
    r = cliente.post("/citas", json=solicitud())
    id_ = r.json()["id"]

    assert cliente.delete(f"/citas/{id_}").status_code == 204
    res2 = cliente.delete(f"/citas/{id_}")
    assert res2.status_code == 409
    assert res2.json() == {"detail": "La cita ya estaba cancelada"}


def test_cancelar_cita_inexistente_devuelve_404(cliente):
    res = cliente.delete("/citas/999")
    assert res.status_code == 404
    assert res.json() == {"detail": "La cita no existe"}


def test_cancelar_libera_hueco_y_asigna_primer_profesional(cliente):
    inicio = dia_laborable(hora=10)

    r1 = cliente.post(
        "/citas", json=solicitud(especialidad="dermatologia", inicio=inicio.isoformat())
    )
    r2 = cliente.post(
        "/citas", json=solicitud(especialidad="dermatologia", inicio=inicio.isoformat())
    )
    assert r1.status_code == 201
    assert r2.status_code == 201

    id_1 = r1.json()["id"]
    assert cliente.delete(f"/citas/{id_1}").status_code == 204

    r3 = cliente.post(
        "/citas", json=solicitud(especialidad="dermatologia", inicio=inicio.isoformat())
    )
    assert r3.status_code == 201
    assert r3.json()["profesional"] == "Dr. Pablo Santos"


def test_historial_ordenado_y_con_estado(cliente):
    t11 = dia_laborable(hora=11)
    t09 = dia_laborable(hora=9)
    telefono = "+34600111222"

    r11 = cliente.post(
        "/citas", json=solicitud(telefono=telefono, inicio=t11.isoformat())
    )
    r09 = cliente.post(
        "/citas", json=solicitud(telefono=telefono, inicio=t09.isoformat())
    )
    assert r11.status_code == 201
    assert r09.status_code == 201

    id_09 = r09.json()["id"]
    assert cliente.delete(f"/citas/{id_09}").status_code == 204

    res = cliente.get(f"/pacientes/{telefono}/citas")
    assert res.status_code == 200
    citas = res.json()
    assert len(citas) == 2
    assert citas[0]["inicio"] == t09.isoformat()
    assert citas[0]["estado"] == "cancelada"
    assert citas[1]["inicio"] == t11.isoformat()
    assert citas[1]["estado"] == "activa"


def test_paciente_sin_citas_devuelve_lista_vacia(cliente):
    res = cliente.get("/pacientes/+34699000000/citas")
    assert res.status_code == 200
    assert res.json() == []


def test_especialidades_devuelve_catalogo_y_duraciones(cliente):
    res = cliente.get("/especialidades")
    assert res.status_code == 200
    assert res.json() == [
        {"especialidad": "cardiologia", "duracion_min": 45},
        {"especialidad": "dermatologia", "duracion_min": 30},
        {"especialidad": "medicina_general", "duracion_min": 30},
    ]