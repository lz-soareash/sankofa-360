"""Build estático do Sankofa 360.

Fluxo: carregar JSON -> validar -> renderizar Jinja2 -> copiar estáticos -> dist/

Uso:
    python src/build.py
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
TEMPLATES = ROOT / "src" / "templates"
STATIC = ROOT / "src" / "static"
DATA = ROOT / "data"

sys.path.insert(0, str(ROOT / "scripts"))
from validate import normalize_blocks, validate_all  # noqa: E402

PERIOD_LABELS = {
    "africa": "África",
    "colonial": "Brasil colonial",
    "imperio": "Império",
    "republica": "República",
    "contemporaneo": "Contemporâneo",
}

THEME_LABELS = {
    "conhecimento": "Conhecimento",
    "comercio": "Comércio",
    "resistencia": "Resistência",
    "memoria": "Memória",
    "direitos": "Direitos",
    "cultura": "Cultura",
    "educacao": "Educação",
    "dados": "Dados",
}

AREA_LABELS = {
    "literatura": "Literatura",
    "musica": "Música",
    "ciencia": "Ciência",
    "politica": "Política",
    "artes": "Artes",
    "esporte": "Esporte",
    "religiao": "Religião",
    "educacao": "Educação",
    "ativismo": "Ativismo",
    "resistencia": "Resistência",
    "pensamento": "Pensamento",
}

SOURCE_GROUPS = [
    ("legislacao", "Legislação e documentos oficiais"),
    ("dados", "Dados e estatísticas"),
    ("academica", "Estudos e instituições de pesquisa"),
    ("educacao", "Materiais educativos"),
    ("cultura", "Cultura e patrimônio"),
    ("museu", "Museus e acervos"),
    ("arquivo", "Arquivos"),
    ("imagem", "Imagens"),
]

PARTICLES = {"de", "da", "do", "dos", "das", "e"}


def load(name: str) -> dict[str, Any]:
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def data_br(value: Any) -> str:
    if not value:
        return ""
    text = str(value)
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return f"{text[8:10]}/{text[5:7]}/{text[0:4]}"
    if re.fullmatch(r"\d{4}-\d{2}", text):
        return f"{text[5:7]}/{text[0:4]}"
    return text


def initials(name: str) -> str:
    parts = [part for part in re.split(r"\s+", name.strip()) if part.lower() not in PARTICLES]
    if not parts:
        return "?"
    if len(parts) == 1:
        return parts[0][:2].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def dedupe_refs(refs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[str] = set()
    result: list[dict[str, Any]] = []
    for ref in refs:
        source_id = ref.get("source_id")
        if not source_id or source_id in seen:
            continue
        seen.add(source_id)
        result.append(ref)
    return result


def build() -> int:
    report = validate_all()
    if not report.ok():
        for error in report.errors:
            print(f"erro   {error}")
        print("\nBuild interrompido: validação falhou.")
        return 1

    site = load("site.json")
    sources = load("sources.json")["sources"]
    modules = sorted(load("modules.json")["modules"], key=lambda item: item["display_order"])
    content_items = sorted(
        load("content_items.json")["content_items"],
        key=lambda item: (item["module_id"], item["display_order"]),
    )
    timeline_events = sorted(
        load("timeline_events.json")["timeline_events"],
        key=lambda item: (item["sort_year"], item["display_order"]),
    )
    people = sorted(load("people.json")["people"], key=lambda item: item["display_order"])
    media = load("media.json")["media"]

    sources_by_id = {source["id"]: source for source in sources}
    media_by_id = {item["id"]: item for item in media}
    modules_by_id = {module["id"]: module for module in modules}

    # ---- enriquecimento ----
    for module in modules:
        module["section_count"] = sum(
            1 for item in content_items if item["module_id"] == module["id"]
        )
        module["event_count"] = sum(
            1 for event in timeline_events if event.get("module_id") == module["id"]
        )

    for item in content_items:
        item["body"] = normalize_blocks(item["body"])

    for event in timeline_events:
        event["historical_context"] = normalize_blocks(event["historical_context"])
        event["module"] = modules_by_id.get(event.get("module_id"))
        resolved = []
        seen = set()
        for ref in event.get("source_refs", []):
            source = sources_by_id.get(ref.get("source_id"))
            if source and source["id"] not in seen:
                seen.add(source["id"])
                resolved.append(source)
        event["sources"] = resolved

    for person in people:
        person["biography"] = normalize_blocks(person["biography"])
        person["contributions"] = normalize_blocks(person["contributions"])
        person["historical_context"] = normalize_blocks(person["historical_context"])
        person["initials"] = initials(person["name"])

    # ---- grupos de fontes ----
    source_groups = []
    for key, label in SOURCE_GROUPS:
        grouped = [source for source in sources if source["source_type"] == key]
        if grouped:
            source_groups.append({"key": key, "label": label, "sources": grouped})

    counts = {
        "modules": len(modules),
        "timeline": len(timeline_events),
        "people": len(people),
        "sources": len(sources),
        "sections": len(content_items),
    }

    timeline_by_id = {event["id"]: event for event in timeline_events}
    timeline_preview = [
        timeline_by_id[event_id]
        for event_id in ("ev-mali", "ev-palmares", "ev-1888", "ev-2023")
        if event_id in timeline_by_id
    ]
    people_preview = people[:3]

    sankofa_sources = [
        {
            "source_id": "src-nmaahc-sankofa",
            "locator": "Material educativo sobre símbolos Adinkra",
            "note": "Nome, origem e significado de Sankofa.",
        },
        {
            "source_id": "src-unesco-gha-v5",
            "locator": "Capítulos sobre a África Ocidental",
            "note": "Contexto dos povos Akan.",
        },
    ]

    # ---- ambiente Jinja ----
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES)),
        autoescape=select_autoescape(["html", "xml"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["data_br"] = data_br

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

    common = {
        "site": site,
        "counts": counts,
        "period_labels": PERIOD_LABELS,
        "theme_labels": THEME_LABELS,
        "area_labels": AREA_LABELS,
        "sources_by_id": sources_by_id,
        "modules": modules,
    }

    written: list[str] = []

    def render(
        out_path: str,
        template: str,
        active: str,
        title: str,
        description: str,
        **extra: Any,
    ) -> None:
        base = "../" * out_path.count("/")
        context = dict(common)
        context.update(
            {
                "base": base,
                "active_nav": active,
                "page_title": title,
                "page_description": description,
            }
        )
        context.update(extra)
        html = env.get_template(template).render(**context)
        target = DIST / out_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding="utf-8")
        written.append(out_path)

    render(
        "index.html",
        "home.html",
        "home",
        "Sankofa 360 — Voltar ao passado para transformar o presente",
        site["description"],
        timeline_preview=timeline_preview,
        people_preview=people_preview,
    )

    render(
        "sankofa/index.html",
        "sankofa.html",
        "sankofa",
        "Sankofa: o pássaro que olha para trás — Sankofa 360",
        "O que é Sankofa, símbolo Adinkra do povo Akan: origem, significado e uso responsável no projeto.",
        media_passaro=media_by_id["media-sankofa-passaro"],
        sankofa_sources=sankofa_sources,
    )

    render(
        "jornadas/index.html",
        "journeys.html",
        "journeys",
        "As seis jornadas — Sankofa 360",
        "Seis jornadas sobre ancestralidade, escravização, abolição, cultura, racismo e transformação.",
    )

    for index, module in enumerate(modules):
        sections = [item for item in content_items if item["module_id"] == module["id"]]
        refs: list[dict[str, Any]] = list(module.get("source_refs", []))
        for section in sections:
            refs.extend(section.get("source_refs", []))
        related_events = [event for event in timeline_events if event.get("module_id") == module["id"]]
        prev_module = modules[index - 1] if index > 0 else None
        next_module = modules[index + 1] if index + 1 < len(modules) else None

        render(
            f"jornadas/{module['slug']}/index.html",
            "journey.html",
            "journeys",
            f"{module['title']} — Sankofa 360",
            module["summary"],
            module=module,
            sections=sections,
            module_sources=dedupe_refs(refs),
            related_events=related_events,
            prev_module=prev_module,
            next_module=next_module,
        )

    render(
        "linha-do-tempo/index.html",
        "timeline.html",
        "timeline",
        "Linha do tempo — Sankofa 360",
        "Marcos históricos entre a África e o Brasil, com contexto, fontes e filtros por período.",
        timeline_events=timeline_events,
    )

    render(
        "personalidades/index.html",
        "people.html",
        "people",
        "Personalidades — Sankofa 360",
        "Perfis de personalidades negras brasileiras: resistência, literatura, ciência, arte e pensamento.",
        people=people,
    )

    for index, person in enumerate(people):
        prev_person = people[index - 1] if index > 0 else None
        next_person = people[index + 1] if index + 1 < len(people) else None
        render(
            f"personalidades/{person['slug']}/index.html",
            "person.html",
            "people",
            f"{person['name']} — Sankofa 360",
            person["bio_short"],
            person=person,
            prev_person=prev_person,
            next_person=next_person,
        )

    render(
        "referencias/index.html",
        "references.html",
        "references",
        "Referências — Sankofa 360",
        "Catálogo de fontes do Sankofa 360, com instituição, autoria, data de publicação e acesso.",
        source_groups=source_groups,
    )

    render(
        "sobre/index.html",
        "about.html",
        "about",
        "Sobre o projeto — Sankofa 360",
        "O que é o Sankofa 360, para quem foi feito e quais princípios orientam o projeto.",
    )

    render(
        "creditos/index.html",
        "credits.html",
        "",
        "Créditos — Sankofa 360",
        "Tipografia, ilustrações, código e política de imagens do Sankofa 360.",
    )

    shutil.copytree(STATIC, DIST / "assets")

    print(f"build concluído: {len(written)} páginas em {DIST}")
    for path in written:
        print(f"  {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(build())
