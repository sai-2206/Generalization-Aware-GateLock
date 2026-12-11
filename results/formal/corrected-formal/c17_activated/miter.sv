module miter(input [4:0] data_i, output mismatch);
(* keep *) wire [1:0] a,b;
c17_orig left(.n1(data_i[4]),.n2(data_i[3]),.n3(data_i[2]),.n6(data_i[1]),.n7(data_i[0]),.n22(a[1]),.n23(a[0]));
c17_gatelock_top right(.n1(data_i[4]),.n2(data_i[3]),.n3(data_i[2]),.n6(data_i[1]),.n7(data_i[0]),.n22(b[1]),.n23(b[0]));
assign mismatch = |(a ^ b);
endmodule
