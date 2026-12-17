"""Starter template for Customer Lead Management Services (Live-Coding Segment 2)."""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path
from typing import Any

from config import settings
from config.settings import CLOSED_LEAD_STATUSES, LEAD_STATUSES, format_inr
from services.storage import read_json_list, write_json_list


def _generate_next_lead_id(existing_leads: list[dict[str, Any]]) -> str:
    """Generate the next sequential lead ID such as L005."""
    max_num = 0
    for lead in existing_leads:
        lead_id = str(lead.get("lead_id", "")).strip()
        match = re.fullmatch(r"L(\d+)", lead_id, re.IGNORECASE)
        if match:
            max_num = max(max_num, int(match.group(1)))
    return f"L{max_num + 1:03d}"


def _format_budget_display(min_budget: int | float | None, max_budget: int | float | None) -> str:
    """Build a human-friendly budget summary string in INR."""
    if min_budget is not None and max_budget is not None:
        return f"{format_inr(min_budget)} - {format_inr(max_budget)}"
    if max_budget is not None:
        return f"Up to {format_inr(max_budget)}"
    if min_budget is not None:
        return f"From {format_inr(min_budget)}"
    return "Not specified"


def load_leads(file_path: Path | None = None) -> list[dict[str, Any]]:
    """Load all customer leads from the JSON data file."""
    return read_json_list(file_path or settings.LEADS_FILE)


def get_lead_by_id(
    lead_id: str,
    file_path: Path | None = None,
) -> dict[str, Any] | None:
    """Return a single lead dictionary matching the given ID, or None if not found."""
    if not lead_id or not isinstance(lead_id, str):
        return None
    target_id = lead_id.strip().upper()
    for lead in load_leads(file_path=file_path):
        if str(lead.get("lead_id", "")).strip().upper() == target_id:
            return lead
    return None


def save_lead(
    lead_data: dict[str, Any],
    file_path: Path | None = None,
) -> dict[str, Any]:
    """Validate and persist a new customer enquiry as a lead in leads.json.

    TODO (Segment 2):
    1. Load existing leads safely.
    2. Check submission_id to avoid saving duplicate leads.
    3. Generate next lead_id (e.g., L005) and timestamp.
    4. Write updated leads list to leads.json using write_json_list().
    """
    _ = (datetime, CLOSED_LEAD_STATUSES, _format_budget_display, _generate_next_lead_id, write_json_list)
    raise NotImplementedError("Complete Segment 2: implement save_lead() in services/lead_service.py")


def update_lead_status(
    lead_id: str,
    status: str,
    follow_up_required: bool | None = None,
    file_path: Path | None = None,
) -> dict[str, Any]:
    """Update a lead's status (and follow-up flag) and persist to leads.json."""
    if not lead_id or not isinstance(lead_id, str):
        raise ValueError("Lead ID is required.")

    raw_status = str(status or "").strip()
    status_lookup = {s.lower(): s for s in LEAD_STATUSES}
    if raw_status.lower() not in status_lookup:
        raise ValueError(
            f"Invalid lead status '{raw_status}'. Must be one of: {', '.join(LEAD_STATUSES)}."
        )
    canonical_status = status_lookup[raw_status.lower()]

    target_file = file_path or settings.LEADS_FILE
    leads = load_leads(file_path=target_file)
    target_id = lead_id.strip().upper()

    for lead in leads:
        if str(lead.get("lead_id", "")).strip().upper() == target_id:
            lead["status"] = canonical_status
            if follow_up_required is not None:
                lead["follow_up_required"] = bool(follow_up_required)
            else:
                lead["follow_up_required"] = canonical_status not in CLOSED_LEAD_STATUSES
            write_json_list(target_file, leads)
            return lead

    raise ValueError(f"Lead '{lead_id}' not found.")
