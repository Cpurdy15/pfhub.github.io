from pathlib import Path
import re

wiki = Path.home() / "pfhub.wiki"
destination = Path(__file__).resolve().parent / "presentations"

workshops = {
    "VII": 7,
    "VIII": 8,
    "IX": 9,
    "X": 10,
    "XI": 11,
    "XIII": 13,
    "XV": 15,
}

for roman, number in workshops.items():
    filename = f"Workshop-{roman}-Presentations.md"
    files = list(wiki.rglob(filename))

    if not files:
        print(f"Workshop {number}: file not found")
        continue

    content = files[0].read_text(encoding="utf-8")

    match = re.search(
        r"^## Presentation Links[ \t]*\n(.*?)(?=^#{1,2} |\Z)",
        content,
        re.MULTILINE | re.DOTALL
    )

    if not match or not match.group(1).strip():
        print(f"Workshop {number}: no presentation section")
        continue

    presentations = match.group(1).strip()
    output = destination / f"ws{number:02d}.md"

    if output.exists():
        print(f"Skipped {output.name}: already exists")
        continue

    output.write_text(
        "## Presentations\n\n" + presentations + "\n",
        encoding="utf-8"
    )

    print(f"Created {output.name}")

for roman, number in {"XVI": 16, "XVII": 17}.items():
    source = wiki / f"Workshop-{roman}-Presentations.md"
    content = source.read_text(encoding="utf-8")

    match = re.search(
        r"^## Agenda[ \t]*\n(.*)",
        content,
        re.MULTILINE | re.DOTALL
    )

    if not match:
        print(f"Workshop {number}: no agenda found")
        continue

    agenda = match.group(1).strip()
    agenda = re.sub(r"^## ", "### ", agenda, flags=re.MULTILINE)

    output = destination / f"ws{number:02d}.md"

    if output.exists():
        print(f"Skipped {output.name}: already exists")
        continue

    output.write_text(
        "## Presentations and Agenda\n\n" + agenda + "\n",
        encoding="utf-8"
    )

    print(f"Created {output.name}")