`timescale 1ns/1ps
// "Activated chip": locked c17 + key memory. Keys never appear at the pins.
module c17_gatelock_top #(
    parameter logic [15:0] INIT = 16'hFC30
) (
    input  logic n1, n2, n3, n6, n7,
    output logic n22, n23
);
    logic k10_1, k10_2, k16_1, k16_2;

    key_mem #(.INIT(INIT)) u_mem (
        .n1(n1), .n2(n2),
        .k10_1(k10_1), .k10_2(k10_2), .k16_1(k16_1), .k16_2(k16_2)
    );

    c17_locked u_c17 (
        .n1(n1), .n2(n2), .n3(n3), .n6(n6), .n7(n7),
        .k10_1(k10_1), .k10_2(k10_2), .k16_1(k16_1), .k16_2(k16_2),
        .n22(n22), .n23(n23)
    );
endmodule
