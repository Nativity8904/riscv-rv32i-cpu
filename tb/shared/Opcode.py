from enum import IntEnum


class Opcode(IntEnum):
    LUI = 0b0110111
    AUIPC = 0b0010111
    JAL = 0b1101111
    STORE = 0b0100011
    ALU = 0b0110011
    JALR = 0b1100111
    LOAD = 0b0000011
    ALUI = 0b0010011


class Opcode_ALU(IntEnum):
    ADD = 0b011001
    SUB = 0b011011
    AND = 0b011101
    OR = 0b011111
    XOR = 0b100001
    SLT = 0b100011
    SLTU = 0b100101
    SLL = 0b100111
    SRL = 0b101001
    SRA = 0b101011


class Opcode_Branch(IntEnum):
    BEQ = 0b000
    BNE = 0b001
    BLT = 0b100
    BGE = 0b101
    BLTU = 0b110
    BGEU = 0b111
