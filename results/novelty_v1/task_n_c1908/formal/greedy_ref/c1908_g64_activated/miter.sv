module miter(input [32:0] data_i, output mismatch);
  (* keep *) wire [24:0] a, b;
  c1908_orig left(.data_i(data_i), .data_o(a));
  c1908_g64_top right(.data_i(data_i), .data_o(b));
  assign mismatch = |(a ^ b);
endmodule
