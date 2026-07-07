from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs

HTML_LOGIN = open("login.html", "r").read()

def page_bem_vindo(usuario, senha):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Bem-vindo</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: 'Segoe UI', Tahoma, sans-serif;
            background: linear-gradient(135deg, #1a1a2e, #16213e);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }}
        .card {{
            background: #0f3460;
            padding: 40px;
            border-radius: 12px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.4);
            width: 420px;
            text-align: center;
        }}
        .ok {{
            background: #27ae60;
            color: white;
            padding: 10px;
            border-radius: 6px;
            margin-bottom: 20px;
            font-size: 14px;
        }}
        h1 {{ color: #2ecc71; margin-bottom: 16px; }}
        p {{ color: #ccc; margin-bottom: 8px; font-size: 15px; }}
        .dados {{ background: #1a1a2e; padding: 16px; border-radius: 8px; margin: 20px 0; text-align: left; }}
        .dados strong {{ color: #e94560; }}
        .dados span {{ color: #fff; font-family: monospace; }}
        a {{
            display: inline-block;
            margin-top: 20px;
            padding: 10px 24px;
            background: #e94560;
            color: white;
            text-decoration: none;
            border-radius: 6px;
            font-weight: bold;
        }}
        a:hover {{ background: #c0392b; }}
    </style>
</head>
<body>
    <div class="card">
        <div class="ok">Login realizado com sucesso!</div>
        <h1>Bem-vindo, {usuario}!</h1>
        <div class="dados">
            <p><strong>Usu&#225;rio:</strong> <span>{usuario}</span></p>
            <p><strong>Senha:</strong> <span>{senha}</span></p>
        </div>
        <p style="color:#e74c3c; font-size:13px;">&#9888; Dados enviados em texto plano via HTTP!</p>
        <a href="/">Voltar</a>
    </div>
</body>
</html>"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_LOGIN.encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")
        params = parse_qs(body)
        usuario = params.get("usuario", [""])[0]
        senha = params.get("senha", [""])[0]

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page_bem_vindo(usuario, senha).encode("utf-8"))

    def log_message(self, format, *args):
        print(f"[HTTP] {args[0]}")


if __name__ == "__main__":
    host = "0.0.0.0"
    port = 8080
    server = HTTPServer((host, port), Handler)
    print(f"Servidor HTTP rodando em http://localhost:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
        server.server_close()
