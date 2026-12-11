`timescale 1ns/1ps
// c17 with GateLock locked NANDs replacing G10 and G16.
// Key pins are exposed as ports (this is the netlist an attacker / SAT tool sees).
//   G10 = locked_nand(A=n1, B=n3 )  keys k10_1,k10_2
//   G16 = locked_nand(A=n2, B=g11)  keys k16_1,k16_2
// Uses the project's existing locked_nand.sv (port Y2).
module c17_locked (
    input  logic n1, n2, n3, n6, n7,
    input  logic k10_1, k10_2,
    input  logic k16_1, k16_2,
    output logic n22, n23
);
    logic g10, g11, g16, g19;

    locked_nand u_g10 (.A(n1), .B(n3),  .K1(k10_1), .K2(k10_2), .Y2(g10));   // was NAND(n1,n3)
    assign g11 = ~(n3 & n6);
    locked_nand u_g16 (.A(n2), .B(g11), .K1(k16_1), .K2(k16_2), .Y2(g16));   // was NAND(n2,g11)
    assign g19 = ~(g11 & n7);
    assign n22 = ~(g10 & g16);
    assign n23 = ~(g16 & g19);
endmodule
