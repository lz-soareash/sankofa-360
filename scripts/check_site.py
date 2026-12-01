"""Verificação do site construído: links internos, âncoras e estrutura básica.

Uso:
    python scripts/check_site.py
"""

from __future__ import annotations

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"

EXTERNAL_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:", "javascript:")


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.links: list[str] = []
        self.assets: list[str] = []
        self.h1 = 0
        self.title = False
        self.description = False
        self.lang = None
        self.skip_link = False
        self.external_scripts: list[str] = []
        self.forms = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        if "id" in data and data["id"]:
            self.ids.add(data["id"])
        if tag == "html":
            self.lang = data.get("lang")
        if tag == "title":
            self.title = True
        if tag == "meta" and data.get("name") == "description" and data.get("content"):
            self.description = True
        if tag == "h1":
            self.h1 += 1
        if tag == "a":
            href = data.get("href")
            if href:
                self.links.append(href)
                if href == "#conteudo" and "skip-link" in (data.get("class") or ""):
                    self.skip_link = True
        if tag in {"img", "script", "link", "source"}:
            src = data.get("src") or data.get("href")
            if src:
                self.assets.append(src)
            if tag == "script" and src and src.startswith(("http://", "https://")):
                self.external_scripts.append(src)
        if tag == "form":
            self.forms += 1


def parse(path: Path) -> PageParser:
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


def resolve(page: Path, raw: str) -> tuple[Path, str]:
    parts = urlsplit(raw)
    target = unquote(parts.path)
    if not target:
        return page, parts.fragment
    candidate = (page.parent / target).resolve()
    if target.endswith("/"):
        candidate = candidate / "index.html"
    elif candidate.is_dir():
        candidate = candidate / "index.html"
    return candidate, parts.fragment


def main() -> int:
    if not DIST.is_dir():
        print("dist/ não encontrado. Rode o build primeiro.")
        return 1

    pages = sorted(DIST.rglob("*.html"))
    parsed = {page: parse(page) for page in pages}
    errors: list[str] = []
    checked_links = 0
    checked_assets = 0

    for page, data in parsed.items():
        rel = page.relative_to(DIST).as_posix()

        if data.lang != "pt-BR":
            errors.append(f"{rel}: lang ausente ou diferente de pt-BR")
        if not data.title:
            errors.append(f"{rel}: title ausente")
        if not data.description:
            errors.append(f"{rel}: meta description ausente")
        if data.h1 != 1:
            errors.append(f"{rel}: esperado 1 h1, encontrado {data.h1}")
        if not data.skip_link:
            errors.append(f"{rel}: skip link ausente")
        if data.forms:
            errors.append(f"{rel}: formulário encontrado")
        for script in data.external_scripts:
            errors.append(f"{rel}: script externo: {script}")

        for raw in data.links:
            if raw.startswith("#"):
                target = page
                fragment = raw[1:]
            elif raw.startswith(EXTERNAL_SCHEMES):
                continue
            else:
                target, fragment = resolve(page, raw)

            checked_links += 1
            if not target.is_file():
                errors.append(f"{rel}: link quebrado: {raw}")
                continue
            if fragment:
                target_data = parsed.get(target)
                if target_data is None:
                    target_data = parse(target)
                if fragment not in target_data.ids:
                    errors.append(f"{rel}: âncora inexistente: {raw}")

        for raw in data.assets:
            if raw.startswith(EXTERNAL_SCHEMES) or raw.startswith("#"):
                continue
            target, _ = resolve(page, raw)
            checked_assets += 1
            if not target.is_file():
                errors.append(f"{rel}: asset quebrado: {raw}")

    print(f"páginas: {len(pages)}")
    print(f"links internos verificados: {checked_links}")
    print(f"assets verificados: {checked_assets}")

    if errors:
        for error in errors:
            print(f"erro   {error}")
        print(f"\n{len(errors)} problema(s) encontrados")
        return 1

    print("verificação concluída sem erros")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
