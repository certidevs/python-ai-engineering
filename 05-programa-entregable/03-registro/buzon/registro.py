"""Dónde se apunta lo que hace el programa."""

import json
import logging


class LineaJson(logging.Formatter):
    """Escribe cada apunte como un objeto JSON en una línea."""

    def format(self, record: logging.LogRecord) -> str:
        apunte = {
            "hora": self.formatTime(record, "%Y-%m-%dT%H:%M:%S"),
            "nivel": record.levelname,
            "modulo": record.name,
            "mensaje": record.getMessage(),
        }
        if record.exc_info:
            apunte["error"] = self.formatException(record.exc_info)
        return json.dumps(apunte, ensure_ascii=False)


def preparar_registro(ruta: str = "buzon.jsonl") -> None:
    """A la pantalla, avisos y errores. Al fichero, todo."""
    pantalla = logging.StreamHandler()
    pantalla.setLevel(logging.WARNING)
    fichero = logging.FileHandler(ruta, encoding="utf-8")
    fichero.setFormatter(LineaJson())
    logging.basicConfig(level=logging.INFO, handlers=[pantalla, fichero])
    logging.getLogger("httpx2").setLevel(logging.WARNING)
