`timescale 1ns/1ps

module locked_or (
    input  logic A,
    input  logic B,
    input  logic K1,
    input  logic K2,
    output logic Y3
);

    // GateLock Locked OR
    // Y3 = K2.B' + K2.A + K1'.A'.B

    assign Y3 = (K2 & ~B) |
                (K2 & A)  |
                (~K1 & ~A & B);

endmodule