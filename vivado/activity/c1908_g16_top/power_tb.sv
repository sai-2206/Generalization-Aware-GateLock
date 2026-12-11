`timescale 1ns/1ps
module power_tb;
  reg [32:0] data, vectors [0:19999];
  wire [24:0] response;
  string vector_path;
  c1908_g16_top dut(.data_i(data), .data_o(response));
  initial begin
    if (!$value$plusargs("vectors=%s", vector_path))
      vector_path = "generated/c1908/vectors.mem";
    $readmemb(vector_path, vectors);
    for (integer i=0; i<20000; i=i+1) begin
      data = vectors[i];
      #10;
      if (^response === 1'bx) $fatal(1, "Unresolved response");
    end
    $display("PASS power_tb");
    $finish;
  end
endmodule
