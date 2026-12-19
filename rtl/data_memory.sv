`timescale 1ns / 1ps
`default_nettype none

module data_memory #(
    parameter int DATA_WIDTH = rv32_pkg::DATA_WIDTH,
    parameter int MEM_DEPTH  = rv32_pkg::MEM_DEPTH
) (
    input  logic                         i_clk,
    input  logic [$clog2(MEM_DEPTH)-1:0] i_addr,      //! Address for both read and write.
    input  logic                         i_w_enable,
    input  logic [       DATA_WIDTH-1:0] i_w_data,
    output logic [       DATA_WIDTH-1:0] o_r_data
);

    logic [DATA_WIDTH-1:0] mem[0:MEM_DEPTH-1];

    always_ff @(posedge i_clk) begin
        if (i_w_enable) begin
            mem[i_addr] <= i_w_data;
        end
    end

    assign o_r_data = mem[i_addr];

endmodule

`default_nettype wire
