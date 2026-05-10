import http.server
import json
import random
import socketserver
import webbrowser

PORT = 8000

jokes = [
    "Why don’t programmers like nature? It has too many bugs.",
    "Why did the computer go to the doctor? Because it caught a virus.",
    "Why do Python programmers wear glasses? Because they can't C.",
    "Why was the math book sad? Because it had too many problems.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "How many programmers does it take to change a light bulb? None. It's a hardware problem."
]

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Random Joke Generator</title>
    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #f7fafc;
            color: #172b4d;
            display: flex;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            padding: 24px;
        }
        .container {
            background: #ffffff;
            border-radius: 18px;
            box-shadow: 0 18px 50px rgba(15, 23, 42, 0.12);
            padding: 32px;
            max-width: 520px;
            width: 100%;
            text-align: center;
        }
        h1 {
            margin-top: 0;
            margin-bottom: 18px;
            font-size: 2rem;
        }
        p {
            font-size: 1.2rem;
            line-height: 1.6;
            margin: 0 0 24px;
        }
        button {
            border: none;
            background: #2563eb;
            color: white;
            padding: 14px 22px;
            font-size: 1rem;
            border-radius: 12px;
            cursor: pointer;
            transition: background 0.2s ease;
        }
        button:hover {
            background: #1d4ed8;
        }
        .joke {
            margin-top: 24px;
            background: #eef2ff;
            border-radius: 14px;
            padding: 22px;
            font-size: 1.15rem;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Random Joke Generator</h1>
        <p>Click the button to get a fresh programming joke.</p>
        <button id="newJoke">Show me a joke</button>
        <div id="joke" class="joke">Ready when you are.</div>
    </div>
    <script>
        async function fetchJoke() {
            const response = await fetch('/joke');
            const data = await response.json();
            document.getElementById('joke').textContent = data.joke;
        }

        document.getElementById('newJoke').addEventListener('click', fetchJoke);
    </script>
</body>
</html>
"""

class JokeHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path in ('/', '/index.html'):
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(PAGE.encode('utf-8'))
        elif self.path == '/joke':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            payload = {'joke': random.choice(jokes)}
            self.wfile.write(json.dumps(payload).encode('utf-8'))
        else:
            self.send_error(404, 'Not Found')


def run_server(port=PORT):
    with socketserver.TCPServer(('localhost', port), JokeHandler) as httpd:
        url = f'http://localhost:{port}'
        print(f'Serving Random Joke Generator at {url}')
        try:
            webbrowser.open(url)
        except Exception:
            pass
        httpd.serve_forever()


if __name__ == '__main__':
    run_server()
