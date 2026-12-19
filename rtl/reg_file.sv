`timescale 1ns / 1ps
`default_nettype none

module reg_file #(
    parameter int DATA_WIDTH = rv32_pkg::DATA_WIDTH,
    parameter int REG_COUNT  = rv32_pkg::REG_COUNT
) (
    input  logic                         i_clk,
    input  logic                         i_rst,
    input  logic                         i_w_enable,
    input  logic [       DATA_WIDTH-1:0] i_w_data,
    input  logic [$clog2(REG_COUNT)-1:0] i_w_addr,
    input  logic [$clog2(REG_COUNT)-1:0] i_r_s1_addr,
    input  logic [$clog2(REG_COUNT)-1:0] i_r_s2_addr,
    output logic [       DATA_WIDTH-1:0] o_r_s1_data,
    output logic [       DATA_WIDTH-1:0] o_r_s2_data
);
    logic [DATA_WIDTH-1:0] regs[0:REG_COUNT-1];

    always_ff @(posedge i_clk) begin
        if (i_rst) begin
            for (int i = 0; i < REG_COUNT; i++) begin
                regs[i] <= '0;
            end
        end else if (i_w_enable && (i_w_addr != '0)) begin  // Ignore i_w_addr == 0
            regs[i_w_addr] <= i_w_data;
        end
    end

    assign o_r_s1_data = (i_r_s1_addr == '0) ? '0 : regs[i_r_s1_addr];
    assign o_r_s2_data = (i_r_s2_addr == '0) ? '0 : regs[i_r_s2_addr];

endmodule

`default_nettype wire
