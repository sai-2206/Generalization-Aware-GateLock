`timescale 1ns/1ps
module tb_smoke;
    reg a, b;
    wire mismatch;
    equal dut(a, b, mismatch);
    initial begin
        for (integer i = 0; i < 4; i = i + 1) begin
            {a,b} = i[1:0];
            #1;
            if (mismatch !== 1'b0) $fatal(1, "Smoke truth table mismatch");
        end
        $display("ICARUS PASS");
        $finish;
    end
endmodule

