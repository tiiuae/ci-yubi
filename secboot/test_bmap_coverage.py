#!/usr/bin/env python3
"""Check that the signed bmap retains original blocks and covers the ESP."""

import sys
import xml.etree.ElementTree as ET


def mapped_blocks(path):
    root = ET.parse(path).getroot()
    blocks = set()
    for element in root.iter():
        if element.tag.rsplit("}", 1)[-1] != "Range":
            continue
        endpoints = element.text.strip().split("-")
        first, last = int(endpoints[0]), int(endpoints[-1])
        blocks.update(range(first, last + 1))
    return blocks


original, signed, esp_first, esp_last = sys.argv[1:]
required = mapped_blocks(original) | set(range(int(esp_first), int(esp_last) + 1))
missing = required - mapped_blocks(signed)
if missing:
    sys.exit(f"Signed bmap omits {len(missing)} required blocks: {sorted(missing)[:16]}")
