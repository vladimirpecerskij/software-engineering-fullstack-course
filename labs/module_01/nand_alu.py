"""Модуль 1 (Nand2Tetris, гл. 1-2): Построение 16-битного АЛУ из единственного вентиля NAND."""

def nand(a: int, b: int) -> int:
    return 1 if not (a and b) else 0

def gate_not(a: int) -> int:
    return nand(a, a)

def gate_and(a: int, b: int) -> int:
    return gate_not(nand(a, b))

def gate_or(a: int, b: int) -> int:
    return nand(gate_not(a), gate_not(b))

def gate_xor(a: int, b: int) -> int:
    return gate_and(gate_or(a, b), nand(a, b))

def half_adder(a: int, b: int) -> tuple[int, int]:
    return gate_xor(a, b), gate_and(a, b)  # (sum, carry)

def full_adder(a: int, b: int, c: int) -> tuple[int, int]:
    s1, c1 = half_adder(a, b)
    s2, c2 = half_adder(s1, c)
    return s2, gate_or(c1, c2)

def add16(a: list[int], b: list[int]) -> list[int]:
    """16-битный сумматор (младший бит — индекс 15, старший — индекс 0)."""
    out = [0] * 16
    carry = 0
    for i in range(15, -1, -1):
        out[i], carry = full_adder(a[i], b[i], carry)
    return out

def int_to_bits16(val: int) -> list[int]:
    return [(val >> i) & 1 for i in range(15, -1, -1)]

def bits16_to_int(bits: list[int]) -> int:
    val = sum(b << (15 - i) for i, b in enumerate(bits))
    return val - (1 << 16) if bits[0] == 1 else val

def hack_alu(x: list[int], y: list[int], zx: int, nx: int, zy: int, ny: int, f: int, no: int) -> tuple[list[int], int, int]:
    """16-битное АЛУ платформы Hack. Возвращает (out, zr, ng)."""
    if zx:
        x = [0] * 16
    if nx:
        x = [gate_not(b) for b in x]
    if zy:
        y = [0] * 16
    if ny:
        y = [gate_not(b) for b in y]

    out = add16(x, y) if f else [gate_and(x[i], y[i]) for i in range(16)]
    if no:
        out = [gate_not(b) for b in out]

    zr = 1 if all(b == 0 for b in out) else 0
    ng = out[0]
    return out, zr, ng

if __name__ == "__main__":
    a = int_to_bits16(25)
    b = int_to_bits16(17)
    res_add, zr, ng = hack_alu(a, b, zx=0, nx=0, zy=0, ny=0, f=1, no=0)  # x + y
    res_sub, _, ng_sub = hack_alu(b, a, zx=0, nx=1, zy=0, ny=0, f=1, no=1)  # 17 - 25 = -8
    print(f"25 + 17 = {bits16_to_int(res_add)} (zr={zr}, ng={ng})")
    print(f"17 - 25 = {bits16_to_int(res_sub)} (ng={ng_sub})")
