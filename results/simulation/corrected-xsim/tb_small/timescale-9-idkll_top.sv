`timescale 1ns/1ps
module idkll_top(input wire A, B, output wire Y);
    wire K1, K2;
    idkll_key_memory mem(.A(A), .B(B), .K1(K1), .K2(K2));
    idkll_locked core(.A(A), .B(B), .K1(K1), .K2(K2), .Y(Y));
endmodule

