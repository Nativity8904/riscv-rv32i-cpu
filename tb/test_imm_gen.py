import cocotb
from cocotb.triggers import Timer

from tools.sim_runner import SimulationSuite, run_simulation


@cocotb.test()
async def check_imm_gen_formats(dut):
    test_instrs = (
        (0x81234537, 0x81234000),  # LUI
        (0x81234517, 0x81234000),  # AUIPC
        (0xFFD00093, 0xFFFFFFFD),  # ADDI -3
        (0x00500083, 5),  # LB +5
        (0xFFF08067, 0xFFFFFFFF),  # JALR -1
        (0xFE008FA3, 0xFFFFFFFF),  # SB -1
        (0x80000063, 0xFFFFF000),  # BEQ -4096
        (0x000000E3, 2048),  # BEQ +2048
        (0x800000EF, 0xFFF00000),  # JAL -1048576
        (0x001800EF, 0x80800),  # JAL +0x80800
        (0xFE000033, 0),  # Register opcode
        (0xFFFFFFFF, 0),  # Unknown opcode
    )
    for instr, expected in test_instrs:
        dut.i_instr.value = instr
        await Timer(1, unit="ns")
        assert int(dut.o_imm.value) == expected


def test_imm_gen() -> None:
    run_simulation(
        SimulationSuite(
            name="imm_gen",
            top="imm_gen",
            test_module="tb.test_imm_gen",
            sources=("rtl/imm_gen.sv",),
        )
    )
