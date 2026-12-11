`timescale 1ns/1ps
module idkll_locked(input wire A, B, K1, K2, output wire Y);
    assign Y = (~K1 & B) | (K1 & ~A & ~B) | (K2 & ~B);
endmodule

