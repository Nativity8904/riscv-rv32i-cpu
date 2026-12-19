`timescale 1ns / 1ps
`default_nettype none

module reg_file #(
    parameter int DATA_WIDTH = rv32_pkg::DATA_WIDTH,
    parameter int REG_COUNT  = rv32_pkg::REG_COUNT
) (
    input  logic                         i_clk,
    input  logic                         i_rst,
    input  logic                         i_write_en,
    input  logic [       DATA_WIDTH-1:0] i_rd,
    input  logic [$clog2(REG_COUNT)-1:0] i_rd_addr,
    input  logic [$clog2(REG_COUNT)-1:0] i_rs1_addr,
    input  logic [$clog2(REG_COUNT)-1:0] i_rs2_addr,
    output logic [       DATA_WIDTH-1:0] o_rs1,
    output logic [       DATA_WIDTH-1:0] o_rs2
);
    logic [DATA_WIDTH-1:0] regs[0:REG_COUNT-1];

    always_ff @(posedge i_clk) begin
        if (i_rst) begin
            for (int i = 0; i < REG_COUNT; i++) begin
                regs[i] <= '0;
            end
        end else if (i_write_en && (i_rd_addr != '0)) begin  // Ignore i_rd_addr == 0
            regs[i_rd_addr] <= i_rd;
        end
    end

    assign o_rs1 = (i_rs1_addr == '0) ? '0 : regs[i_rs1_addr];
    assign o_rs2 = (i_rs2_addr == '0) ? '0 : regs[i_rs2_addr];

endmodule

`default_nettype wire
