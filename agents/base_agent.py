"""
==========================================================
AgroCrab Base Agent

Base class for every AgroCrab AI specialist.

Responsibilities
----------------
✓ Initialize Gemini client
✓ Send prompts
✓ Retry transient failures
✓ Measure latency
✓ Log activity
✓ Validate responses
✓ Return raw model output

All specialist agents only implement:

- system_prompt
- run()

==========================================================
"""

from __future__ import annotations

import time
from abc import ABC, abstractmethod
from typing import Optional, Type

from google import genai
from google.genai.errors import (
    APIError,
    ClientError,
    ServerError,
)
from google.genai.types import (
    GenerateContentConfig,
    HttpOptions,
)

from pydantic import BaseModel

from config import settings
from shared.logger import logger


class BaseAgent(ABC):
    """
    Parent class for every AgroCrab AI agent.
    """

    # Production defaults
    MAX_RETRIES = 3
    RETRY_DELAY = 2  # seconds

    def __init__(self):

        self.client = genai.Client(
            api_key=settings.gemini_api_key
        )

        self.model = settings.model_name

        logger.info(
            "%s initialized.",
            self.__class__.__name__,
        )

    # --------------------------------------------------
    # Required Properties
    # --------------------------------------------------

    @property
    @abstractmethod
    def system_prompt(self) -> str:
        """
        Every specialist agent must provide
        its own system prompt.
        """
        ...

    # --------------------------------------------------
    # Internal Gemini Call
    # --------------------------------------------------

    def _call_gemini(
        self,
        user_message: str,
        response_model: Optional[Type[BaseModel]] = None,
    ):
        """
        Internal Gemini API call.

        If response_model is provided, Gemini will
        return structured JSON matching the schema.
        """

        config = GenerateContentConfig(
            system_instruction=self.system_prompt,
            temperature=settings.temperature,
            top_p=settings.top_p,
            max_output_tokens=settings.max_output_tokens,
        )

        if response_model is not None:
            config.response_mime_type = "application/json"
            config.response_schema = response_model

        return self.client.models.generate_content(
            model=self.model,
            contents=user_message,
            config=config,
        )


    # --------------------------------------------------
    # Public Generation (Text)
    # --------------------------------------------------

    def generate(
        self,
        user_message: str,
    ) -> str:
        """
        Send a prompt to Gemini.

        Returns raw text.

        Automatically retries transient failures.
        """

        logger.info(
            "%s processing request...",
            self.__class__.__name__,
        )

        start = time.perf_counter()

        last_error = None

        for attempt in range(1, self.MAX_RETRIES + 1):
            try:
                response = self._call_gemini(user_message=user_message)

                elapsed = round(time.perf_counter() - start, 2)

                logger.info(
                    "%s completed in %.2fs",
                    self.__class__.__name__,
                    elapsed,
                )

                if not hasattr(response, "text"):
                    raise RuntimeError("Gemini response has no 'text' attribute.")

                if response.text is None:
                    raise RuntimeError("Gemini returned an empty response.")

                if not response.text.strip():
                    raise RuntimeError("Gemini returned blank text.")

                return response.text

            except ServerError as e:
                last_error = e
                logger.warning(
                    "[Attempt %d/%d] Gemini server unavailable: %s",
                    attempt,
                    self.MAX_RETRIES,
                    e,
                )
            except ClientError:
                raise
            except APIError as e:
                last_error = e
                logger.warning(
                    "[Attempt %d/%d] API error: %s",
                    attempt,
                    self.MAX_RETRIES,
                    e,
                )
            except Exception as e:
                last_error = e
                logger.exception("Unexpected error while calling Gemini.")

            if attempt < self.MAX_RETRIES:
                delay = self.RETRY_DELAY * attempt
                logger.info("Retrying in %d second(s)...", delay)
                time.sleep(delay)

        raise RuntimeError(
            f"{self.__class__.__name__} failed after {self.MAX_RETRIES} attempts."
        ) from last_error


    # --------------------------------------------------
    # Public Generation (Structured)
    # --------------------------------------------------

    def generate_structured(
        self,
        user_message: str,
        response_model: Type[BaseModel],
    ):
        """
        Generate structured JSON directly from Gemini.

        Returns a validated Pydantic model.
        """

        logger.info(
            "%s processing structured request...",
            self.__class__.__name__,
        )

        start = time.perf_counter()

        last_error = None

        for attempt in range(1, self.MAX_RETRIES + 1):
            try:
                response = self._call_gemini(
                    user_message=user_message,
                    response_model=response_model,
                )

                elapsed = round(time.perf_counter() - start, 2)

                logger.info(
                    "%s completed in %.2fs",
                    self.__class__.__name__,
                    elapsed,
                )

                if getattr(response, "parsed", None) is None:
                    raise RuntimeError("Gemini returned no structured response.")

                return response.parsed

            except ServerError as e:
                last_error = e
                logger.warning(
                    "[Attempt %d/%d] Gemini server unavailable: %s",
                    attempt,
                    self.MAX_RETRIES,
                    e,
                )
            except ClientError:
                raise
            except APIError as e:
                last_error = e
                logger.warning(
                    "[Attempt %d/%d] API error: %s",
                    attempt,
                    self.MAX_RETRIES,
                    e,
                )
            except Exception as e:
                last_error = e
                logger.exception("Unexpected structured generation error.")

            if attempt < self.MAX_RETRIES:
                delay = self.RETRY_DELAY * attempt
                logger.info("Retrying in %d second(s)...", delay)
                time.sleep(delay)

        raise RuntimeError(
            f"{self.__class__.__name__} failed after {self.MAX_RETRIES} attempts."
        ) from last_error


    # --------------------------------------------------
    # Required Interface
    # --------------------------------------------------

    @abstractmethod
    def run(
        self,
        user_message: str,
    ):
        """
        Execute the specialist agent.
        """
        ...