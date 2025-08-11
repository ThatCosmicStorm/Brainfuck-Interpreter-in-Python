"""_A Brainfuck interpreter written in Python._
"""

import sys
import readchar

COMMANDS = "+-<>[].,"


def get_loop_positions(code) -> dict[int, int]:
    stack: list[int] = []
    bracemap: dict[int, int] = {}

    for pos, cmd in enumerate(code):
        match cmd:
            case "[":
                stack.append(pos)
            case "]":
                start: int = stack.pop()
                bracemap[start] = pos
                bracemap[pos] = start

    return bracemap


def logic(code):

    bracemap = get_loop_positions(code)

    array: list[int] = [0]
    data_ptr: int = 0
    instruct_ptr: int = 0

    while instruct_ptr < len(code):
        command: str = code[instruct_ptr]
        cell: int = array[data_ptr]
        match command:
            case ">":
                data_ptr += 1
                if data_ptr == len(array):
                    array.append(0)
            case "<":
                if data_ptr > 0:
                    data_ptr -= 1
                else:
                    raise RuntimeError(
                        "Attempted to move data pointer left from cell 0"
                    )
            case "+":
                if cell < 255:
                    array[data_ptr] += 1
                else:
                    array[data_ptr] = 0
            case "-":
                if cell > 0:
                    array[data_ptr] -= 1
                else:
                    array[data_ptr] = 255
            case "[":
                if not cell:
                    instruct_ptr = bracemap[instruct_ptr]
            case "]":
                if cell:
                    instruct_ptr = bracemap[instruct_ptr]
            case ".":
                ascii_char: str = chr(cell)
                sys.stdout.write(ascii_char)
            case ",":
                cell = ord(readchar.readchar())

        instruct_ptr += 1


def main():
    if len(sys.argv) != 2:
        raise RuntimeError(f"Usage: '{sys.argv[0]}' filename")

    with open(sys.argv[1], "r", encoding="utf8") as f:
        code = f.read()
        code = "".join(char for char in code if char in COMMANDS)
        logic(code)


if __name__ == "__main__":
    main()
