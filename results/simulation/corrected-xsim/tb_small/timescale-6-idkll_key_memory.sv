`timescale 1ns/1ps
module idkll_key_memory(input wire A, B, output wire K1, K2);
    localparam [7:0] FIGURE_2_LUT = 8'b11110000;
    assign {K1,K2} = FIGURE_2_LUT[2*{A,B} +: 2];
endmodule

