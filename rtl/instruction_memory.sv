`timescale 1ns / 1ps
`default_nettype none

module instruction_memory(
    input logic i_clk,
    input logic [$clog2(rv32_pkg::MEM_DEPTH) - 1:0] i_addr,
    output logic [rv32_pkg::INST_WIDTH - 1:0] o_inst
);

logic [rv32_pkg::INST_WIDTH - 1:0] mem [0:rv32_pkg::MEM_DEPTH - 1]; //! Instruction memory array.

// PIPELINED
// always_ff @(posedge i_clk) begin
//     o_inst <= mem[i_addr];
// end

// SINGLE-CYCLE
assign o_inst <= mem[i_addr];

endmodule

`default_nettype wire
