`timescale 1ns/1ps
module equal(input a, b, output mismatch);
    assign mismatch = (a ^ b) ^ ((a | b) & ~(a & b));
endmodule

module unequal(input a, b, output mismatch);
    assign mismatch = (a ^ b) ^ (a | b);
endmodule

