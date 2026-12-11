module miter(input [32:0] data_i, output wire mismatch);
  wire [0:31] fails;
  genvar idx;
  generate
    for (idx = 0; idx < 32; idx = idx + 1) begin : fault_check
      localparam [127:0] INITS = ({32{4'b1100}} ^ ((128'hF) << (4 * idx)));
      wire [24:0] out_top;
      wire [24:0] out_fix;
      c1908_g32_top #(.INITS(INITS)) u_top (.data_i(data_i), .data_o(out_top));
      c1908_g32_activity_fixture u_fix (.data_i(data_i), .init_i(INITS), .data_o(out_fix));
      assign fails[idx] = |(out_top ^ out_fix);
    end
  endgenerate
  assign mismatch = |fails;
endmodule
