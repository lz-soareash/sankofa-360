"""Verifica os links externos citados em data/sources.json.

Ferramenta de revisão, executada manualmente. Não faz parte do build: o site
publicado precisa funcionar offline, e o build não deve depender de rede.

Uso:
    python scripts/check_links.py
    python scripts/check_links.py --only src-ibge-censo2022
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "data" / "sources.json"

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
)
TIMEOUT = 30


def check(url: str) -> tuple[int | None, str]:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": UA, "Accept": "*/*"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            return response.status, response.geturl()
    except urllib.error.HTTPError as error:
        return error.code, url
    except Exception as error:  # noqa: BLE001 - relatório, não fluxo de controle
        return None, f"{type(error).__name__}: {error}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", help="verifica apenas a fonte com este id")
    args = parser.parse_args()

    data = json.loads(SOURCES.read_text(encoding="utf-8"))["sources"]
    if args.only:
        data = [source for source in data if source["id"] == args.only]

    problems = 0
    for source in data:
        url = source.get("url")
        if not url:
            print(f"skip  {source['id']}: sem URL")
            continue
        status, final = check(url)
        ok = status is not None and 200 <= status < 400
        if not ok:
            problems += 1
        mark = "ok  " if ok else "FAIL"
        extra = "" if final == url else f" -> {final}"
        print(f"{mark}  {status or '---'}  {source['id']}{extra}")

    print(f"\n{len(data) - problems}/{len(data)} fontes acessíveis.")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
