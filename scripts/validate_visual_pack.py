#!/usr/bin/env python3
"""Validate a Product Blueprint ImageGen visual-pack JSON manifest."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any


REQUIRED_VISUAL_FIELDS = {
    "id",
    "title",
    "purpose",
    "audience",
    "aspect_ratio",
    "source_canon_ids",
    "required_labels",
    "prompt",
}


def load_manifest(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise SystemExit("Manifest must be a JSON object.")
    return data


def collect_canon_ids(value: Any) -> set[str]:
    ids: set[str] = set()
    if isinstance(value, dict):
        item_id = value.get("id")
        if isinstance(item_id, str) and item_id:
            ids.add(item_id)
        for child in value.values():
            ids.update(collect_canon_ids(child))
    elif isinstance(value, list):
        for child in value:
            ids.update(collect_canon_ids(child))
    return ids


def validate_manifest(data: dict[str, Any]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    canon = data.get("product_canon")
    visuals = data.get("visual_pack")

    if not isinstance(canon, dict):
        errors.append("Missing or invalid top-level object: product_canon")
        canon = {}
    if not isinstance(visuals, list) or not visuals:
        errors.append("Missing or invalid non-empty top-level array: visual_pack")
        visuals = []

    canon_ids = collect_canon_ids(canon)
    visual_ids: set[str] = set()
    module_colors: dict[str, str] = {}

    for index, visual in enumerate(visuals):
        prefix = f"visual_pack[{index}]"
        if not isinstance(visual, dict):
            errors.append(f"{prefix} must be an object.")
            continue

        missing = sorted(REQUIRED_VISUAL_FIELDS - set(visual))
        if missing:
            errors.append(f"{prefix} missing required fields: {', '.join(missing)}")

        visual_id = visual.get("id")
        if not isinstance(visual_id, str) or not visual_id:
            errors.append(f"{prefix}.id must be a non-empty string.")
            visual_id = f"<invalid-{index}>"
        elif visual_id in visual_ids:
            errors.append(f"Duplicate visual id: {visual_id}")
        else:
            visual_ids.add(visual_id)

        for field in ("source_canon_ids", "required_labels"):
            if field in visual and not isinstance(visual[field], list):
                errors.append(f"{visual_id}.{field} must be an array.")

        for canon_id in visual.get("source_canon_ids", []):
            if not isinstance(canon_id, str):
                errors.append(f"{visual_id}.source_canon_ids contains a non-string value.")
            elif canon_id not in canon_ids:
                errors.append(f"{visual_id} references unknown canon id: {canon_id}")

        for dep in visual.get("depends_on", []):
            if not isinstance(dep, str):
                errors.append(f"{visual_id}.depends_on contains a non-string value.")

        colors = visual.get("module_colors", {})
        if colors is not None and not isinstance(colors, dict):
            errors.append(f"{visual_id}.module_colors must be an object when present.")
            colors = {}
        for module_id, color in colors.items():
            if not isinstance(module_id, str) or not isinstance(color, str):
                errors.append(f"{visual_id}.module_colors keys and values must be strings.")
                continue
            if module_id not in canon_ids:
                warnings.append(f"{visual_id} assigns a color to unknown canon id: {module_id}")
            if not re.fullmatch(r"#[0-9A-Fa-f]{6}", color):
                errors.append(f"{visual_id}.module_colors.{module_id} must be a #RRGGBB color.")
            existing = module_colors.get(module_id)
            if existing and existing.lower() != color.lower():
                errors.append(
                    f"Module color conflict for {module_id}: {existing} vs {color} in {visual_id}"
                )
            module_colors[module_id] = color

        prompt = visual.get("prompt", "")
        if isinstance(prompt, str) and len(prompt) > 2500:
            warnings.append(f"{visual_id}.prompt is long; consider splitting the visual.")

    for visual in visuals:
        if not isinstance(visual, dict):
            continue
        visual_id = visual.get("id", "<invalid>")
        for dep in visual.get("depends_on", []):
            if isinstance(dep, str) and dep not in visual_ids:
                errors.append(f"{visual_id} depends on unknown visual id: {dep}")

    return errors, warnings


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: validate_visual_pack.py <manifest.json>", file=sys.stderr)
        return 2

    manifest = load_manifest(Path(argv[1]))
    errors, warnings = validate_manifest(manifest)

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)

    if errors:
        print(f"Validation failed: {len(errors)} error(s), {len(warnings)} warning(s).", file=sys.stderr)
        return 1

    print(f"Validation passed: 0 errors, {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
