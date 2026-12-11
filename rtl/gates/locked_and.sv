`timescale 1ns/1ps
module locked_and (
    input  logic A,
    input  logic B,
    input  logic K1,
    input  logic K2,
    output logic Y1
);

    // GateLock Locked AND
    //
    // Y1 = K2*A' + K2*B + K1'*A*B'
    
    assign Y1 = (K2 & ~A) |
                (K2 & B)  |
                (~K1 & A & ~B);

endmodule