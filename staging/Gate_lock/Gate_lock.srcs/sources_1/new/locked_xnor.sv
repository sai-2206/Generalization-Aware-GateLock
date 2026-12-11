`timescale 1ns / 1ps

module locked_xnor (
    input  logic A,
    input  logic B,
    input  logic K1,
    input  logic K2,
    output logic Y6
);

    // GateLock Locked XNOR
    //
    // Y6 = K1'B' + K2B + K2'AB'
    //
    // Valid key mappings:
    // KS1 = 00 for XS1 = {00,01}
    // KS2 = 11 for XS2 = {10,11}

    assign Y6 = ((~K1) & (~B)) |
                (K2 & B) |
                ((~K2) & A & (~B));

endmodule