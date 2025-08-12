"""_A Brainfuck interpreter written in Python._
"""

import sys
import readchar

COMMANDS = "+-<>[].,"


def get_loop_positions(code: str) -> dict[int, int]:
    stack, bracemap = [], {}

    for pos, cmd in enumerate(code):
        match cmd:
            case "[":
                stack.append(pos)
            case "]":
                start = stack.pop()
                bracemap[start], bracemap[pos] = pos, start

    return bracemap


def execute(code: str):

    bracemap = get_loop_positions(code)

    array = [0]

    data_pointer = 0
    dp = data_pointer

    instruction_pointer = 0
    ip = instruction_pointer

    while ip < len(code):
        match code[ip]:
            case ">":
                dp += 1
                if dp == len(array): array.append(0)
            case "<":
                dp -= 1 if dp > 0 else exit("Error: Pointer moved left of 0")
            case "+":
                array[dp] = (array[dp] + 1) % 256
            case "-":
                array[dp] = (array[dp] - 1) % 256
            case "[":
                if not array[dp]: ip = bracemap[ip]
            case "]":
                if array[dp]: ip = bracemap[ip]
            case ".":
                sys.stdout.write(chr(array[dp]))
            case ",":
                array[dp] = ord(readchar.readchar())

        ip += 1


def main():
    if len(sys.argv) != 2:
        exit(f"Usage: '{sys.argv[0]}' filename")

    try:
        with open(sys.argv[1], "r", encoding="utf8") as f:
            code = "".join(char for char in f.read() if char in COMMANDS)
            execute(code)
    except FileNotFoundError:
        exit(f"Error: File '{sys.argv[1]}' not found")


if __name__ == "__main__":
    main()
