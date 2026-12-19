import json

from typer.testing import CliRunner

from buzon.ordenes import app


def test_revisar_en_json(tmp_path):
    ruta = tmp_path / "envios.jsonl"
    ruta.write_text('{"id": 1}\n', encoding="utf-8")
    resultado = CliRunner().invoke(app, ["revisar", str(ruta), "--json"])
    assert resultado.exit_code == 1
    assert json.loads(resultado.stdout)["aceptados"] == 0
