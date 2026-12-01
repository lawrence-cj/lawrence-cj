#!/usr/bin/env python3
"""Publish valid optional renders, retaining committed cards when rendering fails."""

import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


def promote(source: Path, destination: Path) -> bool:
    try:
        content = source.read_text(encoding="utf-8")
        root = ET.fromstring(content)
        if root.tag != "{http://www.w3.org/2000/svg}svg":
            raise ValueError("Not an SVG document")
        if any(message in content.lower() for message in (
            "something went wrong", "resource not accessible", "user not found",
            "max_retry", "rate limit", "bad credentials",
        )):
            raise ValueError("Renderer returned an error card")
    except (OSError, ValueError, ET.ParseError) as error:
        print(f"::warning::Keeping {destination}: {error}")
        return False
    shutil.copyfile(source, destination)
    print(f"Updated {destination}")
    return True


if __name__ == "__main__":
    for name in (
        "stats-light.svg", "stats-dark.svg",
        "languages-light.svg", "languages-dark.svg",
    ):
        promote(Path(".generated") / name, Path("profile") / name)
