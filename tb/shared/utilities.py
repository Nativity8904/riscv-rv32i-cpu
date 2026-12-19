from shared.constants import DATA_WIDTH


def to_signed(val: int, bit_width: int = DATA_WIDTH) -> int:
    if val >= (1 << (bit_width - 1)):
        val -= 1 << bit_width
    return val
