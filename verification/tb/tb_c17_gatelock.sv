`timescale 1ns/1ps
module tb_c17_gatelock;
    reg [4:0] x;
    reg [3:0] key_value;
    wire [1:0] golden, active, swapped, opened;
    integer match_count, bad_vectors;
    c17_orig original(.n1(x[4]), .n2(x[3]), .n3(x[2]), .n6(x[1]), .n7(x[0]),
                      .n22(golden[1]), .n23(golden[0]));
    c17_gatelock_top correct(.n1(x[4]), .n2(x[3]), .n3(x[2]), .n6(x[1]), .n7(x[0]),
                            .n22(active[1]), .n23(active[0]));
    c17_gatelock_top #(.INIT(16'h03cf)) wrong(.n1(x[4]), .n2(x[3]), .n3(x[2]), .n6(x[1]), .n7(x[0]),
                            .n22(swapped[1]), .n23(swapped[0]));
    c17_locked locked(.n1(x[4]), .n2(x[3]), .n3(x[2]), .n6(x[1]), .n7(x[0]),
                      .k10_1(key_value[3]), .k10_2(key_value[2]), .k16_1(key_value[1]),
                      .k16_2(key_value[0]), .n22(opened[1]), .n23(opened[0]));

    function automatic [1:0] ref_outputs(input [4:0] v);
        reg g10, g11, g16, g19;
        begin
            g10=!(v[4] && v[2]); g11=!(v[2] && v[1]);
            g16=!(v[3] && g11); g19=!(g11 && v[0]);
            ref_outputs={!(g10 && g16), !(g16 && g19)};
        end
    endfunction

    initial begin
        $dumpfile("c17.vcd"); $dumpvars(2,tb_c17_gatelock);
        bad_vectors=0;
        for (integer k=0; k<16; k=k+1) begin
            key_value=k[3:0]; match_count=0;
            for (integer d=0; d<32; d=d+1) begin
                x=d[4:0]; #1;
                if (golden !== ref_outputs(x) || active !== golden) $fatal(1,"C17 equivalence failure for %b",x);
                if ((^opened === 1'bx) || (^swapped === 1'bx)) $fatal(1,"C17 has X/Z");
                if (opened === golden) match_count=match_count+1;
                if (k==0 && swapped !== golden) bad_vectors=bad_vectors+1;
                if (k==0) $display("C17_INPUT,%b,%b,%b,%b",x,golden,active,swapped);
            end
            $display("C17_FIXED,%b,%0d,32",key_value,match_count);
            if (match_count==32) $fatal(1,"Unexpected fixed key with matching truth table");
        end
        $display("C17_BAD,%0d,32",bad_vectors);
        $display("PASS tb_c17_gatelock");
        $finish;
    end
endmodule

