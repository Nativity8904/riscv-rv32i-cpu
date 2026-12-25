import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer

from tools.sim_runner import SimulationSuite, run_simulation


async def _reset_dut(dut, cycles: int = 2) -> None:
    dut.i_rst.value = 1
    dut.i_pc_next.value = 0

    for _ in range(cycles):
        await RisingEdge(dut.i_clk)
    dut.i_rst.value = 0
    await RisingEdge(dut.i_clk)


async def _pc_default(dut) -> int:
    dut.i_pc_next.value = int(dut.i_pc_next.value) + 4
    await RisingEdge(dut.i_clk)
    await Timer(1, unit="ns")
    return int(dut.o_pc.value)


@cocotb.test()
async def check_pc_reset(dut) -> None:
    """Test pc reset."""
    Clock(dut.i_clk, 10, unit="ns").start()
    await _reset_dut(dut)

    test_pc = 0
    for _ in range(100):
        test_pc += 4
        pc = await _pc_default(dut)
        assert test_pc == pc

    await _reset_dut(dut)
    assert 0x0 == int(dut.o_pc.value)


def test_pc() -> None:
    run_simulation(
        SimulationSuite(
            name="pc",
            top="pc",
            test_module="tb.test_pc",
            sources=("rtl/pc.sv",),
        )
    )
