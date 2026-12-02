import os
from pathlib import Path

from dotenv import load_dotenv
from google.adk.models.lite_llm import LiteLlm


PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

NVIDIA_NIM_API_KEY = os.getenv("NVIDIA_NIM_API_KEY")
if not NVIDIA_NIM_API_KEY or NVIDIA_NIM_API_KEY == "replace_with_your_nvidia_api_key":
    raise RuntimeError(
        "Set NVIDIA_NIM_API_KEY in the project .env file before starting the agent."
    )

NVIDIA_NIM_API_BASE = os.getenv(
    "NVIDIA_NIM_API_BASE", "https://integrate.api.nvidia.com/v1"
)
NVIDIA_NIM_MODEL = os.getenv(
    "NVIDIA_NIM_MODEL", "nvidia_nim/meta/llama-3.1-8b-instruct"
)


def create_nim_model() -> LiteLlm:
    return LiteLlm(
        model=NVIDIA_NIM_MODEL,
        api_key=NVIDIA_NIM_API_KEY,
        api_base=NVIDIA_NIM_API_BASE,
    )
