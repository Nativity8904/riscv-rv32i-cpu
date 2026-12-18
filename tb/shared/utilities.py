def to_signed(val: int, bit_width: int = 32) -> int:
    if val >= (1 << (bit_width - 1)):
        val -= 1 << bit_width
    return val
