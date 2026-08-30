"""Configuration. One switch decides local vs AWS.

Set MODEL_PROVIDER=anthropic while the AWS account is still verifying.
Flip it to bedrock later and nothing else in the codebase changes.
"""

from __future__ import annotations

import os

MODEL_PROVIDER = os.environ.get("MODEL_PROVIDER", "stub")
# stub | ollama | litellm | anthropic | bedrock
# --- anthropic (local dev) ---
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
ANTHROPIC_MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-5")

# --- bedrock (later) ---
AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")
BEDROCK_MODEL_ID = os.environ.get("BEDROCK_MODEL_ID", "")

# --- storage ---
DB_PATH = os.environ.get("DB_PATH", "beforehand.db")

# --- cli ---
DEFAULT_OWNER = os.environ.get("DEFAULT_OWNER", "")

# --- notification ---
NOTIFIER = os.environ.get("NOTIFIER", "console")

# How far ahead the sweep looks.
SWEEP_HORIZON_DAYS = int(os.environ.get("SWEEP_HORIZON_DAYS", "14"))


def build_model(purpose: str = "extract"):
    """Return a Strands model object for the configured provider.

    purpose is 'extract' (quality matters) or 'judge' (cheap and short).
    Right now both use the same model; split them once cost matters.
    """
    if MODEL_PROVIDER == "bedrock":
        from strands.models import BedrockModel

        if not BEDROCK_MODEL_ID:
            raise RuntimeError("BEDROCK_MODEL_ID is not set.")
        return BedrockModel(model_id=BEDROCK_MODEL_ID, region_name=AWS_REGION)
    
    if MODEL_PROVIDER == "litellm":
        from strands.models.litellm import LiteLLMModel

        model_id = os.environ.get("LITELLM_MODEL", "gemini/gemini-3.6-flash")
        return LiteLLMModel(model_id=model_id)

    from strands.models.anthropic import AnthropicModel

    if not ANTHROPIC_API_KEY:
        raise RuntimeError("ANTHROPIC_API_KEY is not set.")
    return AnthropicModel(
        client_args={"api_key": ANTHROPIC_API_KEY},
        model_id=ANTHROPIC_MODEL,
        max_tokens=4096,
    )