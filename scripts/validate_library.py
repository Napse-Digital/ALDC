#!/usr/bin/env python3
"""Validate the repository's portable skill and prompt catalogs (stdlib only)."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def frontmatter(path: Path) -> tuple[dict[str, str], list[str]]:
    errors: list[str] = []
    content = path.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        return {}, [f"{path.name}: missing YAML frontmatter"]
    end = content.find("\n---", 4)
    if end < 0:
        return {}, [f"{path.name}: unterminated YAML frontmatter"]

    values: dict[str, str] = {}
    seen_keys: set[str] = set()
    block = content[4:end]
    for line in block.splitlines():
        match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*?)\s*$", line)
        if match:
            key = match.group(1)
            if key in seen_keys:
                errors.append(f"{path.name}: duplicate frontmatter key {key}")
            seen_keys.add(key)
            values[key] = match.group(2).strip().strip('"').strip("'")
        nested = re.match(r"^\s+invocation:\s*([A-Za-z_-]+)\s*$", line)
        if nested:
            values["metadata.invocation"] = nested.group(1)
    return values, errors



CONTRACT_ID = re.compile(r"^NAPSE-[A-Z]+-\d{3}$")
CONTRACT_STATUSES = {"draft", "proposed", "approved", "deprecated", "retired"}
CONTRACT_FIELDS = ("id", "version", "status", "owner", "approver", "scope", "consumers")
CONTRACT_SECTIONS = (
    "## Purpose",
    "## Scope and exclusions",
    "## Normative requirements",
    "## Actors and trust boundaries",
    "## Threats and failure modes",
    "## Enforcement",
    "## Evidence and conformance tests",
    "## Exceptions",
    "## Compatibility and migration",
    "## Change log",
)


def validate_governance_contracts(root: Path = ROOT) -> list[str]:
    """Validate contract metadata and required normative sections, not policy correctness."""
    directory = root / "governance" / "napse"
    if not directory.exists():
        return []

    errors: list[str] = []
    contract_files = sorted(
        path for path in directory.glob("*.md") if path.name != "README.md"
    )
    seen_ids: set[str] = set()
    for path in contract_files:
        relative = path.relative_to(root)
        meta, parse_errors = frontmatter(path)
        errors.extend(f"{relative}: {error}" for error in parse_errors)
        for field in CONTRACT_FIELDS:
            if not meta.get(field):
                errors.append(f"{relative}: missing frontmatter field {field}")
        contract_id = meta.get("id", "")
        if contract_id and not CONTRACT_ID.fullmatch(contract_id):
            errors.append(f"{relative}: id must match NAPSE-<DOMAIN>-NNN")
        if contract_id in seen_ids:
            errors.append(f"{relative}: duplicate contract id {contract_id}")
        seen_ids.add(contract_id)

        if meta.get("status") not in CONTRACT_STATUSES:
            errors.append(f"{relative}: invalid contract status")
        content = path.read_text(encoding="utf-8")
        for section in CONTRACT_SECTIONS:
            if section not in content:
                errors.append(f"{relative}: missing required section {section}")

        if meta.get("status") == "approved":
            for field in ("owner", "approver", "effective_date", "approval_record"):
                value = meta.get(field, "")
                if not value or value in {"pending-designation", "unassigned", "null", "none"}:
                    errors.append(
                        f"{relative}: approved contract requires valid {field}"
                    )
    return errors


def validate_repository(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    errors.extend(validate_governance_contracts(root))
    skill_files = sorted((root / "skills").glob("*/SKILL.md"))
    seen_names: set[str] = set()

    if not skill_files:
        errors.append("No skills/*/SKILL.md files found")

    for path in skill_files:
        meta, parse_errors = frontmatter(path)
        errors.extend(parse_errors)
        folder = path.parent.name
        name = meta.get("name", "")
        description = meta.get("description", "")
        invocation = meta.get("metadata.invocation", "")
        if not SLUG.fullmatch(folder):
            errors.append(f"{path.relative_to(root)}: directory must be kebab-case")
        if name != folder:
            errors.append(f"{path.relative_to(root)}: frontmatter name must match directory ({folder})")
        if name in seen_names:
            errors.append(f"{path.relative_to(root)}: duplicate skill name {name}")
        seen_names.add(name)
        if not description or len(description) > 1024:
            errors.append(f"{path.relative_to(root)}: description must contain 1..1024 characters")
        if invocation not in {"explicit", "implicit"}:
            errors.append(f"{path.relative_to(root)}: metadata.invocation must be explicit or implicit")

    prompt_files = sorted(
        path for cycle in ("sldc", "aldc")
        for path in (root / "prompts" / cycle).glob("*.md")
        if path.name != "README.md"
    )
    seen_ids: set[str] = set()
    for path in prompt_files:
        meta, parse_errors = frontmatter(path)
        errors.extend(parse_errors)
        for field in ("id", "version", "status", "owner", "purpose", "trigger"):
            if not meta.get(field):
                errors.append(f"{path.relative_to(root)}: missing frontmatter field {field}")
        prompt_id = meta.get("id", "")
        if prompt_id and prompt_id in seen_ids:
            errors.append(f"{path.relative_to(root)}: duplicate prompt id {prompt_id}")
        seen_ids.add(prompt_id)

    # Catalog completeness: every skill and every stage prompt must be discoverable.
    skills_index = root / "skills" / "README.md"
    if skills_index.exists():
        index_text = skills_index.read_text(encoding="utf-8")
        for path in skill_files:
            relative = f"{path.parent.name}/SKILL.md"
            if relative not in index_text:
                errors.append(f"skills/README.md: missing catalog link for {relative}")
    else:
        errors.append("skills/README.md is missing")

    prompts_index = root / "prompts" / "README.md"
    if prompts_index.exists():
        index_text = prompts_index.read_text(encoding="utf-8")
        for path in prompt_files:
            relative = f"{path.parent.name}/{path.name}"
            if relative not in index_text:
                errors.append(f"prompts/README.md: missing catalog link for {relative}")
    else:
        errors.append("prompts/README.md is missing")

    # Check relative links in the two canonical catalogs and the root entrypoint.
    for relative_doc in ("README.md", "skills/README.md", "prompts/README.md", "governance/napse/README.md", "aldc/README.md"):
        doc = root / relative_doc
        if not doc.exists():
            if relative_doc in {"README.md", "skills/README.md", "prompts/README.md"}:
                errors.append(f"{relative_doc} is missing")
            continue
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            target = target.split("#", 1)[0].split("?", 1)[0].strip()
            if not target or re.match(r"^(https?://|mailto:|tel:)", target):
                continue
            resolved = (doc.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{relative_doc}: broken local link {target}")

    contract_dir = root / "governance" / "napse"
    if contract_dir.exists():
        for doc in sorted(contract_dir.glob("*.md")):
            if doc.name == "README.md":
                continue
            for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                target = target.split("#", 1)[0].split("?", 1)[0].strip()
                if not target or re.match(r"^(https?://|mailto:|tel:)", target):
                    continue
                if not (doc.parent / target).resolve().exists():
                    errors.append(f"{doc.relative_to(root)}: broken local link {target}")

    return errors


def main() -> int:
    errors = validate_repository()
    if errors:
        print("Repository validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
