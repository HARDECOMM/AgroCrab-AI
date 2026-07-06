"""
==========================================================
AgroCrab Configuration

Loads, validates and exposes application settings.

Every module should import:

    from config import settings

Never access os.getenv() anywhere else.
==========================================================
"""

from __future__ import annotations

import os

from dotenv import load_dotenv
from pydantic import BaseModel, Field, ValidationError

# ---------------------------------------------------------
# Load environment variables from .env
# ---------------------------------------------------------

load_dotenv()


class Settings(BaseModel):
    """
    Global application settings.

    Values are loaded from the .env file.
    """

    # -----------------------------------------------------
    # Gemini
    # -----------------------------------------------------

    gemini_api_key: str = Field(
        default=""
    )

    model_name: str = Field(
        default="gemini-2.5-flash"
    )

    temperature: float = Field(
        default=0.2,
        ge=0.0,
        le=2.0
    )

    max_output_tokens: int = Field(
        default=2048,
        gt=0
    )

    top_p: float = Field(
        default=0.95
    )

    top_k: int = Field(
        default=40
    )

    # -----------------------------------------------------
    # Logging
    # -----------------------------------------------------

    log_level: str = Field(
        default="INFO"
    )

    # -----------------------------------------------------
    # App
    # -----------------------------------------------------

    app_name: str = Field(
        default="AgroCrab"
    )

    app_version: str = Field(
        default="0.1.0"
    )

    environment: str = Field(
        default="development"
    )


def load_settings() -> Settings:
    """
    Create the Settings object from environment variables.
    """

    try:

        settings = Settings(

            gemini_api_key=os.getenv(
                "GEMINI_API_KEY",
                ""
            ),

            model_name=os.getenv(
                "MODEL_NAME",
                "gemini-2.5-flash"
            ),

            temperature=float(
                os.getenv(
                    "TEMPERATURE",
                    "0.2"
                )
            ),

            max_output_tokens=int(
                os.getenv(
                    "MAX_OUTPUT_TOKENS",
                    "2048"
                )
            ),

            top_p=float(
                os.getenv(
                    "TOP_P",
                    "0.95"
                )
            ),

            top_k=int(
                os.getenv(
                    "TOP_K",
                    "40"
                )
            ),

            log_level=os.getenv(
                "LOG_LEVEL",
                "INFO"
            ),

            app_name=os.getenv(
                "APP_NAME",
                "AgroCrab"
            ),

            app_version=os.getenv(
                "APP_VERSION",
                "0.1.0"
            ),

            environment=os.getenv(
                "ENVIRONMENT",
                "development"
            )

        )

        if not settings.gemini_api_key:
            raise ValueError(
                "GEMINI_API_KEY is missing.\n"
                "Please add it to your .env file."
            )

        return settings

    except ValidationError as exc:
        raise RuntimeError(
            f"Invalid configuration:\n{exc}"
        ) from exc


# ---------------------------------------------------------
# Singleton
# ---------------------------------------------------------

settings = load_settings()