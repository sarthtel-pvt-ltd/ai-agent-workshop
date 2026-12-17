"""Starter template for Property Management Services (Live-Coding Segment 1)."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from config import settings
from config.settings import AVAILABILITY_STATUSES, PROPERTY_TYPES
from services.storage import read_json_list, write_json_list

# TODO (Segment 1): Add _PROPERTY_TYPE_SYNONYMS mapping (e.g., "apartment" -> "flat")


def _normalize_property_type(value: str | None) -> str:
    """Normalize property type wording such as 'apartment' -> 'flat'."""
    # TODO (Segment 1): Implement synonym normalization here
    if not value:
        return ""
    return value.strip().lower()


def _generate_next_property_id(existing_properties: list[dict[str, Any]]) -> str:
    """Generate the next sequential property ID such as P013."""
    max_num = 0
    for prop in existing_properties:
        prop_id = str(prop.get("property_id", "")).strip()
        match = re.fullmatch(r"P(\d+)", prop_id, re.IGNORECASE)
        if match:
            max_num = max(max_num, int(match.group(1)))
    return f"P{max_num + 1:03d}"


def load_properties(file_path: Path | None = None) -> list[dict[str, Any]]:
    """Load all properties from the JSON data file."""
    return read_json_list(file_path or settings.PROPERTIES_FILE)


def get_property_by_id(
    property_id: str,
    file_path: Path | None = None,
) -> dict[str, Any] | None:
    """Return a single property dictionary matching the given ID, or None if not found."""
    if not property_id or not isinstance(property_id, str):
        return None
    target_id = property_id.strip().upper()
    for prop in load_properties(file_path=file_path):
        if str(prop.get("property_id", "")).strip().upper() == target_id:
            return prop
    return None


def search_properties(
    requirements: dict[str, Any] | Any,
    file_path: Path | None = None,
    only_available: bool = True,
) -> list[dict[str, Any]]:
    """Search properties matching extracted customer requirements.

    TODO (Segment 1): Implement filtering by availability, location, property_type,
    bedrooms, min_budget, and max_budget, then sort matches by price ascending.
    """
    _ = (requirements, file_path, only_available)
    return []


def add_property(
    property_data: dict[str, Any],
    file_path: Path | None = None,
) -> dict[str, Any]:
    """Validate and append a new property record to the properties JSON file."""
    if not isinstance(property_data, dict):
        raise ValueError("Property data must be a dictionary.")

    name = str(property_data.get("name", "")).strip()
    location = str(property_data.get("location", "")).strip()
    raw_type = str(property_data.get("property_type", "")).strip()
    availability_raw = str(property_data.get("availability", "Available")).strip() or "Available"
    description = str(property_data.get("description", "")).strip()

    if not name:
        raise ValueError("Property name is required.")
    if not location:
        raise ValueError("Location is required.")
    if not raw_type:
        raise ValueError("Property type is required.")

    type_lookup = {pt.lower(): pt for pt in PROPERTY_TYPES}
    property_type = type_lookup.get(raw_type.lower(), raw_type.title())

    avail_lookup = {st.lower(): st for st in AVAILABILITY_STATUSES}
    if availability_raw.lower() not in avail_lookup:
        raise ValueError(
            f"Invalid availability '{availability_raw}'. Must be one of: {', '.join(AVAILABILITY_STATUSES)}."
        )
    availability = avail_lookup[availability_raw.lower()]

    try:
        bedrooms = int(property_data.get("bedrooms", 0))
        bathrooms = int(property_data.get("bathrooms", 0))
    except (TypeError, ValueError) as exc:
        raise ValueError("Bedrooms and bathrooms must be whole numbers.") from exc

    if bedrooms < 0 or bathrooms < 0:
        raise ValueError("Bedrooms and bathrooms cannot be negative.")

    try:
        area_sqft = int(float(property_data.get("area_sqft", 0)))
        price = int(float(property_data.get("price", 0)))
    except (TypeError, ValueError) as exc:
        raise ValueError("Area and price must be valid numbers.") from exc

    if area_sqft <= 0:
        raise ValueError("Area (sq. ft.) must be greater than zero.")
    if price <= 0:
        raise ValueError("Price must be greater than zero.")

    target_file = file_path or settings.PROPERTIES_FILE
    properties = load_properties(file_path=target_file)
    prop_id = str(property_data.get("property_id", "")).strip().upper()
    if not prop_id:
        prop_id = _generate_next_property_id(properties)
    elif any(str(p.get("property_id", "")).strip().upper() == prop_id for p in properties):
        raise ValueError(f"Property ID '{prop_id}' already exists.")

    new_property: dict[str, Any] = {
        "property_id": prop_id,
        "name": name,
        "location": location,
        "property_type": property_type,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "area_sqft": area_sqft,
        "price": price,
        "availability": availability,
        "description": description or f"{bedrooms} BHK {property_type} located in {location}.",
    }

    properties.append(new_property)
    write_json_list(target_file, properties)
    return new_property
