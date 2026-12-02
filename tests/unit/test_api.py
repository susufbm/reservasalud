"""Pruebas de la API con dobles: la traducción de errores de dominio a HTTP, sin Docker."""

from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2026, 11, 23, 9, 0)  # lunes


@pytest.fixture
def cliente():
    deps = Dependencias(RepositorioEnMemoria(), NotificadorEspia(), RelojFijo(AHORA))
    return TestClient(crear_app(deps))


def test_cancelar_cita_inexistente_devuelve_404(cliente):
    r = cliente.delete("/citas/99")
    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}


def test_especialidad_desconocida_devuelve_422(cliente):
    r = cliente.post(
        "/citas",
        json={
            "paciente": "Paciente Uno",
            "telefono": "600111222",
            "especialidad": "traumatologia",
            "inicio": "2026-11-30T10:00:00",
        },
    )
    assert r.status_code == 422
    assert r.json() == {"detail": "Especialidad desconocida"}
