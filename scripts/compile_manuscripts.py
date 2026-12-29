"""Compile all ARC Neuro LaTeX drafts using an isolated temporary directory.

Smoke test only: successful PDF creation is not scientific peer review.
Used by GitHub-hosted CI and manual local builds of trusted sources.
"""
from __future__ import annotations
import argparse
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUBMISSION_SOURCES = ("abstract_submission.tex", "anonymous_manuscript.tex", "title_page.tex")


def run_direct_build(src: Path, dest: Path, bibliography: bool, timeout: int) -> subprocess.CompletedProcess:
    """Build without latexmk for Windows TeX distributions affected by latexmk crashes."""
    common = ["-no-shell-escape", "-halt-on-error", "-file-line-error",
              "-interaction=nonstopmode", f"-output-directory={dest}", src.name]
    pdflatex = shutil.which("pdflatex")
    passes = 2
    if bibliography:
        biber = shutil.which("biber")
        passes = 1
    else:
        biber = None

    result = subprocess.run(
        [pdflatex, *common], cwd=src.parent, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, text=True, errors="replace", check=False,
        timeout=timeout,
    )
    if result.returncode != 0:
        return result

    if bibliography:
        result = subprocess.run(
            [biber, f"--output-directory={dest}", src.stem], cwd=src.parent,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True, errors="replace", check=False,
            timeout=timeout,
        )
        if result.returncode != 0:
            return result
        passes = 2

    for _ in range(passes):
        result = subprocess.run(
            [pdflatex, *common], cwd=src.parent, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True, errors="replace", check=False,
            timeout=timeout,
        )
        if result.returncode != 0:
            return result
    return result


def valid_pdf(pdfinfo: str, pdf: Path, timeout: int) -> bool:
    """Reject unreadable or empty local PDF candidates before replacement."""
    result = subprocess.run(
        [pdfinfo, str(pdf)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, errors="replace", timeout=timeout, check=False,
    )
    return result.returncode == 0 and bool(
        re.search(r"^Pages:\s+[1-9][0-9]*\s*$", result.stdout, re.MULTILINE)
    )


def compile_all(root: Path = ROOT, timeout: int = 40, pdf_dir: Path | None = None, *, in_place: bool = False) -> list[str]:
    root = root.resolve()
    if in_place and pdf_dir is not None:
        return ['Choose either in-place output or PDF export, not both']
    if in_place and (root / 'manuscripts').is_symlink():
        return ['Symlinked manuscript directory denied']
    if pdf_dir is not None:
        build = root / 'build'
        pdf_dir = pdf_dir.absolute()
        if (build.is_symlink() or pdf_dir.resolve() != pdf_dir or pdf_dir.parent != build
                or pdf_dir.name == 'site' or pdf_dir.exists() or pdf_dir.is_symlink()):
            return ['PDF export requires a new non-symlink direct child of build/, except build/site']
    errors: list[str] = []
    latexmk = shutil.which("latexmk")
    if shutil.which("pdflatex") is None or latexmk is None:
        return ["pdflatex or latexmk is unavailable; compilation NOT_RUN"]
    # User builds stage every PDF in a private run directory under build/.
    # The default CI smoke test continues to use the system temporary directory.
    run_parent = None
    pdfinfo = None
    if in_place:
        pdfinfo = shutil.which("pdfinfo")
        if pdfinfo is None:
            return ["pdfinfo is unavailable; local PDF integrity validation NOT_RUN"]
        build = root / "build"
        if build.is_symlink() or (build.exists() and not build.is_dir()):
            return ["Unsafe local build directory"]
        try:
            build.mkdir(exist_ok=True)
        except OSError as exc:
            return [f"Cannot create build directory: {exc}"]
        run_parent = build
    try:
        run_directory = tempfile.TemporaryDirectory(prefix="arc-neuro-pdf-", dir=run_parent)
    except OSError as exc:
        return [f"Cannot create isolated PDF build directory: {exc}"]
    with run_directory as tmp:
        try:
            catalog = json.loads((root / "manuscripts/catalog.json").read_text(encoding="utf-8"))
            records = catalog["papers"]
            if not isinstance(records, list) or not all(
                isinstance(p, dict) and isinstance(p.get("id"), str) for p in records
            ):
                raise ValueError("Invalid paper records")
            expected = {p["id"] for p in records}
        except (OSError, ValueError, TypeError, KeyError) as exc:
            return [f"Invalid manuscript catalog: {exc}"]
        files = sorted((root / "manuscripts").glob("MSC-*/main.tex"))
        actual = {src.parent.name for src in files}
        if actual != expected or len(expected) != len(records):
            errors.append(f"Catalog mismatch: missing={sorted(expected-actual)}, extra={sorted(actual-expected)}")
            if in_place:
                return errors
        staging = Path(tmp) / "export"
        staging.mkdir()
        staged_ids = set()
        # Check optional submission wrappers without adding them to the manuscript catalog or exports.
        submission_sources = [src.parent / name for src in files for name in SUBMISSION_SOURCES
                              if (src.parent / name).exists() or (src.parent / name).is_symlink()]
        for src in [*files, *submission_sources]:
            rel = src.relative_to(root).as_posix()
            if in_place and src.name == "main.tex":
                output = src.parent / (src.parent.name + ".pdf")
                if output.is_symlink() or (output.exists() and not output.is_file()):
                    errors.append(f"{output.relative_to(root)}: unsafe output path")
                    continue
            dest = Path(tmp) / src.parent.name
            if src.name != "main.tex":
                dest = dest / src.stem
            if not src.is_file() or src.is_symlink() or src.parent.is_symlink():
                errors.append(f"{rel}: symlink denied")
                continue
            try:
                dest.mkdir(parents=True, exist_ok=True)
                source = src.read_text(encoding="utf-8")
                apa = bool(re.search(r"\\documentclass\s*(?:\[[^\]]*\])?\s*\{apa7\}", source))
                bibliography = apa or r"\bibliography{" in source or r"\addbibresource{" in source
                if bibliography and shutil.which("biber") is None:
                    errors.append(f"{rel}: biber unavailable")
                    continue
                # latexmk resolves cross-references even without a bibliography.
                command = [latexmk, "-norc", "-pdf", "-halt-on-error",
                           "-interaction=nonstopmode", "-Werror",
                           "-pdflatex=pdflatex -no-shell-escape -file-line-error %O %S",
                           f"-outdir={dest}", src.name]
                result = subprocess.run(
                    command,
                    cwd=src.parent, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                    text=True, errors="replace", timeout=max(timeout, 180), check=False,
                )
                pdf = dest / f"{src.stem}.pdf"
                latexmk_crashed = (
                    result.returncode == 4294967295
                    or "Corrupted regexp opcode" in result.stdout
                )
                if latexmk_crashed:
                    result = run_direct_build(src, dest, bibliography, max(timeout, 180))
                if result.returncode != 0 or not pdf.is_file() or pdf.stat().st_size < 300:
                    lines = result.stdout.splitlines()
                    detail = next((line.strip() for line in lines if line.startswith("!") or re.search(r":\d+:\s*(?:LaTeX|Package|Undefined|Missing|Extra|Emergency)", line) or "ERROR -" in line), "")
                    if not detail:
                        detail = "\n".join(lines[-25:])
                    errors.append(f"{rel}: LaTeX FAIL exit={result.returncode} {detail}")
                elif (
                    not (dest / f"{src.stem}.log").is_file()
                    or re.search(
                        r"(?:Citation .* undefined|Reference .* undefined|There were undefined (?:references|citations))",
                        (dest / f"{src.stem}.log").read_text(errors="replace"),
                        re.IGNORECASE,
                    )
                    or (bibliography and (
                        not (dest / f"{src.stem}.blg").is_file()
                        or "ERROR -" in (dest / f"{src.stem}.blg").read_text(errors="replace")
                    ))
                ):
                    errors.append(f"{rel}: bibliography/reference validation failed")
                elif in_place and src.name == "main.tex" and not valid_pdf(
                    pdfinfo, pdf, max(timeout, 180)
                ):
                    errors.append(f"{rel}: PDF integrity validation failed")
                else:
                    if src.name == "main.tex" and (pdf_dir is not None or in_place):
                        shutil.copyfile(pdf, staging / (src.parent.name + ".pdf"))
                        staged_ids.add(src.parent.name)
                    print(f"PASS PDF: {rel}")
            except (subprocess.TimeoutExpired, OSError, UnicodeError) as exc:
                errors.append(f"{rel}: {type(exc).__name__}")
        if not errors and pdf_dir is not None:
            shutil.copytree(staging, pdf_dir)
        if in_place:
            for src in files:
                output = src.parent / (src.parent.name + '.pdf')
                candidate_source = staging / output.name
                if src.parent.name not in staged_ids:
                    continue
                try:
                    if (src.parent.is_symlink() or output.is_symlink()
                            or (output.exists() and not output.is_file())):
                        raise OSError('Unsafe output path')
                    # Stage on the destination filesystem for an atomic replacement.
                    with tempfile.TemporaryDirectory(prefix='.arc-pdf-', dir=src.parent) as local:
                        candidate = Path(local) / output.name
                        shutil.copyfile(candidate_source, candidate)
                        candidate.replace(output)
                    print(f'SAVED PDF: {output.relative_to(root)}')
                except OSError as exc:
                    errors.append(f'{output.relative_to(root)}: {exc}')
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--pdf-dir", type=Path, help="Export candidates outside public site after successful compilation")
    output.add_argument("--in-place", action="store_true", help="Save ID.pdf beside each main.tex after successful compilation")
    args = parser.parse_args()
    errors = compile_all(args.root, pdf_dir=args.pdf_dir, in_place=args.in_place)
    for err in errors:
        print("FAIL:", err)
    print("arc-neuro-latex:", "FAIL" if errors else "PASS")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
