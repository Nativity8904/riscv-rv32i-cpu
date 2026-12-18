`timescale 1ns / 1ps
`default_nettype none

module reg_file (
    input logic i_clk,
    input logic i_rst,
    input logic i_write_en,
    input logic [rv32_pkg::DATA_WIDTH - 1:0] i_rd,
    input logic [$clog2(rv32_pkg::DATA_WIDTH) - 1:0] i_rd_addr,
    input logic [$clog2(rv32_pkg::DATA_WIDTH) - 1:0] i_rs1_addr,
    input logic [$clog2(rv32_pkg::DATA_WIDTH) - 1:0] i_rs2_addr,
    output logic [rv32_pkg::DATA_WIDTH - 1:0] o_rs1,
    output logic [rv32_pkg::DATA_WIDTH - 1:0] o_rs2
);
    logic [rv32_pkg::DATA_WIDTH - 1:0] regs[rv32_pkg::DATA_WIDTH - 1:0];

    always_ff @(posedge i_clk) begin
        if (i_rst) begin
            for (int i = 0; i < int'(rv32_pkg::DATA_WIDTH); i++) begin
                regs[i] <= 32'b0;
            end
        end else if (i_write_en && (i_rd_addr != 0)) begin  // Ignore i_rd_addr == 0
            regs[i_rd_addr] <= i_rd;
        end
    end

    assign o_rs1 = (i_rs1_addr == 0) ? 32'b0 : regs[i_rs1_addr];
    assign o_rs2 = (i_rs2_addr == 0) ? 32'b0 : regs[i_rs2_addr];

endmodule

`default_nettype wire
