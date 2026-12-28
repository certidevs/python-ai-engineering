import httpx2
from tenacity import retry, retry_if_exception, stop_after_attempt

from buzon.red import TIENDA, espera, se_pasa_solo


def esperar(estado) -> float:
    return espera(estado.outcome.exception(), estado.attempt_number)


def avisar(estado) -> None:
    print("Intento", estado.attempt_number, "fallido")


@retry(
    retry=retry_if_exception(se_pasa_solo),
    stop=stop_after_attempt(4),
    wait=esperar,
    before_sleep=avisar,
    reraise=True,
)
def estado_pedido(pedido_id: str) -> str:
    """Pregunta al almacén por un pedido. No sabe nada de reintentos."""
    respuesta = httpx2.get(f"{TIENDA}/inestable/{pedido_id}", timeout=5)
    return respuesta.raise_for_status().json()["estado"]


print(estado_pedido("56243"))
