`timescale 1ns / 1ps

package rv32_pkg;
    // REMOVE LATER
    /* verilator lint_off UNUSEDPARAM */
    localparam int PC_WIDTH    = 32;
    localparam int MEM_DEPTH   = 256;  //! Size of the memory word array.
    localparam int REG_COUNT   = 32;
    localparam int DATA_WIDTH  = 32;
    localparam int INSTR_WIDTH = 32;
    /* verilator lint_on UNUSEDPARAM */

    typedef enum logic [6:0] {
        LUI    = 7'b0110111,  // Load Upper Immediate - U-Type
        AUIPC  = 7'b0010111,  // Add Upper Immediate to PC - U-Type
        JAL    = 7'b1101111,  // Jump and Link - J-Type 
        BRANCH = 7'b1100011,  // Branch Instructions (BEQ, BNE, BLT, etc.)- B-Type
        STORE  = 7'b0100011,  // Store Instructions (SB, SH, SW) - S-Type
        ALU    = 7'b0110011,  // ALU Instructions (ADD, SUB, AND, OR, XOR, etc.) - R-Type
        JALR   = 7'b1100111,  // Jump and Link Register - I-Type
        LOAD   = 7'b0000011,  // Load Instructions (LB, LH, LW, LBU, LHU) - I-Type
        ALUI   = 7'b0010011   // ALU Immediate Instructions (ADDI, ANDI, ORI, XORI, etc.) - I-Type
    } op_t;

    typedef enum logic [5:0] {
        ADD  = 6'b011001,
        SUB  = 6'b011011,
        AND  = 6'b011101,
        OR   = 6'b011111,
        XOR  = 6'b100001,
        SLT  = 6'b100011,
        SLTU = 6'b100101,
        SLL  = 6'b100111,
        SRL  = 6'b101001,
        SRA  = 6'b101011
    } op_alu_t;

    typedef enum logic [2:0] {
        BEQ  = 3'b000,  // Branch Equal
        BNE  = 3'b001,  // Branch Not Equal
        BLT  = 3'b100,  // Branch Less Than
        BGE  = 3'b101,  // Branch Greater Than Or Equal
        BLTU = 3'b110,  // Branch Less Than Unsigned
        BGEU = 3'b111   // Branch Greater Than Or Equal Unsigned
    } op_branch_t;

endpackage
