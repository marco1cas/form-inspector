import argparse
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

MAX_CUERPO = 10_000


def parsear_argumentos():
    parser = argparse.ArgumentParser(
        description="Sirve un formulario HTML local y muestra los datos recibidos en la terminal."
    )
    parser.add_argument("html", help="Ruta al archivo HTML que quieres servir")
    parser.add_argument("--puerto", type=int, default=8000, help="Puerto local (por defecto: 8000)")
    return parser.parse_args()


def resolver_html(ruta):
    archivo = Path(ruta).expanduser().resolve()
    if not archivo.is_file():
        raise SystemExit(f"No se encontró el archivo HTML: {archivo}")
    return archivo


class Handler(BaseHTTPRequestHandler):
    html_file = None  # se asigna en main()

    def do_GET(self):
        ruta = urlsplit(self.path).path
        if ruta not in ("/", "/index.html"):
            self.send_error(404, "Ruta no encontrada")
            return
        try:
            contenido = self.html_file.read_bytes()
        except OSError:
            self.send_error(500, "No se pudo leer el archivo HTML")
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(contenido)))
        self.end_headers()
        self.wfile.write(contenido)

    def do_POST(self):
        ruta = urlsplit(self.path).path
        if ruta != "/":
            self.send_error(404, "Ruta no encontrada")
            return

        if self.headers.get_content_type() != "application/x-www-form-urlencoded":
            self.send_error(415, "Tipo de contenido no admitido")
            return

        try:
            longitud = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_error(400, "Content-Length no válido")
            return

        if longitud < 0 or longitud > MAX_CUERPO:
            self.send_error(413, "Cuerpo demasiado grande")
            return

        cuerpo = self.rfile.read(longitud).decode("utf-8", errors="replace")
        datos = parse_qs(cuerpo, keep_blank_values=True)

        print("\n--- POST recibido ---")
        print("Cuerpo recibido:", cuerpo)
        print("Campos interpretados:", datos)

        respuesta = "Petición recibida. Revisa la terminal del servidor.\n"
        respuesta_bytes = respuesta.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(respuesta_bytes)))
        self.end_headers()
        self.wfile.write(respuesta_bytes)

def main():
    args = parsear_argumentos()
    Handler.html_file = resolver_html(args.html)

    servidor = HTTPServer(("127.0.0.1", args.puerto), Handler)
    print(f"Sirviendo {Handler.html_file.name} en http://127.0.0.1:{args.puerto}")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
    finally:
        servidor.server_close()


if __name__ == "__main__":
    main()
