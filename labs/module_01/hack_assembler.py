"""Модуль 1 (Nand2Tetris, гл. 6): Двухпроходный ассемблер для архитектуры Hack."""

COMP_TABLE = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101",
}
DEST_TABLE = {"": "000", "M": "001", "D": "010", "MD": "011", "A": "100", "AM": "101", "AD": "110", "AMD": "111"}
JUMP_TABLE = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011", "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}

def assemble(asm_lines: list[str]) -> list[str]:
    symbols = {f"R{i}": i for i in range(16)}
    symbols.update({"SCREEN": 16384, "KBD": 24576, "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4})

    clean_lines = []
    for line in asm_lines:
        code = line.split("//")[0].strip()
        if code:
            clean_lines.append(code)

    # Проход 1: регистрация меток (LABEL)
    rom_addr = 0
    instructions = []
    for line in clean_lines:
        if line.startswith("(") and line.endswith(")"):
            symbols[line[1:-1]] = rom_addr
        else:
            instructions.append(line)
            rom_addr += 1

    # Проход 2: трансляция A- и C-инструкций в 16-битный код
    next_var_addr = 16
    binary_code = []
    for inst in instructions:
        if inst.startswith("@"):
            symbol = inst[1:]
            if symbol.isdigit():
                addr = int(symbol)
            else:
                if symbol not in symbols:
                    symbols[symbol] = next_var_addr
                    next_var_addr += 1
                addr = symbols[symbol]
            binary_code.append(f"0{addr:015b}")
        else:
            dest, rest = (inst.split("=") if "=" in inst else ("", inst))
            comp, jump = (rest.split(";") if ";" in rest else (rest, ""))
            binary_code.append(f"111{COMP_TABLE[comp]}{DEST_TABLE[dest]}{JUMP_TABLE[jump]}")
    return binary_code

if __name__ == "__main__":
    sample_program = [
        "// Сложение чисел от 1 до 10 (R0 = 55)",
        "@sum", "M=0",
        "@i", "M=1",
        "(LOOP)",
        "@i", "D=M", "@10", "D=D-A", "@END", "D;JGT",
        "@i", "D=M", "@sum", "M=D+M",
        "@i", "M=M+1",
        "@LOOP", "0;JMP",
        "(END)",
    ]
    machine_code = assemble(sample_program)
    print(f"Assembled {len(machine_code)} Hack instructions:")
    for idx, word in enumerate(machine_code[:8]):
        print(f"  {idx:02d}: {word}")
