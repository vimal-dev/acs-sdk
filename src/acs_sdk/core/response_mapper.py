# core/response_mapper.py
import logging
from abc import ABC, abstractmethod
from typing import Dict, Optional


class ResponseMapper(ABC):
    """Abstract interface for parsing API responses."""

    @abstractmethod
    def extract(self, response: Dict, envelope: str) -> Dict:
        """Extract the inner response data from the API envelope.

        Args:
            response: The raw API response dict.
            envelope: The key to extract (e.g., 'listasyncjobsresponse').

        Returns:
            The extracted response data dict.
        """
        pass


class DefaultResponseMapper(ResponseMapper):
    """Default implementation of ResponseMapper."""

    def __init__(self, logger: Optional[logging.Logger] = None):
        self.logger = logger or logging.getLogger("cloudstack")

    def extract(self, response: Dict, envelope: str) -> Dict:
        if not isinstance(response, dict):
            self.logger.warning(
                "Unexpected response type for envelope '%s': %s",
                envelope,
                type(response).__name__,
            )
            return {}
        if envelope in response:
            response = response[envelope]
        else:
            self.logger.warning(
                "Response envelope mismatch: expected '%s', available envelopes: %s",
                envelope,
                sorted(response.keys()),
            )
        return response if isinstance(response, dict) else {}
