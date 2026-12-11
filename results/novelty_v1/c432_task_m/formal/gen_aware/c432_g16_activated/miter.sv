module miter(input [35:0] data_i, output mismatch);
  (* keep *) wire [6:0] a, b;
  c432_orig left(.data_i(data_i), .data_o(a));
  c432_g16_top right(.data_i(data_i), .data_o(b));
  assign mismatch = |(a ^ b);
endmodule
