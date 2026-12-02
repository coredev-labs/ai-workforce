"""Valida os contratos estruturais da fundação sem dependências externas."""

import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DIRECTORIES = (
    "agents", "skills", "knowledge", "standards", "workflows", "templates",
    "policies", "evals", "registry", "adapters", "scripts", "docs",
)


def main():
    for directory in DIRECTORIES:
        if not (ROOT / directory).is_dir():
            raise ValueError(f"Diretório ausente: {directory}")

    catalog = ROOT / "knowledge/source-registry.yaml"
    source_data = catalog.read_text(encoding="utf-8").splitlines()[1:]
    sources = json.loads("\n".join(source_data))["sources"]
    identifiers = set()
    required = {
        "id", "name", "url", "category", "intended_use", "status", "artifact",
        "revision", "license", "evidence", "reviewed_at", "reviewer",
    }
    for source in sources:
        if required - source.keys():
            raise ValueError(f"Fonte com campos ausentes: {source}")
        identifier = source["id"]
        if identifier in identifiers or not urlsplit(source["url"]).netloc:
            raise ValueError(f"Identificador duplicado ou URL inválida: {identifier}")
        identifiers.add(identifier)

    for path in (ROOT / "templates").rglob("SKILL.md"):
        frontmatter = path.read_text(encoding="utf-8").split("---", 2)[1]
        name = re.search(r"^name: (.+)$", frontmatter, re.MULTILINE)
        description = re.search(r"^description: (.+)$", frontmatter, re.MULTILINE)
        if (
            not name or name[1] != path.parent.name or len(name[1]) > 64
            or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name[1])
            or not description or not 1 <= len(description[1].strip()) <= 1024
        ):
            raise ValueError(f"Frontmatter inválido: {path.relative_to(ROOT)}")
    print(f"Estrutura, catálogo com {len(sources)} fontes e modelo de skill verificados.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, IndexError) as error:
        sys.exit(str(error))
