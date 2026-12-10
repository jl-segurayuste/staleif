from __future__ import annotations

import argparse
import sys
from pathlib import Path

from staleif import __version__
from staleif.analyze import analyze_repo
from staleif.report import to_console, to_json


def _repo_dir(raw: str) -> Path | None:
    """Ruta del argumento si es un directorio; si no, avisa por stderr y devuelve None."""
    path = Path(raw).resolve()
    if not path.exists():
        print(f"error: {path} no existe", file=sys.stderr)
        return None
    if not path.is_dir():
        print(f"error: {path} no es un directorio", file=sys.stderr)
        return None
    return path


def _cmd_scan(args: argparse.Namespace) -> int:
    repo_path = _repo_dir(args.path)
    if repo_path is None:
        return 2
    findings = analyze_repo(repo_path)

    if findings is None:
        print("No aplica: no hay 'requires-python' en pyproject.toml, o no es un repo git.")
        return 0

    if args.json:
        print(to_json(findings))
    else:
        print(to_console(findings))

    if args.fail_on_found and findings:
        return 1
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="staleif")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_scan = sub.add_parser("scan", help="Busca guardas de sys.version_info ya muertas")
    p_scan.add_argument("path", nargs="?", default=".")
    p_scan.add_argument("--json", action="store_true")
    p_scan.add_argument("--fail-on-found", action="store_true")
    p_scan.set_defaults(func=_cmd_scan)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
