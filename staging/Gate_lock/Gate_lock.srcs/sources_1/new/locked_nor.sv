`timescale 1ns / 1ps

module locked_nor (
    input  logic A,
    input  logic B,
    input  logic K1,
    input  logic K2,
    output logic Y4
);

    // GateLock Locked NOR
    // Paper-based Boolean equation:
    // Y4 = K1' A + K1' B' + K2 A' B

    assign Y4 = (~K1 & A) |
                (~K1 & ~B) |
                (K2 & ~A & B);

endmodule