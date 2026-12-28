"""Checks that the API still returns what the mobile app relies on."""

import json
from pathlib import Path

from jsonschema import validate

CONTRACT = json.loads((Path(__file__).parent / "mobile_catalog.json").read_text(encoding="utf-8"))


def test_catalog_respects_the_mobile_contract(client):
    validate(instance=client.get("/catalog").json(), schema=CONTRACT)
