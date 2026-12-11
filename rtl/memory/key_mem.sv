`timescale 1ns/1ps
// Key memory (LUT) for locked c17, modelled as a 4-row table addressed by {n1,n2}
// (paper Fig. 2(a): LUT + mux; here the "tamper-proof" programming is the INIT parameter).
//   row  {n1,n2} -> {k10_1,k10_2,k16_1,k16_2}
//   INIT[4*row +: 4]
// Correct programming (INIT = 16'hFC30):
//   00 -> 0000   (G10 key 00 valid for n1=0 ; G16 key 00 valid for n2=0)
//   01 -> 0011   (G10 key 00               ; G16 key 11 valid for n2=1)
//   10 -> 1100   (G10 key 11 valid for n1=1; G16 key 00)
//   11 -> 1111
module key_mem #(
    parameter logic [15:0] INIT = 16'hFC30
) (
    input  logic       n1, n2,
    output logic       k10_1, k10_2, k16_1, k16_2
);
    logic [3:0] row;
    assign row = INIT[{n1, n2} * 4 +: 4];
    assign {k10_1, k10_2, k16_1, k16_2} = row;
endmodule
