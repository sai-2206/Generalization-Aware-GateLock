`timescale 1ns/1ps
module power_tb;
  reg [32:0] data, vectors [0:19999];
  wire [24:0] response;
  string vector_path;
  reg [127:0] key, keys [0:19999];
  string key_path;
  c1908_g64_open dut(.data_i(data), .data_o(response), .key_i(key));
  initial begin
    if (!$value$plusargs("vectors=%s", vector_path))
      vector_path = "generated/c1908/vectors.mem";
    $readmemb(vector_path, vectors);
    if (!$value$plusargs("keys=%s", key_path)) $fatal(1, "Missing keys plusarg");
    $readmemb(key_path, keys);
    for (integer i=0; i<20000; i=i+1) begin
      data = vectors[i];
      key = keys[i];
      #10;
      if (^response === 1'bx) $fatal(1, "Unresolved response");
    end
    $display("PASS power_tb");
    $finish;
  end
endmodule
