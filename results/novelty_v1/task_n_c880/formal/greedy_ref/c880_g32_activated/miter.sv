module miter(input [59:0] data_i, output mismatch);
  (* keep *) wire [25:0] a, b;
  c880_orig left(.data_i(data_i), .data_o(a));
  c880_g32_top right(.data_i(data_i), .data_o(b));
  assign mismatch = |(a ^ b);
endmodule
