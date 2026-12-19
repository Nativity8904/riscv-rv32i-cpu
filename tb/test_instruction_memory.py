import random

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer
from shared.constants import DATA_MASK, MEM_DEPTH

from tools.sim_runner import SimulationSuite, run_simulation


async def _write_mem(dut, i_w_addr: int, i_w_data: int) -> None:
    dut.i_w_enable.value = 1
    dut.i_w_addr.value = i_w_addr
    dut.i_w_data.value = i_w_data
    await RisingEdge(dut.i_clk)
    dut.i_w_enable.value = 0


async def _read_mem(dut, i_r_addr: int) -> int:
    dut.i_r_addr.value = i_r_addr
    await Timer(1, unit="ns")
    return int(dut.o_r_data.value)


@cocotb.test()
async def check_instruction_memory_read_write(dut) -> None:
    """Test read/write behavior."""
    Clock(dut.i_clk, 10, unit="ns").start()

    test_mem = [random.randint(1, DATA_MASK) for _ in range(0, MEM_DEPTH)]

    for addr in range(0, MEM_DEPTH):
        await _write_mem(dut, addr, test_mem[addr])

    for addr in range(0, MEM_DEPTH):
        data = await _read_mem(dut, addr)

        assert data == test_mem[addr]


@cocotb.test()
async def check_instruction_memory_i_w_enable_is_0(dut) -> None:
    """Test when i_w_enable = 0, should not write."""
    Clock(dut.i_clk, 10, unit="ns").start()

    test_addr = random.randint(0, MEM_DEPTH - 1)
    test_data = random.randint(1, DATA_MASK)

    await _write_mem(dut, test_addr, test_data)

    data = await _read_mem(dut, test_addr)
    assert data == test_data

    # _write_mem except i_w_enable.value = 0
    dut.i_w_enable.value = 0
    dut.i_w_addr.value = test_addr
    dut.i_w_data.value = 0  # test_data != 0
    await RisingEdge(dut.i_clk)
    dut.i_w_enable.value = 0

    data = await _read_mem(dut, test_addr)
    assert data == test_data


def test_instruction_memory() -> None:
    run_simulation(
        SimulationSuite(
            name="instruction_memory",
            top="instruction_memory",
            test_module="tb.test_instruction_memory",
            sources=("rtl/instruction_memory.sv",),
        )
    )
