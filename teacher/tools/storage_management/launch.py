"""Run with: python teacher/tools/storage_management/launch.py"""
import sys
sys.dont_write_bytecode = True
import argparse
import webbrowser
from backend.server import Server


def main():
    parser = argparse.ArgumentParser(description='Loopback-only repository storage dashboard')
    parser.add_argument('--port', type=int, default=8765)
    parser.add_argument('--no-browser', action='store_true')
    parser.add_argument('--allow-origin', action='append', default=[], help='Exact trusted HTTPS origin for optional hosted connection')
    args = parser.parse_args()
    with Server(args.port, args.allow_origin) as server:
        print('Local application: '+server.local_origin, flush=True)
        print('Read-only until a repository is selected and write access is explicitly authorized.', flush=True)
        if args.allow_origin:
            print('Hosted connection token (paste in the trusted page; never put in a URL): '+server.token, flush=True)
        if not args.no_browser:
            webbrowser.open(server.local_origin)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
