`timescale 1ns/1ps
// ISCAS-85 c17 : original (unlocked) reference circuit, 5 inputs, 2 outputs, 6 NAND2 gates
module c17_orig (
    input  logic n1, n2, n3, n6, n7,
    output logic n22, n23
);
    logic g10, g11, g16, g19;
    assign g10 = ~(n1  & n3);
    assign g11 = ~(n3  & n6);
    assign g16 = ~(n2  & g11);
    assign g19 = ~(g11 & n7);
    assign n22 = ~(g10 & g16);
    assign n23 = ~(g16 & g19);
endmodule
