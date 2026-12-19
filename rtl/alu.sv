`timescale 1ns / 1ps
`default_nettype none

module alu #(
    parameter int DATA_WIDTH = rv32_pkg::DATA_WIDTH
) (
    input  rv32_pkg::op_alu_t                  i_op_alu,
    input  logic              [DATA_WIDTH-1:0] i_a,
    input  logic              [DATA_WIDTH-1:0] i_b,
    output logic              [DATA_WIDTH-1:0] o_c
);
    import rv32_pkg::ADD, rv32_pkg::SUB, rv32_pkg::AND, rv32_pkg::OR, rv32_pkg::XOR;
    import rv32_pkg::SLT, rv32_pkg::SLTU, rv32_pkg::SLL, rv32_pkg::SRL, rv32_pkg::SRA;

    always_comb begin
        unique case (i_op_alu)
            ADD:     o_c = i_a + i_b;
            SUB:     o_c = i_a - i_b;
            AND:     o_c = i_a & i_b;
            OR:      o_c = i_a | i_b;
            XOR:     o_c = i_a ^ i_b;
            SLT:     o_c = (signed'(i_a) < signed'(i_b)) ? 32'd1 : 32'd0;
            SLTU:    o_c = (i_a < i_b) ? 32'd1 : 32'd0;
            // Only use the lowest 5 bits.
            SLL:     o_c = i_a << i_b[4:0];
            SRL:     o_c = i_a >> i_b[4:0];
            SRA:     o_c = unsigned'(signed'(i_a) >>> i_b[4:0]);
            default: o_c = '0;
        endcase
    end

endmodule

`default_nettype wire
