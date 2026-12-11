`timescale 1ns/1ps
module idkll_original(input wire A, B, output wire Y);
    assign Y = (A | B) & ~(A & B);
endmodule

