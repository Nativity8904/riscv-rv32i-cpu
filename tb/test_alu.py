import random

import cocotb
from cocotb.triggers import Timer
from shared.constants import DATA_MASK, DATA_WIDTH
from shared.Opcode import Opcode_ALU
from shared.utilities import to_signed

from tools.sim_runner import SimulationSuite, run_simulation


async def _alu_calculate(dut, i_op_alu: Opcode_ALU, i_a: int, i_b: int) -> int:
    dut.i_op_alu.value = i_op_alu
    dut.i_a.value = i_a
    dut.i_b.value = i_b
    await Timer(1, unit="ns")
    return int(dut.o_c.value)


async def _check_all_ops(dut, i_a: int, i_b: int) -> None:
    # ADD
    o_c = await _alu_calculate(dut, Opcode_ALU.ADD, i_a, i_b)
    assert o_c == (i_a + i_b) & DATA_MASK

    # SUB
    o_c = await _alu_calculate(dut, Opcode_ALU.SUB, i_a, i_b)
    assert o_c == (i_a - i_b) & DATA_MASK

    # AND
    o_c = await _alu_calculate(dut, Opcode_ALU.AND, i_a, i_b)
    assert o_c == i_a & i_b

    # OR
    o_c = await _alu_calculate(dut, Opcode_ALU.OR, i_a, i_b)
    assert o_c == i_a | i_b

    # XOR
    o_c = await _alu_calculate(dut, Opcode_ALU.XOR, i_a, i_b)
    assert o_c == i_a ^ i_b

    # SLT
    o_c = await _alu_calculate(dut, Opcode_ALU.SLT, i_a, i_b)
    assert o_c == int(to_signed(i_a) < to_signed(i_b))

    # SLTU
    o_c = await _alu_calculate(dut, Opcode_ALU.SLTU, i_a, i_b)
    assert o_c == int(i_a < i_b)

    shamt = i_b & (DATA_WIDTH - 1)
    # SLL
    o_c = await _alu_calculate(dut, Opcode_ALU.SLL, i_a, i_b)
    assert o_c == (i_a << shamt) & DATA_MASK

    # SRL
    o_c = await _alu_calculate(dut, Opcode_ALU.SRL, i_a, i_b)
    assert o_c == (i_a >> shamt)

    # SRA
    o_c = await _alu_calculate(dut, Opcode_ALU.SRA, i_a, i_b)
    assert o_c == (to_signed(i_a) >> shamt) & DATA_MASK


@cocotb.test()
async def check_alu_edge_cases(dut):
    """Test signed/unsigned boundaries, overflow wrap, and shift edge cases."""
    sign_bit = 1 << (DATA_WIDTH - 1)
    edge_values = [
        0x0,
        0x1,
        DATA_WIDTH - 1,
        DATA_WIDTH,
        sign_bit - 1,
        sign_bit,
        DATA_MASK,
    ]
    for a in edge_values:
        for b in edge_values:
            await _check_all_ops(dut, a, b)


@cocotb.test()
async def check_alu_random_operations(dut):
    """Test all ALU operations across randomized 32-bit inputs."""
    for _ in range(100):
        test_a = random.randint(0, DATA_MASK)
        test_b = random.randint(0, DATA_MASK)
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
