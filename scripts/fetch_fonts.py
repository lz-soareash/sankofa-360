"""Baixa e auto-hospeda as fontes OFL usadas pelo Sankofa 360.

Utilitário de preparação: roda uma única vez, quando as fontes precisam ser
atualizadas. O site publicado não depende de rede — os arquivos ficam em
src/static/fonts/ e o CSS gerado aponta para eles.

Uso:
    python scripts/fetch_fonts.py
"""

from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

FONTS_DIR = Path(__file__).resolve().parent.parent / "src" / "static" / "fonts"
CSS_OUT = FONTS_DIR / "fonts.css"

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
)

# family query -> prefixo de arquivo
FAMILIES = {
    "Fraunces:opsz,wght@9..144,300..700": "fraunces",
    "Archivo:wght@400..700": "archivo",
}

SUBSETS = {"latin", "latin-ext"}


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def main() -> int:
    FONTS_DIR.mkdir(parents=True, exist_ok=True)
    chunks: list[str] = [
        "/* Fontes auto-hospedadas — licença SIL Open Font License 1.1.\n\n   Fraunces e Archivo, de Google Fonts.\n   Textos das licenças: OFL-Fraunces.txt e OFL-Archivo.txt nesta pasta. */",
    ]

    for query, prefix in FAMILIES.items():
        url = f"https://fonts.googleapis.com/css2?family={query}&display=swap"
        css = fetch(url).decode("utf-8")

        # Separa os blocos @font-face e o comentário de subset que os precede.
        pattern = re.compile(
            r"/\*\s*([a-z0-9-]+)\s*\*/\s*(@font-face\s*\{[^}]*\})", re.IGNORECASE
        )
        found = 0
        for subset, block in pattern.findall(css):
            if subset not in SUBSETS:
                continue
            src = re.search(r"url\((https://[^)]+\.woff2)\)", block)
            if not src:
                continue
            remote = src.group(1)
            name = f"{prefix}-{subset}.woff2"
            (FONTS_DIR / name).write_bytes(fetch(remote))
            block = block.replace(remote, f"./{name}")
            chunks.append(block)
            found += 1
            print(f"ok  {name}")

        if not found:
            print(f"erro: nenhum arquivo woff2 encontrado para {prefix}", file=sys.stderr)
            return 1

    CSS_OUT.write_text("\n\n".join(chunks) + "\n", encoding="utf-8")
    print(f"ok  {CSS_OUT.relative_to(FONTS_DIR.parent.parent.parent)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
