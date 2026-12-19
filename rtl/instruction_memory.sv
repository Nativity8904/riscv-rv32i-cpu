`timescale 1ns / 1ps
`default_nettype none

module instruction_memory #(
    parameter int INST_WIDTH = rv32_pkg::INST_WIDTH,
    parameter int MEM_DEPTH  = rv32_pkg::MEM_DEPTH
) (
    input  logic                         i_clk,
    input  logic                         i_w_enable,
    input  logic [       INST_WIDTH-1:0] i_w_data,
    input  logic [$clog2(MEM_DEPTH)-1:0] i_w_addr,
    input  logic [$clog2(MEM_DEPTH)-1:0] i_r_addr,
    output logic [       INST_WIDTH-1:0] o_r_data
);

    logic [INST_WIDTH-1:0] mem[0:MEM_DEPTH-1];  //! Instruction memory array.

    always_ff @(posedge i_clk) begin
        if (i_w_enable) begin
            mem[i_w_addr] <= i_w_data;
        end
    end

    // PIPELINED
    // always_ff @(posedge i_clk) begin
    //     o_r_data <= mem[i_r_addr];
    // end

    // SINGLE-CYCLE
    assign o_r_data = mem[i_r_addr];

endmodule

`default_nettype wire
