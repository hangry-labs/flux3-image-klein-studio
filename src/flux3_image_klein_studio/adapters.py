"""Legacy adapter names and prompt normalization for stored recipes."""

from typing import Literal

Adapter = Literal["pixel-art", "koni-anime", "nasa-concept"]
EditAdapter = Literal["outpaint", "zoom"]
AnyAdapter = Adapter | EditAdapter
EDIT_PROMPTS = {
    "outpaint": "Fill the green spaces according to the image",
    "zoom": "Zoom into the red highlighted area",
}


def edit_details(description, adapter):
    fixed = EDIT_PROMPTS[adapter]
    description = description.strip()
    if description.startswith(fixed):
        return description[len(fixed) :].lstrip(". \t\r\n")
    return description
