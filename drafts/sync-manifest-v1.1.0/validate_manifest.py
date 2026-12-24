#!/usr/bin/env python3
"""Validate a central sync manifest using JSON Schema plus cross-entry safety checks."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker


_WINDOWS_RESERVED = re.compile(
    r"^(?:CON|PRN|AUX|NUL|CONIN\$|CONOUT\$|COM[1-9]|LPT[1-9])(?:\..*)?$",
    re.IGNORECASE,
)


def _safe_repository_path(value: str) -> bool:
    """Accept only unambiguous, portable, repository-relative POSIX paths."""
    if not value or value.startswith("/") or "\\" in value or ":" in value:
        return False
    if any(ord(char) < 32 or ord(char) == 127 for char in value):
        return False
    segments = value.split("/")
    if any(segment in ("", ".", "..") for segment in segments):
        return False
    for segment in segments:
        if segment.endswith((".", " ")):
            return False
        if segment.casefold() == ".git" or _WINDOWS_RESERVED.fullmatch(segment):
            return False
    return True


def _safe_repository_identifier(value: str) -> bool:
    """Reject malformed owner/repository identifiers before any API/path use."""
    parts = value.split("/")
    return (
        len(parts) == 2
        and all(part not in ("", ".", "..") and not part.endswith(".") for part in parts)
    )


def _version_tuple(value: str) -> tuple[int, int, int]:
    """Parse the stable MAJOR.MINOR.PATCH form accepted by the manifest schema."""
    return tuple(int(part) for part in value.split("."))


def validate_manifest_data(manifest: dict, schema: dict) -> list[str]:
    errors: list[str] = []
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors.extend(
        f"schema: {error.json_path}: {error.message}"
        for error in validator.iter_errors(manifest)
    )
    if errors:
        return errors

    current_version = _version_tuple(manifest["central_standards_version"])
    seen_repositories: set[str] = set()
    for index, target in enumerate(manifest["targets"]):
        repository = target["repository"]
        last_applied = target["last_applied"]
        if last_applied is not None:
            applied_version_text = last_applied["central_version"]
            applied_version = _version_tuple(applied_version_text)
            if applied_version > current_version:
                errors.append(
                    f"targets[{index}].last_applied.central_version: applied version "
                    f"{applied_version_text!r} is newer than current central "
                    f"version {manifest['central_standards_version']!r}"
                )
        if not _safe_repository_identifier(repository):
            errors.append(
                f"targets[{index}].repository: unsafe owner/repository identifier {repository!r}"
            )
        repository_key = repository.casefold()
        if repository_key in seen_repositories:
            errors.append(f"targets[{index}]: duplicate repository {repository!r}")
        seen_repositories.add(repository_key)

        # Validate managed paths and exclusion patterns under their respective rules.
        for path_index, managed in enumerate(target["managed_paths"]):
            for field in ("source_path", "target_path"):
                path = managed[field]
                if any(char in path for char in "*?[]"):
                    errors.append(
                        f"targets[{index}].managed_paths[{path_index}].{field}: "
                        f"wildcards are not allowed in managed paths {path!r}"
                    )
                    continue
                if not _safe_repository_path(path):
                    errors.append(
                        f"targets[{index}].managed_paths[{path_index}].{field}: "
                        f"unsafe repository-relative path {path!r}"
                    )

        exclusion_paths: list[tuple[str, str]] = []
        for exclusion_index, exclusion in enumerate(target["exclusions"]):
            if any(char in exclusion for char in "*?[]"):
                errors.append(
                    f"targets[{index}].exclusions[{exclusion_index}]: "
                    f"wildcards are not allowed in literal exclusion paths {exclusion!r}"
                )
                continue
            if not _safe_repository_path(exclusion):
                errors.append(
                    f"targets[{index}].exclusions[{exclusion_index}]: "
                    f"unsafe repository-relative exclusion path {exclusion!r}"
                )
                continue
            exclusion_paths.append((exclusion.casefold(), exclusion))

        # Exclusions may not equal, contain, or be contained by managed destinations.
        for exclusion_key, exclusion in exclusion_paths:
            for path_index, managed in enumerate(target["managed_paths"]):
                target_path = managed["target_path"]
                target_key = target_path.casefold()
                if (
                    exclusion_key == target_key
                    or exclusion_key.startswith(target_key + "/")
                    or target_key.startswith(exclusion_key + "/")
                ):
                    errors.append(
                        f"targets[{index}].exclusions: exclusion {exclusion!r} overlaps "
                        f"managed target path {target_path!r} at managed_paths[{path_index}]"
                    )

        # Paths are compared only within the same repository.
        seen_target_paths: list[tuple[str, str]] = []
        for path_index, managed in enumerate(target["managed_paths"]):
            path = managed["target_path"]
            path_key = path.casefold()
            for previous_key, previous_path in seen_target_paths:
                if (
                    path_key == previous_key
                    or path_key.startswith(previous_key + "/")
                    or previous_key.startswith(path_key + "/")
                ):
                    errors.append(
                        f"targets[{index}].managed_paths[{path_index}]: "
                        f"target path {path!r} overlaps {previous_path!r}"
                    )
            seen_target_paths.append((path_key, path))

    return errors


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: validate_manifest.py SCHEMA.json MANIFEST.json", file=sys.stderr)
        return 2
    schema_path, manifest_path = map(Path, sys.argv[1:])
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"Input/schema error: {exc}", file=sys.stderr)
        return 2

    errors = validate_manifest_data(manifest, schema)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Manifest validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
