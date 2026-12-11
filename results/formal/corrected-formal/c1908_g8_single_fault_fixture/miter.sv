module single_0(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g8_top #(.INITS(32'hccccccc3)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g8_activity_fixture fixture_dut(.data_i(data_i), .init_i(32'hccccccc3), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_1(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g8_top #(.INITS(32'hcccccc3c)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g8_activity_fixture fixture_dut(.data_i(data_i), .init_i(32'hcccccc3c), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_2(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g8_top #(.INITS(32'hccccc3cc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g8_activity_fixture fixture_dut(.data_i(data_i), .init_i(32'hccccc3cc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_3(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g8_top #(.INITS(32'hcccc3ccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g8_activity_fixture fixture_dut(.data_i(data_i), .init_i(32'hcccc3ccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_4(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g8_top #(.INITS(32'hccc3cccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g8_activity_fixture fixture_dut(.data_i(data_i), .init_i(32'hccc3cccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_5(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g8_top #(.INITS(32'hcc3ccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g8_activity_fixture fixture_dut(.data_i(data_i), .init_i(32'hcc3ccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_6(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g8_top #(.INITS(32'hc3cccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g8_activity_fixture fixture_dut(.data_i(data_i), .init_i(32'hc3cccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_7(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g8_top #(.INITS(32'h3ccccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g8_activity_fixture fixture_dut(.data_i(data_i), .init_i(32'h3ccccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module miter(input [32:0] data_i, output mismatch);
(* keep *) wire [7:0] fails;
single_0 c0(data_i, fails[0]);
single_1 c1(data_i, fails[1]);
single_2 c2(data_i, fails[2]);
single_3 c3(data_i, fails[3]);
single_4 c4(data_i, fails[4]);
single_5 c5(data_i, fails[5]);
single_6 c6(data_i, fails[6]);
single_7 c7(data_i, fails[7]);
assign mismatch = |fails;
endmodule
