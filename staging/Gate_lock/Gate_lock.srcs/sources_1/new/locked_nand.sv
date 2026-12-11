`timescale 1ns/1ps

module locked_nand (
    input  logic A,
    input  logic B,
    input  logic K1,
    input  logic K2,
    output logic Y2
);

    // GateLock Locked NAND
    //
    // Y2 = K1' A' + K1' B + K2 A B'

    assign Y2 = (~K1 & ~A) |
                (~K1 & B)  |
                (K2 & A & ~B);

endmodule