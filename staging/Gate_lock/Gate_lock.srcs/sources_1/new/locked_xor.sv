`timescale 1ns/1ps
module locked_xor (
    input  logic K1,
    input  logic K2,
    input  logic A,
    input  logic B,
    output logic Y5
);

    // GateLock deterministic locked XOR
    //
    // Y5 = K1'B + K2B' + K1A'B'

    assign Y5 = (~K1 & B) |
                ( K2 & ~B) |
                ( K1 & ~A & ~B);

endmodule