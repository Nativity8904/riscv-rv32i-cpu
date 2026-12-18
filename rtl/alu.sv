`timescale 1ns / 1ps
`default_nettype none

module alu (
    input rv32_pkg::op_alu_t i_op_alu,
    input logic [rv32_pkg::DATA_WIDTH - 1:0] i_a,
    input logic [rv32_pkg::DATA_WIDTH - 1:0] i_b,
    output logic [rv32_pkg::DATA_WIDTH - 1:0] o_c
);

    always_comb begin
        unique case (i_op_alu)
            rv32_pkg::ADD: o_c = i_a + i_b;
            rv32_pkg::SUB: o_c = i_a - i_b;
            rv32_pkg::AND: o_c = i_a & i_b;
            rv32_pkg::OR: o_c = i_a | i_b;
            rv32_pkg::XOR: o_c = i_a ^ i_b;
            rv32_pkg::SLT: o_c = (signed'(i_a) < signed'(i_b)) ? 32'd1 : 32'd0;
            rv32_pkg::SLTU: o_c = (i_a < i_b) ? 32'd1 : 32'd0;
            // Only use the lowest 5 bits.
            rv32_pkg::SLL: o_c = i_a << i_b[4:0];
            rv32_pkg::SRL: o_c = i_a >> i_b[4:0];
            rv32_pkg::SRA: o_c = unsigned'(signed'(i_a) >>> i_b[4:0]);
            default: o_c = 32'b0;
        endcase
    end

endmodule

`default_nettype wire
