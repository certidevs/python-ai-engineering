"""Una tienda de mentira, en tu ordenador, que falla cuando tú quieres."""

import csv
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

with open("datos/pedidos.csv", encoding="utf-8") as fichero:
    PEDIDOS = {fila["pedido_id"]: fila for fila in csv.DictReader(fichero)}
RESPUESTA = "Tu pedido ya está en reparto y llegará hoy, antes de las ocho de la tarde."
visitas: dict[str, int] = {}


class Tienda(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        ruta, _, pedido_id = self.path.strip("/").partition("/")
        visitas[self.path] = visitas.get(self.path, 0) + 1
        if ruta == "inestable" and visitas[self.path] % 3:
            self.contestar(503, {"error": "El almacén no responde"})
        elif ruta == "ocupada" and visitas[self.path] % 2:
            self.contestar(429, {"error": "Demasiadas peticiones"}, {"Retry-After": "3"})
        elif ruta == "chat":
            self.contestar_a_trozos()
        elif pedido_id in PEDIDOS:
            time.sleep(1)
            self.contestar(200, PEDIDOS[pedido_id])
        else:
            self.contestar(404, {"error": f"No existe el pedido {pedido_id}"})

    def contestar(self, estado, datos, cabeceras=None):
        cuerpo = json.dumps(datos, ensure_ascii=False).encode()
        self.send_response(estado)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(cuerpo)))
        for nombre, valor in (cabeceras or {}).items():
            self.send_header(nombre, valor)
        self.end_headers()
        self.wfile.write(cuerpo)

    def contestar_a_trozos(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Transfer-Encoding", "chunked")
        self.end_headers()
        time.sleep(0.5)
        for palabra in RESPUESTA.split():
            trozo = f"{palabra} ".encode()
            self.wfile.write(b"%x\r\n%s\r\n" % (len(trozo), trozo))
            self.wfile.flush()
            time.sleep(0.2)
        self.wfile.write(b"0\r\n\r\n")

    def log_message(self, formato, *valores):
        print(self.path, "->", valores[1], flush=True)


ThreadingHTTPServer.request_queue_size = 100
print("Tienda abierta en http://127.0.0.1:8010 (Ctrl+C para cerrarla)", flush=True)
ThreadingHTTPServer(("127.0.0.1", 8010), Tienda).serve_forever()
