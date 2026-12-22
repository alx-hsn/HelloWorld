"""Start the local, browser-based Python basics course."""

import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import webbrowser


APP_DIR = Path(__file__).resolve().parent


class AppHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(APP_DIR), **kwargs)


def main():
    parser = argparse.ArgumentParser(description="Run the Python Basics learning app.")
    parser.add_argument("--host", default="127.0.0.1", help="Host address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="Port number (default: 8000)")
    parser.add_argument("--no-browser", action="store_true", help="Do not open a browser automatically")
    args = parser.parse_args()

    url = "http://{}:{}/".format(args.host, args.port)
    with ThreadingHTTPServer((args.host, args.port), AppHandler) as server:
        print("Python Basics is ready at {}".format(url))
        print("Press Ctrl+C to stop the app.")
        if not args.no_browser:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nStopping Python Basics.")


if __name__ == "__main__":
    main()
