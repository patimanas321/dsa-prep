"""What:
Limit each client to a configured number of accepted requests in a rolling
time window.

Approach:
Keep accepted timestamps in a deque per client. Expire timestamps at or before
the window cutoff, reject if the remaining queue is full, and otherwise append
the current time and allow the request.
"""

from collections import deque
from threading import Lock
from time import monotonic, sleep


class SlidingWindowRateLimiter:
    """Limit each client within the active interval (now - window, now]."""

    def __init__(
        self,
        max_requests: int,
        window_seconds: float,
    ) -> None:
        if max_requests <= 0:
            raise ValueError("max_requests must be positive")
        if window_seconds <= 0:
            raise ValueError("window_seconds must be positive")

        self._max_requests = max_requests
        self._window_seconds = window_seconds
        self._request_times: dict[str, deque[float]] = {}
        self._lock = Lock()

    def _get_or_set_client_queue(self, client_id: str) -> deque[float]:
        if client_id not in self._request_times:
            self._request_times[client_id] = deque()

        return self._request_times[client_id]

    def allow_request(self, client_id: str) -> bool:
        with self._lock:
            now = monotonic()

            request_times = self._get_or_set_client_queue(client_id)
            cutoff = now - self._window_seconds

            # Remove accepted requests that have left the rolling window.
            while request_times and request_times[0] <= cutoff:
                request_times.popleft()

            if len(request_times) >= self._max_requests:
                return False

            # Only accepted requests are recorded in the window.
            request_times.append(now)
            return True


def main() -> None:
    window_seconds = 1.0
    limiter = SlidingWindowRateLimiter(
        max_requests=2,
        window_seconds=window_seconds,
    )
    started_at = monotonic()
    requests = (
        ("alice", True),
        ("alice", True),
        ("alice", False),
        ("bob", True),
    )
    for client_id, expected in requests:
        result = limiter.allow_request(client_id)
        print(
            f"elapsed={monotonic() - started_at:.2f}s, "
            f"client={client_id!r}: {result} (expected {expected})"
        )

    sleep(window_seconds + 0.1)
    result = limiter.allow_request("alice")
    print(
        f"after waiting {window_seconds + 0.1:.1f}s, "
        f"client='alice': {result} (expected True)"
    )


if __name__ == "__main__":
    main()
