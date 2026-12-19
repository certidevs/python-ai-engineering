import pytest
from pydantic import ValidationError

from buzon.formulario import Envio, leer_envios

BUENO = {
    "id": 1,
    "recibido": "2026-01-02 08:05",
    "nombre": "Ana",
    "correo": "ana@ejemplo.com",
    "texto": "Hola",
}


def test_entiende_la_fecha_espanola():
    envio = Envio.model_validate(BUENO | {"recibido": "02/01/2026 08:52"})
    assert (envio.recibido.day, envio.recibido.month) == (2, 1)


def test_no_acepta_un_correo_sin_arroba():
    with pytest.raises(ValidationError, match="correo"):
        Envio.model_validate(BUENO | {"correo": "ana.ejemplo.com"})


def test_una_linea_cortada_no_impide_leer_las_demas(tmp_path):
    ruta = tmp_path / "formulario.jsonl"
    buena = Envio.model_validate(BUENO).model_dump_json()
    ruta.write_text('{"id": 1, "recibi\n' + buena, encoding="utf-8")
    envios, rechazados = leer_envios(str(ruta))
    assert len(envios) == 1
    assert rechazados == ["Línea 1. envío: la línea está cortada o mal escrita"]
