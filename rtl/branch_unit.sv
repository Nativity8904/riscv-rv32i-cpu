`timescale 1ns / 1ps
`default_nettype none

module branch_unit #(
    parameter int DATA_WIDTH = rv32_pkg::DATA_WIDTH
) (
    input logic i_branch_enable,
    input rv32_pkg::op_branch_t i_op_branch,
    input logic [DATA_WIDTH - 1:0] i_a,
    input logic [DATA_WIDTH - 1:0] i_b,
    output logic o_take
);

    import rv32_pkg::BEQ, rv32_pkg::BNE;
    import rv32_pkg::BLT, rv32_pkg::BGE, rv32_pkg::BLTU, rv32_pkg::BGEU;

    always_comb begin
        if (i_branch_enable) begin
            unique case (i_op_branch)
                BEQ: o_take = (i_a == i_b);
                BNE: o_take = (i_a != i_b);
                BLT: o_take = (signed'(i_a) < signed'(i_b));
                BGE: o_take = (signed'(i_a) >= signed'(i_b));
                BLTU: o_take = (i_a < i_b);
                BGEU: o_take = (i_a >= i_b);
                default: o_take = 1'b0;
            endcase
        end else begin
            o_take = 1'b0;
        end
    end

endmodule

`default_nettype wire
