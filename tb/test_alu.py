import random

import cocotb
from cocotb.triggers import Timer
from shared.Opcode import Opcode_ALU
from shared.utilities import to_signed

from tools.sim_runner import SimulationSuite, run_simulation


async def _alu_calculate(dut, i_op_alu: Opcode_ALU, i_a: int, i_b: int) -> int:
    dut.i_op_alu.value = i_op_alu
    dut.i_a.value = i_a
    dut.i_b.value = i_b
    await Timer(1, unit="ns")
    return int(dut.o_c.value)


async def _check_all_ops(dut, test_a: int, test_b: int) -> None:
    # ADD
    o_c = await _alu_calculate(dut, Opcode_ALU.ADD, test_a, test_b)
    assert o_c == (test_a + test_b) & 0xFFFF_FFFF

    # SUB
    o_c = await _alu_calculate(dut, Opcode_ALU.SUB, test_a, test_b)
    assert o_c == (test_a - test_b) & 0xFFFF_FFFF

    # AND
    o_c = await _alu_calculate(dut, Opcode_ALU.AND, test_a, test_b)
    assert o_c == test_a & test_b

    # OR
    o_c = await _alu_calculate(dut, Opcode_ALU.OR, test_a, test_b)
    assert o_c == test_a | test_b

    # XOR
    o_c = await _alu_calculate(dut, Opcode_ALU.XOR, test_a, test_b)
    assert o_c == test_a ^ test_b

    # SLT
    o_c = await _alu_calculate(dut, Opcode_ALU.SLT, test_a, test_b)
    assert o_c == int(to_signed(test_a) < to_signed(test_b))

    # SLTU
    o_c = await _alu_calculate(dut, Opcode_ALU.SLTU, test_a, test_b)
    assert o_c == int(test_a < test_b)

    shamt = test_b & 0x1F
    # SLL
    o_c = await _alu_calculate(dut, Opcode_ALU.SLL, test_a, test_b)
    assert o_c == (test_a << shamt) & 0xFFFF_FFFF

    # SRL
    o_c = await _alu_calculate(dut, Opcode_ALU.SRL, test_a, test_b)
    assert o_c == (test_a >> shamt)

    # SRA
    o_c = await _alu_calculate(dut, Opcode_ALU.SRA, test_a, test_b)
    assert o_c == (to_signed(test_a) >> shamt) & 0xFFFF_FFFF


@cocotb.test()
async def check_alu_edge_cases(dut):
    """Test signed/unsigned boundaries, overflow wrap, and shift edge cases."""
    edge_values = [
        0x0000_0000,
        0x0000_0001,
        0x0000_001F,
        0x0000_0020,
        0x7FFF_FFFF,
        0x8000_0000,
        0xFFFF_FFFF,
    ]
    for a in edge_values:
        for b in edge_values:
            await _check_all_ops(dut, a, b)


@cocotb.test()
async def check_alu_random_operations(dut):
    """Test all ALU operations across randomized 32-bit inputs."""
    for _ in range(100):
        test_a = random.randint(0, 0xFFFF_FFFF)
        test_b = random.randint(0, 0xFFFF_FFFF)
        await _check_all_ops(dut, test_a, test_b)


def test_alu() -> None:
    run_simulation(
        SimulationSuite(
            name="alu",
            top="alu",
            test_module="tb.test_alu",
            sources=("rtl/alu.sv",),
        )
    )
