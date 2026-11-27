"""Prevent publishing a partial repository page as an account-wide total."""
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

svg, pages = map(Path, sys.argv[1:])
repos = [repo for page in json.loads(pages.read_text()) for repo in page]
doc = ET.parse(svg)
fields = {" ".join("".join(node.itertext()).split()) for node in doc.findall(".//{http://www.w3.org/1999/xhtml}div[@class='field']")}
for key, label in [("stargazers_count", "Stargazer"), ("forks_count", "Forker")]:
    total = sum(repo[key] for repo in repos)
    expected = f"{total} {label}{'' if total == 1 else 's'}"
    if expected not in fields:
        actual = sorted(field for field in fields if label in field)
        sys.exit(f"Expected {expected} from public repositories, image contains {actual}")
