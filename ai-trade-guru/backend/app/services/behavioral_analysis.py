"""
Behavioral analysis using Gemini + Claude APIs.

Takes a trader's trade history + archetype classification and generates
natural-language behavioral insights / nudges for the user.
"""

import anthropic
from app.core.config import settings

client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)


def generate_behavioral_insight(archetype: str, trade_summary: dict) -> str:
    prompt = f"""You are a trading psychology coach. A trader has been classified as
archetype: {archetype}. Their recent trade summary: {trade_summary}.

Give a concise, actionable behavioral insight (2-3 sentences) they can use to
improve their trading discipline. Be direct, not generic."""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text
