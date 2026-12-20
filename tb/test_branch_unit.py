import random

import cocotb
from cocotb.triggers import Timer
from shared.constants import DATA_MASK, DATA_WIDTH
from shared.Opcode import Opcode_Branch
from shared.utilities import to_signed

from tools.sim_runner import SimulationSuite, run_simulation


async def _branch_unit_calculate(
    dut, i_op_branch: Opcode_Branch, i_a: int, i_b: int, i_branch_enable: int = 1
) -> int:
    dut.i_branch_enable.value = i_branch_enable
    dut.i_op_branch.value = i_op_branch
    dut.i_a.value = i_a
    dut.i_b.value = i_b
    await Timer(1, unit="ns")
    return int(dut.o_take.value)


async def _check_all_ops(dut, i_a: int, i_b: int, i_branch_enable: int = 1) -> None:
    # BEQ
    o_take = await _branch_unit_calculate(dut, Opcode_Branch.BEQ, i_a, i_b, i_branch_enable)
    assert o_take == int(i_a == i_b and i_branch_enable)

    # BNE
    o_take = await _branch_unit_calculate(dut, Opcode_Branch.BNE, i_a, i_b, i_branch_enable)
    assert o_take == int(i_a != i_b and i_branch_enable)

    # BLT
    o_take = await _branch_unit_calculate(dut, Opcode_Branch.BLT, i_a, i_b, i_branch_enable)
    assert o_take == int(to_signed(i_a) < to_signed(i_b) and i_branch_enable)

    # BGE
    o_take = await _branch_unit_calculate(dut, Opcode_Branch.BGE, i_a, i_b, i_branch_enable)
    assert o_take == int(to_signed(i_a) >= to_signed(i_b) and i_branch_enable)

    # BLTU
    o_take = await _branch_unit_calculate(dut, Opcode_Branch.BLTU, i_a, i_b, i_branch_enable)
    assert o_take == int(i_a < i_b and i_branch_enable)

    # BGEU
    o_take = await _branch_unit_calculate(dut, Opcode_Branch.BGEU, i_a, i_b, i_branch_enable)
    assert o_take == int(i_a >= i_b and i_branch_enable)


@cocotb.test()
async def check_branch_unit_edge_cases(dut):
    """Test equality and signed/unsigned boundary values."""
    sign_bit = 1 << (DATA_WIDTH - 1)
    edge_values = [
        0x0,
        0x1,
        DATA_WIDTH,
        sign_bit - 1,
        sign_bit,
        DATA_MASK,
    ]
    for a in edge_values:
        for b in edge_values:
            await _check_all_ops(dut, a, b)


@cocotb.test()
async def check_branch_unit_random_operations(dut):
    """Test all branch_unit operations across 100 randomized 32-bit inputs."""
    for _ in range(100):
        test_a = random.randint(0, DATA_MASK)
        test_b = random.randint(0, DATA_MASK)
        await _check_all_ops(dut, test_a, test_b)


@cocotb.test()
async def check_branch_unit_i_branch_enable_is_0(dut):
    """Test all branch_unit operations when i_branch_enable == 0"""
    for _ in range(10):
        test_a = random.randint(0, DATA_MASK)
        test_b = random.randint(0, DATA_MASK)
        await _check_all_ops(dut, test_a, test_b, i_branch_enable=0)


def test_branch_unit() -> None:
    run_simulation(
        SimulationSuite(
            name="branch_unit",
            top="branch_unit",
            test_module="tb.test_branch_unit",
            sources=("rtl/branch_unit.sv",),
        )
    )
