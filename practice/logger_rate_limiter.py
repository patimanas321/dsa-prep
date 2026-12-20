"""Problem: https://leetcode.com/problems/logger-rate-limiter/

What:
Given a message and its timestamp, decide whether to print it. A message may
be printed only if it has not been printed in the previous 10 seconds.

Approach:
Store the last accepted timestamp for each message in a hash map. Accept a
message if it is new or at least 10 seconds have passed since its last
accepted timestamp; update the map only when accepting it.
"""


class Logger:
    COOLDOWN_SECONDS = 10

    def __init__(self) -> None:
        self._last_printed: dict[str, int] = {}

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        last_timestamp = self._last_printed.get(message)
        if (
            last_timestamp is not None
            and timestamp - last_timestamp < self.COOLDOWN_SECONDS
        ):
            return False

        self._last_printed[message] = timestamp
        return True


def main() -> None:
    logger = Logger()
    requests = (
        (1, "foo", True),
        (2, "bar", True),
        (3, "foo", False),
        (8, "bar", False),
        (10, "foo", False),
        (11, "foo", True),
    )
    for timestamp, message, expected in requests:
        result = logger.shouldPrintMessage(timestamp, message)
        print(
            f"timestamp={timestamp}, message={message!r}: "
            f"{result} (expected {expected})"
        )


if __name__ == "__main__":
    main()
