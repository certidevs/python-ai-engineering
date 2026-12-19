import pytest
from pydantic import ValidationError

from buzon.ajustes import Ajustes


@pytest.fixture(autouse=True)
def sin_fichero_env(monkeypatch, tmp_path):
    """Trabaja en una carpeta vacía, para no leer tu .env de verdad."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("BUZON_CLAVE_API", raising=False)


def test_sin_clave_no_arranca():
    with pytest.raises(ValidationError, match="clave_api"):
        Ajustes()


def test_la_clave_no_se_imprime(monkeypatch):
    monkeypatch.setenv("BUZON_CLAVE_API", "clave-de-prueba")
    assert "clave-de-prueba" not in str(Ajustes())
