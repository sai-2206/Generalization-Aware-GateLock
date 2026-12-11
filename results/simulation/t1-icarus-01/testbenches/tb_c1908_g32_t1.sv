`timescale 1ns/1ps
module tb_c1908_g32_t1;
    reg [33-1:0] data_i, vectors [0:20000-1];
    wire [25-1:0] ref_o, act_o;
    string vectors_path;
    c1908_orig golden(.data_i(data_i), .data_o(ref_o));
    c1908_g32_top activated(.data_i(data_i), .data_o(act_o));
    initial begin
        if (!$value$plusargs("vectors=%s", vectors_path)) $fatal(1, "Missing vectors plusarg");
        $readmemb(vectors_path, vectors);
        for (integer i=0; i<20000; i=i+1) begin
            data_i = vectors[i];
            #1;
            if ((^data_i === 1'bx) || (^ref_o === 1'bx) || (^act_o === 1'bx))
                $fatal(1,"Invalid or unresolved data at %0d",i);
            if (ref_o !== act_o) $fatal(1,"Activation mismatch at %0d (%b): %b vs %b",i,data_i,ref_o,act_o);
        end
        $display("METRIC,T1,good,0,0,%0d,%0d",20000,20000*25);
        $display("PASS tb_c1908_g32_t1");
        $finish;
    end
endmodule

