#!/usr/bin/env python3
"""
Install (or update) Trilium themes on a Trilium server: the themes in this
repository by default, or any folders and .css files you name.

Each *.css file becomes a CSS code note with its #appTheme and #appThemeBase
labels, stored under a "Trilium Themes" note at the top of the tree. Because the
notes live in the server's database, every client that syncs with or opens that
server can pick the themes in Options -> Appearance -> Theme.

Running it again is safe: themes that already exist (matched by their #appTheme
label) have their CSS and labels updated in place instead of being duplicated.

Theme files from elsewhere don't need any special header: a file without
"#appTheme=..." in its opening comment is installed under its file name
(e.g. "My Theme.css" -> #appTheme=my-theme). Use --base to base those themes on
Trilium's modern "next" theme; by default they use the legacy base, which is
what most older community themes expect.

Uses Trilium's ETAPI. Create a token in Trilium under Options -> ETAPI.

Usage:
    python3 install_themes.py --server https://trilium.example.com --token <ETAPI token>
    python3 install_themes.py ~/my-themes --server ... --token ...      (any folder of .css themes)
    python3 install_themes.py ~/themes -r --base next --server ...      (include subfolders)
    TRILIUM_ETAPI_TOKEN=<token> python3 install_themes.py --server http://localhost:8080
    python3 install_themes.py --server ... --only cupertino-light cupertino-dark
    python3 install_themes.py --server ... --dry-run

Only the Python 3 standard library is needed.
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

FOLDER_LABEL = "triliumThemesFolder"
FOLDER_TITLE = "Trilium Themes"
CSS_MIME = "text/css"
VALID_BASES = {"next", "next-light", "next-dark"}
KEEP = object()  # leave an installed theme's #appThemeBase as it is


class Etapi:
    def __init__(self, server, token):
        self.base = server.rstrip("/") + "/etapi"
        self.token = token

    def request(self, method, path, body=None, params=None, text=False):
        url = self.base + path
        if params:
            url += "?" + urllib.parse.urlencode(params)
        headers = {"Authorization": self.token}
        data = None
        if body is not None:
            if text:
                data = body.encode("utf-8")
                headers["Content-Type"] = "text/plain; charset=utf-8"
            else:
                data = json.dumps(body).encode("utf-8")
                headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read()
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")
            if e.code == 401:
                sys.exit("Trilium rejected the ETAPI token (401). Check it under Options -> ETAPI.")
            sys.exit(f"ETAPI {method} {path} failed with HTTP {e.code}: {detail}")
        except urllib.error.URLError as e:
            sys.exit(f"Could not reach {self.base}: {e.reason}")
        if not raw:
            return None
        try:
            return json.loads(raw)
        except ValueError:
            return raw.decode("utf-8", "replace")

    def search(self, query):
        return self.request("GET", "/notes", params={"search": query})["results"]

    def create_note(self, parent_id, title, note_type, content, mime=None):
        body = {"parentNoteId": parent_id, "title": title, "type": note_type, "content": content}
        if mime:
            body["mime"] = mime
        return self.request("POST", "/create-note", body)["note"]

    def patch_note(self, note_id, changes):
        return self.request("PATCH", f"/notes/{note_id}", changes)

    def get_note(self, note_id):
        return self.request("GET", f"/notes/{note_id}")

    def put_content(self, note_id, content):
        self.request("PUT", f"/notes/{note_id}/content", content, text=True)

    def add_label(self, note_id, name, value):
        self.request("POST", "/attributes",
                     {"noteId": note_id, "type": "label", "name": name, "value": value})

    def set_label_value(self, attribute_id, value):
        self.request("PATCH", f"/attributes/{attribute_id}", {"value": value})

    def delete_attribute(self, attribute_id):
        self.request("DELETE", f"/attributes/{attribute_id}")


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "theme"


def header_title(header, loose=True):
    """Find a readable theme name in a header comment.

    Prefers an explicit "Theme: Name" (or "Name:" / "Title:") line, otherwise the
    first line with real words in it. Decorative lines such as "=====" and setup
    instructions are skipped.
    """
    lines = [l.strip().strip("/*").strip() for l in header.splitlines()]
    lines = [l for l in lines if re.search(r"[A-Za-z]", l)]
    for l in lines:
        m = re.match(r"(?:theme|name|title)\s*:\s*(.+)", l, re.I)
        if m:
            return m.group(1).strip()
    if not loose:
        return None
    for l in lines:
        if "#appTheme" in l or re.match(r"(?:\d+\.|install|setup|usage|category)", l, re.I):
            continue
        return re.split(r"\s+(?:—|-)\s+|\s+for Trilium", l)[0].strip() or None
    return None


def read_theme(path, default_base=None):
    """Work out a theme's name, base and title.

    Uses the #appTheme / #appThemeBase lines in the file's header comment when
    present (as in this repository's themes). Otherwise the name comes from the
    file name and the base from --base, so any theme .css file can be installed.
    """
    try:
        css = path.read_text(encoding="utf-8-sig")
    except (UnicodeDecodeError, OSError) as e:
        print(f"Skipping  {path} (could not read it as text: {e})")
        return None
    header = css.split("*/", 1)[0] if css.lstrip().startswith("/*") else ""
    name = re.search(r"#appTheme=([^\s*]+)", header)
    base = re.search(r"#appThemeBase=([^\s*]+)", header)
    from_header = bool(name)

    title = header_title(header, loose=from_header) or re.sub(r"^\d+[-_ ]+", "", path.stem).replace("-", " ").replace("_", " ").title()

    theme_name = name.group(1) if name else slugify(path.stem)
    # Note title = readable name + the theme name Trilium uses (#appTheme), e.g.
    # "Cupertino Sandstone (cupertino-sandstone)". Trilium shows this title in
    # Options -> Appearance -> Theme.
    return {"file": str(path), "name": theme_name,
            "base": base.group(1) if base else default_base,
            "title": f"{title} · {theme_name}" if title.endswith(")") else f"{title} ({theme_name})",
            "css": css, "from_header": from_header}


def collect_files(sources, recursive):
    """Turn the folders and files given on the command line into a list of .css files."""
    files, seen = [], set()
    for src in sources:
        path = Path(src).expanduser()
        if path.is_dir():
            found = sorted(path.rglob("*.css") if recursive else path.glob("*.css"))
            if not found:
                print(f"Note: no .css files in {path}" + ("" if recursive else " (use --recursive for subfolders)"))
        elif path.is_file():
            found = [path]
        else:
            sys.exit(f"Not found: {path}")
        for f in found:
            key = f.resolve()
            if key not in seen:
                seen.add(key)
                files.append(f)
    return files


def labels_of(note, name):
    return [a for a in note.get("attributes", []) if a["type"] == "label" and a["name"] == name]


def find_or_create_folder(api, dry_run):
    found = api.search(f"#{FOLDER_LABEL}")
    if found:
        return found[0]["noteId"]
    print(f"Creating folder note '{FOLDER_TITLE}' under root")
    if dry_run:
        return "<new-folder>"
    note = api.create_note("root", FOLDER_TITLE, "text",
                           "<p>Custom themes installed by install_themes.py. "
                           "Choose one under Options → Appearance → Theme.</p>")
    api.add_label(note["noteId"], FOLDER_LABEL, "")
    api.add_label(note["noteId"], "iconClass", "bx bx-palette")
    return note["noteId"]


def sync_label(api, note, name, value, dry_run):
    existing = labels_of(note, name)
    if value is None:
        for a in existing:
            print(f"    remove #{name}")
            if not dry_run:
                api.delete_attribute(a["attributeId"])
        return
    if not existing:
        print(f"    add #{name}={value}")
        if not dry_run:
            api.add_label(note["noteId"], name, value)
    elif existing[0].get("value") != value:
        print(f"    set #{name}={value}")
        if not dry_run:
            api.set_label_value(existing[0]["attributeId"], value)


def install(api, theme, folder_id, dry_run):
    matches = api.search(f'#appTheme="{theme["name"]}"')
    matches = [n for n in matches if any(a.get("value") == theme["name"] for a in labels_of(n, "appTheme"))]
    if matches:
        note = matches[0]
        print(f"Updating  {theme['name']:<22} ({Path(theme['file']).name}) note {note['noteId']}")
        if len(matches) > 1:
            print(f"    note: {len(matches)} notes have #appTheme={theme['name']}; only the first is updated")
        if not dry_run:
            api.put_content(note["noteId"], theme["css"])
            if note.get("title") != theme["title"]:
                print(f"    title: {note.get('title')!r} -> {theme['title']!r}")
                api.patch_note(note["noteId"], {"title": theme["title"]})
    else:
        print(f"Creating  {theme['name']:<22} ({Path(theme['file']).name})  title: {theme['title']!r}")
        if dry_run:
            note = {"noteId": "<new>", "attributes": []}
        else:
            note = api.create_note(folder_id, theme["title"], "code", theme["css"], CSS_MIME)
            note = api.get_note(note["noteId"])
    sync_label(api, note, "appTheme", theme["name"], dry_run)
    if theme["base"] is not KEEP:
        sync_label(api, note, "appThemeBase", theme["base"], dry_run)
    else:
        # Trilium ignores any #appThemeBase other than next / next-light / next-dark,
        # so tidy away invalid ones (e.g. "light" or "dark") left by earlier installs.
        for a in labels_of(note, "appThemeBase"):
            if a.get("value") not in VALID_BASES:
                print(f"    remove #appThemeBase={a.get('value')} (Trilium doesn't recognise it)")
                if not dry_run:
                    api.delete_attribute(a["attributeId"])


def main():
    here = Path(__file__).resolve().parent
    p = argparse.ArgumentParser(
        description="Install Trilium themes (.css files) on a Trilium server.",
        epilog="Examples:\n"
               "  install_themes.py --server URL --token T                 # every theme in this repository\n"
               "  install_themes.py ~/my-themes --server URL --token T     # every .css in a folder\n"
               "  install_themes.py ~/a ~/b/x.css --server URL --token T   # several folders and files\n"
               "  install_themes.py ~/themes -r --base next --server URL --token T",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("paths", nargs="*", metavar="FOLDER_OR_FILE",
                   help="folders of themes and/or individual .css files (default: every theme in this repository)")
    p.add_argument("--server", required=True, help="Trilium server URL, e.g. https://trilium.example.com")
    p.add_argument("--token", default=os.environ.get("TRILIUM_ETAPI_TOKEN"),
                   help="ETAPI token (or set TRILIUM_ETAPI_TOKEN)")
    p.add_argument("-r", "--recursive", action="store_true", help="also look in subfolders")
    p.add_argument("--base", choices=["next", "next-light", "next-dark", "none"],
                   help="#appThemeBase for themes whose file doesn't say; 'none' means Trilium's legacy base "
                        "(default: legacy for new themes, unchanged for themes already installed)")
    p.add_argument("--themes-dir", help=argparse.SUPPRESS)  # kept so older commands still work
    p.add_argument("--only", nargs="+", metavar="THEME", help="install just these themes, e.g. cupertino-dark")
    p.add_argument("--dry-run", action="store_true", help="show what would change without changing anything")
    args = p.parse_args()

    if not args.token:
        p.error("an ETAPI token is required: pass --token or set TRILIUM_ETAPI_TOKEN")

    if args.paths:
        sources = args.paths
    elif args.themes_dir:
        sources = [args.themes_dir]
    else:
        # No folder given: install everything in this repository, subfolders included
        sources, args.recursive = [str(here)], True
    default_base = KEEP if args.base is None else (None if args.base == "none" else args.base)
    themes = [t for t in (read_theme(f, default_base) for f in collect_files(sources, args.recursive)) if t]

    by_name = {}
    for t in themes:
        if t["name"] in by_name:
            sys.exit(f"Two files would both install as theme '{t['name']}':\n"
                     f"  {by_name[t['name']]['file']}\n  {t['file']}\nRename one of them and run again.")
        by_name[t["name"]] = t

    if args.only:
        wanted = set(args.only)
        missing = wanted - set(by_name)
        if missing:
            p.error("unknown theme(s): " + ", ".join(sorted(missing)) +
                    ". Found: " + ", ".join(sorted(by_name)))
        themes = [t for t in themes if t["name"] in wanted]
    if not themes:
        sys.exit("No .css theme files found in: " + ", ".join(sources))

    for t in themes:
        if t["base"] not in (None, KEEP) and t["base"] not in VALID_BASES:
            print(f"Warning: {Path(t['file']).name} asks for #appThemeBase={t['base']}, which Trilium ignores "
                  "(it only knows next, next-light and next-dark); installing it on the classic base without that label")
            t["base"] = None
        if not t["from_header"]:
            base_note = {KEEP: " (base unchanged if already installed, otherwise legacy)",
                         None: " (legacy base)"}.get(t["base"], f" with #appThemeBase={t['base']}")
            print(f"Note: {Path(t['file']).name} has no #appTheme header; installing it as '{t['name']}'" + base_note)

    api = Etapi(args.server, args.token)
    info = api.request("GET", "/app-info")
    print(f"Connected to Trilium {info.get('appVersion', '?')} at {args.server}"
          + ("  [dry run]" if args.dry_run else ""))

    folder_id = find_or_create_folder(api, args.dry_run)
    for theme in themes:
        install(api, theme, folder_id, args.dry_run)

    print(f"\nDone: {len(themes)} theme(s). In each client, open Options -> Appearance -> Theme, "
          "pick a theme and reload (Ctrl+R).")


if __name__ == "__main__":
    main()
