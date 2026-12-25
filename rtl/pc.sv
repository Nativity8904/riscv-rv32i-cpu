`timescale 1ns / 1ps
`default_nettype none

module pc #(
    parameter int PC_WIDTH = rv32_pkg::PC_WIDTH
) (
    input logic i_clk,
    input logic i_rst,
    input logic [PC_WIDTH - 1:0] i_pc_next,
    output logic [PC_WIDTH - 1:0] o_pc
);

    always_ff @(posedge i_clk) begin
        if (i_rst) begin
            o_pc <= 'd0;
        end else begin
            o_pc <= i_pc_next;
        end
    end

endmodule

`default_nettype wire
