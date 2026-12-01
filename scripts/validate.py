"""Validação de integridade do conteúdo do Sankofa 360.

Roda antes de qualquer renderização. O build falha se a validação falhar.

Uso:
    python scripts/validate.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
STATIC = ROOT / "src" / "static"

PERIODS = {"africa", "colonial", "imperio", "republica", "contemporaneo"}
PRECISIONS = {"day", "year", "decade", "century", "period"}
AREAS = {
    "literatura",
    "musica",
    "ciencia",
    "politica",
    "artes",
    "esporte",
    "religiao",
    "educacao",
    "ativismo",
    "resistencia",
    "pensamento",
}
BLOCK_TYPES = {"paragraph", "callout", "quote", "list"}
PLACEHOLDER_UPPER = re.compile(r"\b(?:TODO|TBD|XXX|FIXME)\b")
PLACEHOLDER_LOWER = re.compile(r"\b(?:lorem|ipsum|placeholder|inserir aqui)\b", re.I)


def has_placeholder(text: str) -> bool:
    return bool(PLACEHOLDER_UPPER.search(text) or PLACEHOLDER_LOWER.search(text))


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, message: str) -> None:
        self.errors.append(f"{where}: {message}")

    def warn(self, where: str, message: str) -> None:
        self.warnings.append(f"{where}: {message}")

    def ok(self) -> bool:
        return not self.errors


def load(path: Path, report: Report) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        report.error(path.name, "arquivo não encontrado")
    except json.JSONDecodeError as error:
        report.error(path.name, f"JSON inválido na linha {error.lineno}: {error.msg}")
    return None


def require(entry: dict, fields: list[str], where: str, report: Report) -> bool:
    ok = True
    for field in fields:
        value = entry.get(field)
        if value is None or value == "" or value == []:
            report.error(where, f"campo obrigatório ausente ou vazio: {field}")
            ok = False
    return ok


def normalize_blocks(blocks: Any) -> Any:
    """Aceita listas de strings (parágrafos) ou de blocos explícitos."""
    if not isinstance(blocks, list):
        return blocks
    return [
        {"type": "paragraph", "text": block} if isinstance(block, str) else block
        for block in blocks
    ]


def check_blocks(blocks: Any, where: str, report: Report) -> None:
    blocks = normalize_blocks(blocks)
    if not isinstance(blocks, list) or not blocks:
        report.error(where, "corpo vazio")
        return
    for index, block in enumerate(blocks):
        bwhere = f"{where} bloco {index + 1}"
        if not isinstance(block, dict):
            report.error(bwhere, "bloco não é um objeto")
            continue
        btype = block.get("type")
        if btype not in BLOCK_TYPES:
            report.error(bwhere, f"tipo de bloco inválido: {btype}")
            continue
        if btype == "list":
            items = block.get("items")
            if not isinstance(items, list) or not items:
                report.error(bwhere, "lista sem itens")
            else:
                for item in items:
                    if not isinstance(item, str) or not item.strip():
                        report.error(bwhere, "item de lista vazio")
        else:
            text = block.get("text")
            if not isinstance(text, str) or not text.strip():
                report.error(bwhere, "texto vazio")
                continue
            if has_placeholder(text):
                report.error(bwhere, "texto contém marcador de placeholder")


def check_source_refs(
    entry: dict, where: str, source_ids: set[str], report: Report
) -> None:
    refs = entry.get("source_refs")
    if not isinstance(refs, list) or not refs:
        report.error(where, "nenhuma fonte associada")
        return
    for ref in refs:
        if not isinstance(ref, dict) or not ref.get("source_id"):
            report.error(where, "referência de fonte malformada")
            continue
        if ref["source_id"] not in source_ids:
            report.error(where, f"fonte inexistente: {ref['source_id']}")


def check_media_refs(
    entry: dict, where: str, media_ids: set[str], report: Report
) -> None:
    for media_id in entry.get("media_refs") or []:
        if media_id not in media_ids:
            report.error(where, f"mídia inexistente: {media_id}")
    image_id = entry.get("image_id")
    if image_id and image_id not in media_ids:
        report.error(where, f"imagem inexistente: {image_id}")


def check_unique(values: list[Any], where: str, report: Report) -> None:
    seen: set[Any] = set()
    for value in values:
        if value in seen:
            report.error(where, f"valor duplicado: {value}")
        seen.add(value)


def validate_all() -> Report:
    report = Report()

    site = load(DATA / "site.json", report) or {}
    sources = load(DATA / "sources.json", report) or {}
    modules = load(DATA / "modules.json", report) or {}
    content = load(DATA / "content_items.json", report) or {}
    timeline = load(DATA / "timeline_events.json", report) or {}
    people = load(DATA / "people.json", report) or {}
    media = load(DATA / "media.json", report) or {}

    if not report.ok():
        return report

    require(site, ["title", "description", "nav"], "site", report)
    source_list = sources.get("sources", [])
    module_list = modules.get("modules", [])
    content_list = content.get("content_items", [])
    timeline_list = timeline.get("timeline_events", [])
    people_list = people.get("people", [])
    media_list = media.get("media", [])

    for name, value in (
        ("sources", source_list),
        ("modules", module_list),
        ("content_items", content_list),
        ("timeline_events", timeline_list),
        ("people", people_list),
        ("media", media_list),
    ):
        if not isinstance(value, list) or not value:
            report.error(name, "lista ausente ou vazia")

    # --- sources ---
    source_ids = {s.get("id") for s in source_list if isinstance(s, dict)}
    check_unique([s.get("id") for s in source_list], "sources.id", report)
    for source in source_list:
        where = f"fonte {source.get('id')}"
        if not require(source, ["id", "title", "institution", "source_type"], where, report):
            continue
        if source.get("url") and not source.get("access_date"):
            report.error(where, "fonte online sem data de acesso")
        if source["source_type"] not in {
            "legislacao",
            "dados",
            "academica",
            "museu",
            "arquivo",
            "educacao",
            "cultura",
            "imagem",
        }:
            report.error(where, f"tipo de fonte inválido: {source['source_type']}")

    # --- modules ---
    module_ids = {m.get("id") for m in module_list if isinstance(m, dict)}
    check_unique([m.get("id") for m in module_list], "modules.id", report)
    check_unique([m.get("slug") for m in module_list], "modules.slug", report)
    check_unique([m.get("number") for m in module_list], "modules.number", report)
    for module in module_list:
        where = f"jornada {module.get('id')}"
        require(
            module,
            ["id", "slug", "number", "title", "subtitle", "guiding_question", "summary", "description"],
            where,
            report,
        )
        check_source_refs(module, where, source_ids, report)
        for paragraph in module.get("description") or []:
            if not isinstance(paragraph, str) or not paragraph.strip():
                report.error(where, "parágrafo de abertura vazio")
            elif has_placeholder(paragraph):
                report.error(where, "abertura contém marcador de placeholder")

    if len(module_list) != 6:
        report.error("modules", f"esperadas 6 jornadas, encontradas {len(module_list)}")

    # --- content items ---
    content_ids = {c.get("id") for c in content_list if isinstance(c, dict)}
    check_unique([c.get("id") for c in content_list], "content_items.id", report)
    check_unique(
        [(c.get("module_id"), c.get("slug")) for c in content_list],
        "content_items (módulo, slug)",
        report,
    )
    media_ids = {m.get("id") for m in media_list if isinstance(m, dict)}

    for item in content_list:
        where = f"conteúdo {item.get('id')}"
        require(item, ["id", "module_id", "slug", "title", "content_type", "body"], where, report)
        if item.get("module_id") not in module_ids:
            report.error(where, f"jornada inexistente: {item.get('module_id')}")
        check_blocks(item.get("body"), where, report)
        check_source_refs(item, where, source_ids, report)
        check_media_refs(item, where, media_ids, report)

    # --- timeline ---
    check_unique([e.get("id") for e in timeline_list], "timeline_events.id", report)
    check_unique([e.get("display_order") for e in timeline_list], "timeline_events.display_order", report)
    for event in timeline_list:
        where = f"evento {event.get('id')}"
        require(
            event,
            ["id", "title", "description", "date_display", "sort_year", "date_precision", "period"],
            where,
            report,
        )
        if event.get("period") not in PERIODS:
            report.error(where, f"período inválido: {event.get('period')}")
        if event.get("date_precision") not in PRECISIONS:
            report.error(where, f"precisão inválida: {event.get('date_precision')}")
        if not isinstance(event.get("sort_year"), int):
            report.error(where, "sort_year deve ser inteiro")
        check_blocks(event.get("historical_context"), where, report)
        check_source_refs(event, where, source_ids, report)
        check_media_refs(event, where, media_ids, report)
        if event.get("module_id") and event["module_id"] not in module_ids:
            report.error(where, f"jornada inexistente: {event['module_id']}")

    # --- people ---
    check_unique([p.get("id") for p in people_list], "people.id", report)
    check_unique([p.get("slug") for p in people_list], "people.slug", report)
    for person in people_list:
        where = f"personalidade {person.get('id')}"
        require(
            person,
            ["id", "slug", "name", "period_display", "areas", "bio_short", "biography", "contributions"],
            where,
            report,
        )
        for area in person.get("areas") or []:
            if area not in AREAS:
                report.error(where, f"área inválida: {area}")
        check_blocks(person.get("biography"), where, report)
        check_blocks(person.get("contributions"), where, report)
        check_source_refs(person, where, source_ids, report)
        check_media_refs(person, where, media_ids, report)

    # --- media ---
    check_unique([m.get("id") for m in media_list], "media.id", report)
    for item in media_list:
        where = f"mídia {item.get('id')}"
        require(item, ["id", "file", "alt", "caption", "author", "license", "type"], where, report)
        if item.get("origin") == "external":
            require(item, ["source_url", "license_url", "institution"], where, report)
        file_rel = item.get("file", "")
        if file_rel.startswith("assets/"):
            file_rel = file_rel[len("assets/") :]
        file_path = STATIC / file_rel
        if not file_path.is_file():
            report.error(where, f"arquivo não encontrado: {item.get('file')}")
        if item.get("type") not in {"foto", "ilustracao", "padrao", "grafico", "mapa"}:
            report.error(where, f"tipo de mídia inválido: {item.get('type')}")

    return report


def main() -> int:
    report = validate_all()
    for warning in report.warnings:
        print(f"aviso  {warning}")
    for error in report.errors:
        print(f"erro   {error}")
    if report.ok():
        print("validação concluída sem erros")
        return 0
    print(f"\n{len(report.errors)} erro(s) encontrados")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
