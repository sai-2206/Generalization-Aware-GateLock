`timescale 1ns/1ps
module tb_c1908_g64;
    localparam G = 64, PI = 33, PO = 25, N = 20000;
    localparam [4*G-1:0] GOOD = {G{4'hc}}, BAD = {G{4'h3}};
    reg [PI-1:0] x, vectors [0:N-1];
    reg [2*G-1:0] key_value;
    reg [4*G-1:0] inits;
    wire [PO-1:0] golden, good, bad, fault, opened;
    string vector_path, wave_path;
    integer vc [0:G+5], bc [0:G+5];
    c1908_orig original(.data_i(x), .data_o(golden));
    c1908_g64_top correct(.data_i(x), .data_o(good));
    c1908_g64_top #(.INITS(BAD)) swapped(.data_i(x), .data_o(bad));
    c1908_g64_activity_fixture test_fault(.data_i(x), .init_i(inits), .data_o(fault));
    c1908_g64_open free_key(.data_i(x), .key_i(key_value), .data_o(opened));

    task tally(input integer index, input [PO-1:0] actual);
        reg [PO-1:0] diff;
        begin
            if ((^actual === 1'bx) || (^golden === 1'bx))
                $fatal(1, "X/Z for test %0d data %b", index, x);
            diff = actual ^ golden;
            if (actual !== golden) vc[index] = vc[index] + 1;
            for (integer b = 0; b < PO; b = b+1) bc[index] = bc[index] + diff[b];
        end
    endtask

    function automatic [2*G-1:0] pattern(input integer p);
        case (p)
            0: pattern = '0;
            1: pattern = '1;
            2: pattern = 128'h55555555555555555555555555555555;
            3: pattern = 128'h9fddac8bf5132c0e3b8f5580bfe8e08b;
        endcase
    endfunction

    initial begin
        if (!$value$plusargs("vectors=%s", vector_path)) vector_path = "generated/c1908/vectors.mem";
        $readmemb(vector_path, vectors);
        for (integer j = 0; j < G+6; j = j+1) begin vc[j]=0; bc[j]=0; end
        if ($value$plusargs("wave=%s", wave_path)) begin
            $dumpfile(wave_path);
            $dumpvars(1, tb_c1908_g64);
        end
        key_value = '0;
        inits = GOOD;
        for (integer i = 0; i < N; i = i+1) begin
            x = vectors[i];
            if (^x === 1'bx) $fatal(1, "Missing or invalid vector %0d", i);
            #1;
            tally(0, good);
            if (good !== golden) $fatal(1, "T1 data %b expected %b actual %b", x, golden, good);
            tally(1, bad);
            if (i == 15 && wave_path != "") $dumpoff;
        end
        for (integer j = 0; j < G+4; j = j+1) begin
            inits = GOOD;
            if (j < G) inits[4*j +: 4] = 4'h3;
            else key_value = pattern(j-G);
            for (integer i = 0; i < N; i = i+1) begin
                x = vectors[i];
                #1;
                if (j < G) tally(j+2, fault);
                else tally(j+2, opened);
            end
        end
        $display("METRIC,T1,good,%0d,%0d,%0d,%0d", vc[0], bc[0], N, N*PO);
        $display("METRIC,T2,all_bad,%0d,%0d,%0d,%0d", vc[1], bc[1], N, N*PO);
        for (integer j = 0; j < G; j = j+1)
            $display("METRIC,T3,%0d,%0d,%0d,%0d,%0d", j, vc[j+2], bc[j+2], N, N*PO);
        for (integer j = 0; j < 4; j = j+1)
            $display("METRIC,T4,%b,%0d,%0d,%0d,%0d", pattern(j), vc[G+2+j], bc[G+2+j], N, N*PO);
        $display("PASS tb_c1908_g64");
        $finish;
    end
endmodule

