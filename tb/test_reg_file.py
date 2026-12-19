import random

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer
from shared.constants import DATA_MASK, REG_COUNT

from tools.sim_runner import SimulationSuite, run_simulation


async def _reset_dut(dut, cycles: int = 2) -> None:
    dut.i_rst.value = 1

    dut.i_w_enable.value = 0
    dut.i_w_data.value = 0
    dut.i_w_addr.value = 0
    dut.i_r_s1_addr.value = 0
    dut.i_r_s2_addr.value = 0

    for _ in range(cycles):
        await RisingEdge(dut.i_clk)
    dut.i_rst.value = 0
    await RisingEdge(dut.i_clk)


async def _write_reg(dut, i_w_addr: int, i_w_data: int) -> None:
    dut.i_w_enable.value = 1
    dut.i_w_addr.value = i_w_addr
    dut.i_w_data.value = i_w_data
    await RisingEdge(dut.i_clk)
    dut.i_w_enable.value = 0


async def _read_regs(dut, i_r_s1_addr: int, i_r_s2_addr: int) -> tuple[int, int]:
    dut.i_r_s1_addr.value = i_r_s1_addr
    dut.i_r_s2_addr.value = i_r_s2_addr
    await Timer(1, unit="ns")
    return int(dut.o_r_s1_data.value), int(dut.o_r_s2_data.value)


@cocotb.test()
async def check_reg_file_reset(dut) -> None:
    """Test reset, read/write behavior, and x0 hardwiring."""
    Clock(dut.i_clk, 10, unit="ns").start()
    await _reset_dut(dut)

    # Puts random non-zero data in regs and tests.
    for addr in range(1, REG_COUNT):
        await _write_reg(dut, addr, random.randint(1, DATA_MASK))

        rs1, rs2 = await _read_regs(dut, addr, addr)

        assert rs1 != 0x0
        assert rs2 != 0x0

    await _reset_dut(dut)

    # Test if reset is all zero.
    for addr in range(REG_COUNT):
        rs1, rs2 = await _read_regs(dut, addr, addr)

        assert rs1 == 0x0
        assert rs2 == 0x0


@cocotb.test()
async def check_reg_file_read_write(dut) -> None:
    """Test read/write behavior."""
    Clock(dut.i_clk, 10, unit="ns").start()
    await _reset_dut(dut)

    test_data = [0] + [random.randint(1, DATA_MASK) for _ in range(1, REG_COUNT)]

    for addr in range(1, REG_COUNT):
        await _write_reg(dut, addr, test_data[addr])

    for addr in range(1, REG_COUNT):
        next_addr = (addr + 1) % REG_COUNT

        rs1, rs2 = await _read_regs(dut, addr, next_addr)

        assert rs1 == test_data[addr]
        assert rs2 == test_data[next_addr]


@cocotb.test()
async def check_reg_file_i_w_enable_is_0(dut) -> None:
    """Test when i_w_enable = 0, should not write."""
    Clock(dut.i_clk, 10, unit="ns").start()
    await _reset_dut(dut)

    test_val = random.randint(1, 0x0000_FFFF)
    test_addr = random.randint(1, REG_COUNT - 1)

    await _write_reg(dut, test_addr, test_val)

    rs1, rs2 = await _read_regs(dut, test_addr, test_addr)
    assert rs1 == test_val
    assert rs2 == test_val

    # _write_reg except i_w_enable.value = 0
    dut.i_w_enable.value = 0
    dut.i_w_addr.value = test_addr
    dut.i_w_data.value = random.randint(0x0000_FFFF, DATA_MASK)
    await RisingEdge(dut.i_clk)
    dut.i_w_enable.value = 0

    rs1, rs2 = await _read_regs(dut, test_addr, test_addr)
    assert rs1 == test_val
    assert rs2 == test_val


@cocotb.test()
async def check_reg_file_write_x0(dut) -> None:
    """Test behavior writing to x0."""
    Clock(dut.i_clk, 10, unit="ns").start()
    await _reset_dut(dut)

    rs1, rs2 = await _read_regs(dut, 0x0, 0x0)
    assert rs1 == 0x0
    assert rs2 == 0x0

    await _write_reg(dut, 0x0, random.randint(1, DATA_MASK))

    rs1, rs2 = await _read_regs(dut, 0x0, 0x0)
    assert rs1 == 0x0
    assert rs2 == 0x0


@cocotb.test()
async def check_reg_file_write_reg_with_0(dut) -> None:
    """Test behavior writing zero to a non-zero register."""
    Clock(dut.i_clk, 10, unit="ns").start()
    await _reset_dut(dut)

    test_addr = random.randint(1, REG_COUNT - 1)

    await _write_reg(dut, test_addr, random.randint(1, DATA_MASK))
    rs1, rs2 = await _read_regs(dut, test_addr, test_addr)
    assert rs1 != 0x0
    assert rs2 != 0x0

    await _write_reg(dut, test_addr, 0x0)
    rs1, rs2 = await _read_regs(dut, test_addr, test_addr)
    assert rs1 == 0x0
    assert rs2 == 0x0


def test_reg_file() -> None:
    run_simulation(
        SimulationSuite(
            name="reg_file",
            top="reg_file",
            test_module="tb.test_reg_file",
            sources=("rtl/reg_file.sv",),
        )
    )
