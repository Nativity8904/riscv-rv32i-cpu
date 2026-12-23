`timescale 1ns / 1ps
`default_nettype none

module imm_gen #(
    parameter int INST_WIDTH = rv32_pkg::INST_WIDTH,
    parameter int DATA_WIDTH = rv32_pkg::DATA_WIDTH
) (
    input  logic [INST_WIDTH-1:0] i_inst,
    output logic [DATA_WIDTH-1:0] o_imm
);
    import rv32_pkg::LUI, rv32_pkg::AUIPC, rv32_pkg::JAL, rv32_pkg::BRANCH;
    import rv32_pkg::STORE, rv32_pkg::JALR, rv32_pkg::LOAD, rv32_pkg::ALUI;

    always_comb begin
        unique case (i_inst[6:0])
            LUI, AUIPC: o_imm = {i_inst[31:12], 12'b0};
            JAL: begin
                o_imm = {{12{i_inst[31]}}, i_inst[19:12], i_inst[20], i_inst[30:21], 1'b0};
            end
            BRANCH: begin
                o_imm = {{20{i_inst[31]}}, i_inst[7], i_inst[30:25], i_inst[11:8], 1'b0};
            end
            STORE: o_imm = {{20{i_inst[31]}}, i_inst[31:25], i_inst[11:7]};
            JALR, LOAD, ALUI: begin
                o_imm = {{20{i_inst[31]}}, i_inst[31:20]};
            end
            default: o_imm = '0;
        endcase
    end
endmodule

`default_nettype wire
