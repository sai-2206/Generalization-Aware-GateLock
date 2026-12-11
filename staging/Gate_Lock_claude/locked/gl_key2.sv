`timescale 1ns/1ps
// gl_key2 : 2-row key memory (LUT) of one locked gate, addressed by the gate's A input.
//   INIT[1:0] = key for a=0 , INIT[3:2] = key for a=1 ; each entry = {K1,K2}
//   correct programming: INIT = 4'b1100 (a=0 -> 00, a=1 -> 11)
module gl_key2 #(parameter [3:0] INIT = 4'b1100) (
    input  wire a,
    output wire k1,
    output wire k2
);
    wire [1:0] row = a ? INIT[3:2] : INIT[1:0];
    assign k1 = row[1];
    assign k2 = row[0];
endmodule
