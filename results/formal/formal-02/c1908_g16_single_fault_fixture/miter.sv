module single_0(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hccccccccccccccc3)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hccccccccccccccc3), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_1(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hcccccccccccccc3c)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hcccccccccccccc3c), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_2(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hccccccccccccc3cc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hccccccccccccc3cc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_3(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hcccccccccccc3ccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hcccccccccccc3ccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_4(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hccccccccccc3cccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hccccccccccc3cccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_5(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hcccccccccc3ccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hcccccccccc3ccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_6(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hccccccccc3cccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hccccccccc3cccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_7(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hcccccccc3ccccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hcccccccc3ccccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_8(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hccccccc3cccccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hccccccc3cccccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_9(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hcccccc3ccccccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hcccccc3ccccccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_10(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hccccc3cccccccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hccccc3cccccccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_11(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hcccc3ccccccccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hcccc3ccccccccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_12(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hccc3cccccccccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hccc3cccccccccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_13(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hcc3ccccccccccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hcc3ccccccccccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_14(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'hc3cccccccccccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'hc3cccccccccccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module single_15(input [32:0] data_i, output mismatch);
(* keep *) wire [24:0] a,b;
c1908_g16_top #(.INITS(64'h3ccccccccccccccc)) reference_dut(.data_i(data_i), .data_o(a));
c1908_g16_activity_fixture fixture_dut(.data_i(data_i), .init_i(64'h3ccccccccccccccc), .data_o(b));
assign mismatch = |(a ^ b);
endmodule
module miter(input [32:0] data_i, output mismatch);
(* keep *) wire [15:0] fails;
single_0 c0(data_i, fails[0]);
single_1 c1(data_i, fails[1]);
single_2 c2(data_i, fails[2]);
single_3 c3(data_i, fails[3]);
single_4 c4(data_i, fails[4]);
single_5 c5(data_i, fails[5]);
single_6 c6(data_i, fails[6]);
single_7 c7(data_i, fails[7]);
single_8 c8(data_i, fails[8]);
single_9 c9(data_i, fails[9]);
single_10 c10(data_i, fails[10]);
single_11 c11(data_i, fails[11]);
single_12 c12(data_i, fails[12]);
single_13 c13(data_i, fails[13]);
single_14 c14(data_i, fails[14]);
single_15 c15(data_i, fails[15]);
assign mismatch = |fails;
endmodule
