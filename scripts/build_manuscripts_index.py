"""Generate a simple, uniform manuscripts/INDEX.md for any ARC repository.

Marks every entry as LOCAL (directory in manuscripts/MSC-*) or SUBMODULE
(external repository from .gitmodules) without duplicating manuscript content.
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def parse_gitmodules(root: Path) -> list[dict[str, str]]:
    gm = root / ".gitmodules"
    if not gm.is_file():
        return []
    entries: list[dict[str, str]] = []
    current: dict[str, str] = {}
    for line in gm.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("[submodule "):
            if current.get("path"):
                entries.append(current)
            current = {}
        elif "=" in s:
            key, val = (part.strip() for part in s.split("=", 1))
            if key in {"path", "url"}:
                current[key] = val
    if current.get("path"):
        entries.append(current)
    return entries


def gitlink_shas(root: Path) -> dict[str, str]:
    try:
        res = subprocess.run(
            ["git", "ls-files", "--stage"],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        )
    except OSError:
        return {}
    out: dict[str, str] = {}
    for line in res.stdout.splitlines():
        if line.startswith("160000 "):
            parts = line.split("\t", 1)
            if len(parts) == 2:
                out[parts[1].strip()] = parts[0].split()[1][:7]
    return out


def submodule_articles(root: Path) -> dict[str, list[str]]:
    owners = root / "config/manuscript-owners.json"
    if not owners.is_file():
        return {}
    data = json.loads(owners.read_text(encoding="utf-8"))
    mapped: dict[str, list[str]] = {}
    for item in data.get("papers", []):
        sp = item.get("submodule_path")
        if sp:
            mapped.setdefault(sp, []).append(item["id"])
    return {k: sorted(v) for k, v in mapped.items()}


def build_index(root: Path = ROOT) -> str:
    ms_dir = root / "manuscripts"
    modules = parse_gitmodules(root)
    subs = [s for s in modules if s["path"].startswith("manuscripts/")]
    sw_subs = [s for s in modules if not s["path"].startswith("manuscripts/")]
    sub_paths = {s["path"] for s in subs}
    locals_ = sorted(
        p.name for p in ms_dir.iterdir()
        if p.is_dir() and p.name.startswith("MSC-")
        and p.relative_to(root).as_posix() not in sub_paths
    )
    shas = gitlink_shas(root)
    mapped = submodule_articles(root)
    program = root / "program.json"
    programme = json.loads(program.read_text(encoding="utf-8")).get("programme") if program.is_file() else None

    lines = [
        f"# Indeks manuskryptów — `{programme or root.name}`",
        "",
        "Plik generowany przez `scripts/build_manuscripts_index.py`. "
        "Jednoznacznie oddziela lokalne katalogi (`LOCAL`) od submodułów (`SUBMODULE`).",
        "",
        f"- Lokalne manuskrypty (`LOCAL`): **{len(locals_)}**",
        f"- Submoduły manuskryptów (`SUBMODULE`): **{len(subs)}**",
    ]
    if sw_subs:
        lines.append(f"- Submoduły oprogramowania (`SOFTWARE`): **{len(sw_subs)}**")
    lines.extend(["", "## Manuskrypty", "", "| ID / Submoduł | Typ | Ścieżka / SHA | Powiązane artykuły |", "| --- | --- | --- | --- |"])

    for sub in sorted(subs, key=lambda x: x["path"]):
        path = sub["path"]
        name = Path(path).name
        sha = shas.get(path, "—")
        art = ", ".join(mapped.get(path, [])) or "—"
        url = sub.get("url", "").removesuffix(".git")
        link = f"[{name}]({url})" if url else f"`{name}`"
        lines.append(f"| {link} | `SUBMODULE` | `{path}` @ `{sha}` | {art} |")

    for mid in locals_:
        filename = "article.yaml" if (ms_dir / mid / "article.yaml").is_file() else "README.md"
        lines.append(f"| [{mid}]({mid}/{filename}) | `LOCAL` | `manuscripts/{mid}` | — |")

    if sw_subs:
        lines.extend(["", "## Submoduły oprogramowania", "", "| Nazwa | Ścieżka | SHA |", "| --- | --- | --- |"])
        for sub in sorted(sw_subs, key=lambda x: x["path"]):
            path = sub["path"]
            name = Path(path).name
            sha = shas.get(path, "—")
            lines.append(f"| `{name}` | `{path}` | `{sha}` |")

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail with exit code 1 if manuscripts/INDEX.md is out of date.",
    )
    args = parser.parse_args()
    target = ROOT / "manuscripts/INDEX.md"
    expected = build_index(ROOT)
    if args.check:
        if not target.is_file():
            print(f"FAIL: missing {target.relative_to(ROOT)} (run python scripts/build_manuscripts_index.py)")
            return 1
        actual = target.read_text(encoding="utf-8")
        if actual != expected:
            print(f"FAIL: stale {target.relative_to(ROOT)} (run python scripts/build_manuscripts_index.py)")
            return 1
        print(f"PASS: {target.relative_to(ROOT)} is up to date")
        return 0
    target.write_text(expected, encoding="utf-8", newline="\n")
    print(f"Wrote {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
