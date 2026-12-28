import logging

import httpx2

from buzon.red import TIENDA, pedir
from buzon.registro import preparar_registro

logger = logging.getLogger("consultar")
preparar_registro()

with httpx2.Client(base_url=TIENDA, timeout=5) as cliente:
    for pedido_id in ("56266", "99999", "56243"):
        try:
            pedido = pedir(cliente, f"/inestable/{pedido_id}")
        except httpx2.HTTPError:
            logger.exception("Sin datos del pedido %s", pedido_id)
        else:
            logger.info("Pedido %s: %s", pedido_id, pedido["estado"])
