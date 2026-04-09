"""Per-endpoint circuit breaker to prevent retry storms.

When an endpoint returns N consecutive failures (403, 401, etc.), the circuit
opens and subsequent requests to that endpoint fail immediately without hitting
Instagram, until a cooldown period elapses.
"""

import time
from typing import Dict


class EndpointCircuitBreaker:
    """Tracks consecutive failures per endpoint and trips after a threshold."""

    def __init__(self, failure_threshold: int = 5, cooldown_seconds: float = 300.0):
        self._failure_threshold = failure_threshold
        self._cooldown_seconds = cooldown_seconds
        self._failures: Dict[str, int] = {}
        self._tripped_at: Dict[str, float] = {}

    def endpoint_key(self, path: str, query_id: str = "") -> str:
        """Derive a circuit breaker key from request path and query identifier."""
        if query_id:
            return f"{path}:{query_id}"
        return path

    def check(self, key: str) -> None:
        """Raise if circuit is open for this endpoint.

        :raises ConnectionError: If the endpoint circuit is open.
        """
        if key in self._tripped_at:
            elapsed = time.monotonic() - self._tripped_at[key]
            if elapsed < self._cooldown_seconds:
                raise ConnectionError(
                    f"Circuit breaker open for '{key}': "
                    f"{self._failures.get(key, 0)} consecutive failures. "
                    f"Retry in {self._cooldown_seconds - elapsed:.0f}s."
                )
            # Cooldown elapsed — half-open: allow one attempt
            del self._tripped_at[key]
            self._failures[key] = self._failure_threshold - 1  # one more failure re-trips

    def record_success(self, key: str) -> None:
        """Reset failure count on success."""
        self._failures.pop(key, None)
        self._tripped_at.pop(key, None)

    def record_failure(self, key: str) -> None:
        """Increment failure count; trip circuit if threshold reached."""
        self._failures[key] = self._failures.get(key, 0) + 1
        if self._failures[key] >= self._failure_threshold:
            self._tripped_at[key] = time.monotonic()
