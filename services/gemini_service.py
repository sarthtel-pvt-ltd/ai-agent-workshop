"""Starter template for Google Gemini Integration (Live-Coding Segment 3)."""

from __future__ import annotations

import logging
from typing import Any, Literal, Optional

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

from config.settings import (
    format_inr,
    get_gemini_model,
    get_gemini_temperature,
    get_google_api_key,
)

logger = logging.getLogger(__name__)


class GeminiServiceError(RuntimeError):
    """Base exception for Gemini service failures."""


class GeminiConfigurationError(GeminiServiceError):
    """Raised when the Gemini API key is missing or not configured."""


class GeminiAPIError(GeminiServiceError):
    """Raised when a Gemini API call fails due to network, auth, or quota issues."""


# TODO (Segment 3A): Define ExtractedRequirements(BaseModel) with Pydantic fields:
# location, property_type, bedrooms, min_budget, max_budget,
# other_preferences, customer_name, contact_number, site_visit_requested, intent
class ExtractedRequirements(BaseModel):
    """Structured customer real estate requirements extracted by Gemini."""

    location: Optional[str] = Field(default=None)
    property_type: Optional[str] = Field(default=None)
    bedrooms: Optional[int] = Field(default=None)
    min_budget: Optional[int] = Field(default=None)
    max_budget: Optional[int] = Field(default=None)
    other_preferences: Optional[str] = Field(default=None)
    site_visit_requested: bool = Field(default=False)
    intent: Literal["property_search", "site_visit_request", "general_question", "clarification_reply"] = "property_search"


def is_gemini_configured() -> bool:
    """Return True if a non-placeholder GOOGLE_API_KEY is configured."""
    return bool(get_google_api_key())


def get_gemini_status() -> dict[str, Any]:
    """Return safe configuration metadata for display in the dashboard."""
    configured = is_gemini_configured()
    model = get_gemini_model()
    if configured:
        message = f"Gemini API key detected (Model: {model})."
    else:
        message = (
            "GOOGLE_API_KEY is not configured. Copy .env.example to .env and add your "
            "Google Gemini API key to enable AI responses."
        )
    return {
        "configured": configured,
        "model": model,
        "temperature": get_gemini_temperature(),
        "message": message,
    }


def merge_requirements(
    existing: dict[str, Any] | None,
    newly_extracted: dict[str, Any],
) -> dict[str, Any]:
    """Merge newly extracted fields onto prior session requirements without losing context."""
    merged = dict(existing or {})
    for key, value in newly_extracted.items():
        if key == "site_visit_requested":
            merged[key] = bool(merged.get(key, False) or value)
        elif value is not None and value != "":
            merged[key] = value
        elif key not in merged:
            merged[key] = None
    return merged


def _create_llm(temperature: float | None = None) -> ChatGoogleGenerativeAI:
    """Create a configured ChatGoogleGenerativeAI instance.

    TODO (Segment 3A): Validate get_google_api_key() and return ChatGoogleGenerativeAI.
    """
    _ = (temperature, get_gemini_model, get_google_api_key)
    raise GeminiConfigurationError("Complete Segment 3 in services/gemini_service.py first.")


def extract_requirements(
    customer_message: str,
    existing_requirements: dict[str, Any] | None = None,
    conversation_history: list[dict[str, str]] | None = None,
) -> dict[str, Any]:
    """Use Gemini structured output to extract real estate requirements.

    TODO (Segment 3B): Call _create_llm().with_structured_output(ExtractedRequirements).
    """
    _ = (customer_message, existing_requirements, conversation_history, HumanMessage, SystemMessage)
    raise GeminiConfigurationError("Complete Segment 3: implement extract_requirements().")


def generate_customer_response(
    customer_message: str,
    requirements: dict[str, Any],
    matched_properties: list[dict[str, Any]],
    lead_record: dict[str, Any] | None = None,
) -> str:
    """Use Gemini to write a grounded response strictly from matched JSON properties.

    TODO (Segment 3B): Format matched properties using format_inr() and invoke Gemini.
    """
    _ = (customer_message, requirements, matched_properties, lead_record, format_inr)
    raise GeminiConfigurationError("Complete Segment 3: implement generate_customer_response().")
