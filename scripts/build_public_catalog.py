"""Generate a deliberately minimal public Pages index from explicit opt-in entries."""
from __future__ import annotations
import html
import json
import re
import sys
from pathlib import Path
from article_metadata import read_paper
from validate_repository import safe_public_page_url
from site_branding import approved_logo
from public_approvals import load_publication_approvals, is_approved_project, strict_json_loads
from validate_pages import reviewed_pdf, valid_pdf_registry, BANNED


def safe_text(text:str)->str:
    return re.sub(r"[\[\]<>|\n\r]", " ", text).strip()


def render(root:Path)->str:
    source=strict_json_loads((root/"config/public-projects.json").read_text(encoding="utf-8"))
    if not isinstance(source, dict) or not isinstance(source.get("projects"), list):
        raise ValueError("config/public-projects.json requires an object with projects array")
    projects=source["projects"]
    approvals=load_publication_approvals(root)
    policy_file=root/"config/pages-policy.json"
    policy=(json.loads(policy_file.read_text(encoding="utf-8")) if policy_file.is_file()
            else {"public_files": [], "approved_image_sha256": {}})
    public=[]
    for p in projects:
        if not isinstance(p, dict):
            raise ValueError("config/public-projects.json contains a non-object project")
        if p.get("visibility")!="public" or p.get("public_listing") is not True:
            continue
        url=p.get("pages_url")
        if not safe_public_page_url(url) or not is_approved_project(p, approvals):
            continue
        name=safe_text(str(p.get("title","Projekt")))
        ident=p.get("id")
        logo=None
        if isinstance(ident,str) and re.fullmatch(r"[a-z][a-z0-9-]{2,63}",ident):
            logo=approved_logo(root,policy,"assets/projects/"+ident)
        public.append((name,url,logo))
    lines=["# Publiczne projekty", "", "Ten katalog obejmuje wyłącznie projekty zatwierdzone do publikacji przez właściciela.",""]
    if not public:
        lines += ["Brak zatwierdzonych wpisów publicznych.",""]
    else:
        for title,url,logo in sorted(public):
            if logo:
                alt=html.escape("Logo projektu "+title,quote=True)
                lines.append(f'- <img src="{logo}" alt="{alt}" width="48" height="48" loading="lazy"> [{title}]({url})')
            else:
                lines.append(f"- [{title}]({url})")
        lines.append("")
    lines += ["Informacje o badaniach i wynikach znajdują się w kanonicznych repozytoriach projektów. Nie publikuje się tutaj danych uczestników.",""]
    return "\n".join(lines)


PDF_HEADING = "## Manuskrypty PDF"


def render_pdf_section(root: Path) -> str:
    policy = strict_json_loads((root / "config/pages-policy.json").read_text(encoding="utf-8"))
    program = strict_json_loads((root / "program.json").read_text(encoding="utf-8"))
    if not valid_pdf_registry(policy):
        raise ValueError("Invalid reviewed PDF registry")
    records = {p["id"]: p for p in strict_json_loads((root / "manuscripts/catalog.json").read_text(encoding="utf-8"))["papers"]}
    lines = [PDF_HEADING, "", "Szkice i publikacje z dostępnym PDF; etap nie oznacza akceptacji przez czasopismo.", ""]
    if program.get("repository_visibility") != "public" and policy.get("approved_pdf_sha256"):
        raise ValueError("PDF publication requires public programme")
    stages = {"concept": "koncepcja", "protocol": "protokół", "preregistered": "prerejestracja",
              "collection": "zbieranie danych", "analysis": "analiza", "draft": "szkic",
              "submitted": "zgłoszony", "accepted": "zaakceptowany", "published": "opublikowany",
              "archived": "archiwalny", "withdrawn": "wycofany"}
    for name in sorted(policy.get("approved_pdf_sha256", {})):
        ident = Path(name).stem
        if ident not in records or not reviewed_pdf(root / "site", name, policy):
            raise ValueError("Unreviewed or unregistered PDF: " + ident)
        path = root / "manuscripts" / ident / "paper.json"
        if path.is_symlink() or path.parent.is_symlink():
            raise ValueError("Unsafe metadata path")
        record = read_paper(path.parent)
        if (record.get("id") != ident or record.get("title") != records[ident]["title"]
                or record.get("owner", {}).get("mode") != "local"
                or record.get("owner", {}).get("repository") != program.get("repository_full_name")):
            raise ValueError("PDF metadata mismatch: " + ident)
        title = record["title"]
        stage = record.get("publication_stage")
        if stage not in stages or not isinstance(title, str) or not title.strip() or any(p.search(title) for p in BANNED) or any(ord(c) < 32 for c in title):
            raise ValueError("Invalid public title or stage: " + ident)
        title = safe_text(title).replace("*", "\\*").replace("_", "\\_").replace("`", "\\`")
        lines.append(f"- **{ident}**: {title}. Etap: {stages[stage]}. [PDF]({name})")
    if len(lines) == 4:
        lines.append("Obecnie nie ma udostępnionych plików PDF.")
    return "\n".join(lines) + "\n"


def render_articles(root: Path) -> str:
    path = root / "site/articles.md"
    if path.is_symlink() or path.parent.is_symlink():
        raise ValueError("Unsafe article page")
    original = path.read_text(encoding="utf-8")
    return original.split("\n" + PDF_HEADING, 1)[0].rstrip() + "\n\n" + render_pdf_section(root)


def main(argv:list[str]|None=None)->int:
    root=Path(__file__).resolve().parents[1]
    path=root/"site/projects.md"
    try:
        rendered=render(root)
        articles=render_articles(root)
    except (OSError, ValueError) as exc:
        print(f"FAIL: invalid project catalog source ({type(exc).__name__})", file=sys.stderr)
        return 1
    path.write_text(rendered,encoding="utf-8")
    (root/"site/articles.md").write_text(articles, encoding="utf-8")
    print("Public project catalog generated; unapproved entries excluded")
    return 0

if __name__=="__main__": sys.exit(main())
