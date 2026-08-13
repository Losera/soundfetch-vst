from __future__ import annotations

import argparse
import os

from .api import ApiConfig, serve


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the local Soundfetch VST helper")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default=37373, type=int)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    token = os.environ.get("SOUNDFETCH_VST_TOKEN", "")
    serve(ApiConfig(token=token, host=args.host, port=args.port))


if __name__ == "__main__":
    main()
