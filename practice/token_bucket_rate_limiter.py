"""What:
Allow short bursts up to a bucket capacity while controlling the sustained
request rate.

Approach:
Start with a full bucket. Before each request, refill tokens according to
elapsed monotonic time, cap the balance at capacity, then allow and consume one
token if available.
"""

from threading import Lock
from time import monotonic, sleep


class TokenBucket:
    def __init__(
        self,
        capacity: int,
        refill_rate_per_second: float,
    ) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        if refill_rate_per_second <= 0:
            raise ValueError("refill rate must be positive")

        now = monotonic()
        self._capacity = capacity
        self._refill_rate_per_second = refill_rate_per_second
        # float because refilling can add partial tokens. For example, at 1 token per second, 0.5 seconds adds 0.5 tokens.
        self._tokens = float(capacity)
        self._last_refill = now
        self._lock = Lock()

    def allow_request(self) -> bool:
        with self._lock:
            now = monotonic()
            elapsed = now - self._last_refill

            # Add fractional tokens based on elapsed time.
            # Keep the balance at or below the bucket capacity.
            self._tokens = min(
                self._capacity,
                self._tokens + elapsed * self._refill_rate_per_second,
            )
            self._last_refill = now

            if self._tokens < 1:
                return False

            self._tokens -= 1
            return True


def main() -> None:
    bucket = TokenBucket(
        capacity=2,
        refill_rate_per_second=1.0,
    )
    started_at = monotonic()
    for expected in (True, True, False):
        result = bucket.allow_request()
        print(
            f"elapsed={monotonic() - started_at:.2f}s: "
            f"{result} (expected {expected})"
        )

    sleep(1.1)
    for expected in (True, False):
        result = bucket.allow_request()
        print(
            f"elapsed={monotonic() - started_at:.2f}s: "
            f"{result} (expected {expected})"
        )

    sleep(1.1)
    result = bucket.allow_request()
    print(
        f"elapsed={monotonic() - started_at:.2f}s: "
        f"{result} (expected True)"
    )


if __name__ == "__main__":
    main()
