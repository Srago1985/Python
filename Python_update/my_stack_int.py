class MyStackInt:
    def __init__(self):
        self._stack = []
        self._max_stack = []

    def push(self, num: int) -> None:
        self._stack.append(num)
        if not self._max_stack:
            self._max_stack.append(num)
        else:
            current_max = self._max_stack[-1]
            self._max_stack.append(max(num, current_max))

    def pop(self) -> int:
        if not self._stack:
            raise IndexError("pop from empty stack")
        self._max_stack.pop()
        return self._stack.pop()

    def max(self) -> int:
        if not self._stack:
            raise IndexError("max from empty stack")
        return self._max_stack[-1]