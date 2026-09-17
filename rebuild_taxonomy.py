import os
import re
from collections import defaultdict

WIKI_DIR = "."
OUTPUT_FILE = "Home.md"

def parse_metadata(filepath):
    tags = []
    title = None
    in_frontmatter = False
    
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
    except Exception:
        return [], None

    for line in lines:
        stripped = line.strip()
        if stripped == "---":
            in_frontmatter = not in_frontmatter
            continue
            
        if in_frontmatter:
            if stripped.startswith("- "):
                val = stripped.lstrip("- ").strip().strip("'\"").lower()
                if val:
                    tags.append(val)
        elif not title and stripped.startswith("# "):
            title = stripped.lstrip("# ").strip()
            title = re.sub(r"[\[\]|`]", "", title).strip()

    if not title:
        base = os.path.splitext(os.path.basename(filepath))[0]
        title = re.sub(r"[-_]+", " ", base).strip().title()

    return tags, title

files = [
    f for f in os.listdir(WIKI_DIR)
    if f.endswith(".md")
    and not f.startswith(("_", "."))
    and f.lower() not in ["home.md", "readme.md"]
]

tag_map = defaultdict(list)
untagged = []

for filename in sorted(files):
    filepath = os.path.join(WIKI_DIR, filename)
    page_name = os.path.splitext(filename)[0]
    tags, title = parse_metadata(filepath)
    
    if tags:
        for t in set(tags):
            tag_map[t].append((title, page_name))
    else:
        untagged.append((title, page_name))

# Generowanie tabeli statystyk (układ 3-kolumnowy)
sorted_tags = sorted(tag_map.keys())
rows = []
cols = 3

for i in range(0, len(sorted_tags), cols):
    row_chunk = sorted_tags[i:i + cols]
    cells = [f"`{t}` ({len(tag_map[t])})" for t in row_chunk]
    while len(cells) < cols:
        cells.append("")
    rows.append(f"| {' | '.join(cells)} |")

table_md = [
    f"| Kategoria / Tag | Kategoria / Tag | Kategoria / Tag |",
    f"| :--- | :--- | :--- |",
    *rows
]

output = [
    "# 📚 Baza Wiedzy & Kompendium Inżynierskie\n",
    f"Wszystkich notatek: **{len(files)}** | Zdefiniowanych unikalnych tagów: **{len(sorted_tags)}**\n",
    "### 📊 Podsumowanie zasobów\n",
    "\n".join(table_md),
    "\n---\n",
    "### 🏷️ Przegląd notatek według tagów\n"
]

for tag in sorted_tags:
    notes = sorted(tag_map[tag], key=lambda x: x[0].lower())
    output.append(f"<details><summary><b>{tag}</b> ({len(notes)})</summary>\n")
    for title, page_name in notes:
        output.append(f"- [{title}]({page_name})")
    output.append("\n</details>\n")

if untagged:
    untagged.sort(key=lambda x: x[0].lower())
    output.append(f"<details><summary><b>Pliki bez tagów</b> ({len(untagged)})</summary>\n")
    for title, page_name in untagged:
        output.append(f"- [{title}]({page_name})")
    output.append("\n</details>\n")

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write("\n".join(output))

print(f"Wygenerowano {OUTPUT_FILE} z tabelą podsumowującą {len(sorted_tags)} tagów.")
