# Problem: https://leetcode.com/problems/implement-queue-using-stacks/


class MyQueue:
    def __init__(self) -> None:
        self.input_stack: list[int] = []
        self.output_stack: list[int] = []

    def push(self, x: int) -> None:
        self.input_stack.append(x)

    def pop(self) -> int:
        self._move_to_output()
        return self.output_stack.pop()

    def peek(self) -> int:
        self._move_to_output()
        return self.output_stack[-1]

    def empty(self) -> bool:
        return not self.input_stack and not self.output_stack

    def _move_to_output(self) -> None:
        if not self.output_stack:
            while self.input_stack:
                self.output_stack.append(self.input_stack.pop())


if __name__ == "__main__":
    queue = MyQueue()
    queue.push(1)
    queue.push(2)
    print(f"{queue.peek()} (expected 1)")
    print(f"{queue.pop()} (expected 1)")
    print(f"{queue.empty()} (expected False)")

    queue.push(3)
    print(f"{queue.pop()} (expected 2)")
    print(f"{queue.pop()} (expected 3)")
    print(f"{queue.empty()} (expected True)")
