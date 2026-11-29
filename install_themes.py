#!/usr/bin/env python3
"""
Install (or update) every theme in this repository on a Trilium server.

Each *.css file becomes a CSS code note with its #appTheme and #appThemeBase
labels, stored under a "Trilium Themes" note at the top of the tree. Because the
notes live in the server's database, every client that syncs with or opens that
server can pick the themes in Options -> Appearance -> Theme.

Running it again is safe: themes that already exist (matched by their #appTheme
label) have their CSS and labels updated in place instead of being duplicated.

Uses Trilium's ETAPI. Create a token in Trilium under Options -> ETAPI.

Usage:
    python3 install_themes.py --server https://trilium.example.com --token <ETAPI token>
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


def read_theme(path):
    """Pull the theme name, base and title out of the header comment of a theme file."""
    css = path.read_text(encoding="utf-8")
    header = css.split("*/", 1)[0]
    name = re.search(r"#appTheme=(\S+)", header)
    if not name:
        return None
    base = re.search(r"#appThemeBase=(\S+)", header)
    title = path.stem.replace("-", " ").title()
    lines = [l.strip(" *") for l in header.splitlines() if l.strip(" */")]
    if lines:
        title = re.split(r"\s+(?:—|-)\s+|\s+for Trilium", lines[0])[0].strip() or title
    return {"file": path.name, "name": name.group(1), "base": base.group(1) if base else None,
            "title": title, "css": css}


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
        print(f"Updating  {theme['name']:<22} ({theme['file']}) note {note['noteId']}")
        if len(matches) > 1:
            print(f"    note: {len(matches)} notes have #appTheme={theme['name']}; only the first is updated")
        if not dry_run:
            api.put_content(note["noteId"], theme["css"])
            if note.get("title") != theme["title"]:
                api.patch_note(note["noteId"], {"title": theme["title"]})
    else:
        print(f"Creating  {theme['name']:<22} ({theme['file']})")
        if dry_run:
            note = {"noteId": "<new>", "attributes": []}
        else:
            note = api.create_note(folder_id, theme["title"], "code", theme["css"], CSS_MIME)
            note = api.get_note(note["noteId"])
    sync_label(api, note, "appTheme", theme["name"], dry_run)
    sync_label(api, note, "appThemeBase", theme["base"], dry_run)


def main():
    here = Path(__file__).resolve().parent
    p = argparse.ArgumentParser(description="Install the themes in this repository on a Trilium server.")
    p.add_argument("--server", required=True, help="Trilium server URL, e.g. https://trilium.example.com")
    p.add_argument("--token", default=os.environ.get("TRILIUM_ETAPI_TOKEN"),
                   help="ETAPI token (or set TRILIUM_ETAPI_TOKEN)")
    p.add_argument("--themes-dir", default=str(here), help="folder holding the theme .css files")
    p.add_argument("--only", nargs="+", metavar="THEME", help="install just these themes, e.g. cupertino-dark")
    p.add_argument("--dry-run", action="store_true", help="show what would change without changing anything")
    args = p.parse_args()

    if not args.token:
        p.error("an ETAPI token is required: pass --token or set TRILIUM_ETAPI_TOKEN")

    themes = [t for t in (read_theme(f) for f in sorted(Path(args.themes_dir).glob("*.css"))) if t]
    if args.only:
        wanted = set(args.only)
        missing = wanted - {t["name"] for t in themes}
        if missing:
            p.error("unknown theme(s): " + ", ".join(sorted(missing)))
        themes = [t for t in themes if t["name"] in wanted]
    if not themes:
        sys.exit(f"No theme files with an #appTheme header found in {args.themes_dir}")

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
