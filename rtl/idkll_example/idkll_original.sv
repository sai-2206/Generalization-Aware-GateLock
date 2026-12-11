module idkll_original(input wire A, B, output wire Y);
    assign Y = (A | B) & ~(A & B);
endmodule

