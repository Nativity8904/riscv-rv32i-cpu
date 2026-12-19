`timescale 1ns / 1ps
`default_nettype none

module data_memory #(
    parameter int DATA_WIDTH = rv32_pkg::DATA_WIDTH,
    parameter int MEM_DEPTH  = rv32_pkg::MEM_DEPTH
) (
    input  logic                         i_clk,
    input  logic                         i_write_en,
    input  logic [       DATA_WIDTH-1:0] i_data,
    input  logic [$clog2(MEM_DEPTH)-1:0] i_addr,
    output logic [       DATA_WIDTH-1:0] o_data
);

    logic [DATA_WIDTH-1:0] mem[0:MEM_DEPTH-1];

    always_ff @(posedge i_clk) begin
        if (i_write_en) begin
            mem[i_addr] <= i_data;
        end
    end

    assign o_data = mem[i_addr];

endmodule

`default_nettype wire
