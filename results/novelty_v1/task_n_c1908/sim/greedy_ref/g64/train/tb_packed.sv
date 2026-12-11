`timescale 1ns/1ps
module c1908_g64_top;
    localparam G=64, PI=33, PO=25, N=10000, L=256, M=(N+L-1)/L;
    reg [L*PI-1:0] vectors [0:M-1], data;
    reg [2*G-1:0] fixed_key;
    reg [4*G-1:0] inits;
    reg use_fixed;
    wire [L*PO-1:0] original, actual;
    reg [L-1:0] valid, difference, any_difference;
    integer vector_errors, bit_errors;
    localparam [4*G-1:0] GOOD = {G{4'hc}}, BAD={G{4'h3}};
    lift_original ref_dut(.data_i(data), .data_o(original));
    lift_locked dut(.data_i(data), .data_o(actual), .fixed_i(fixed_key), .init_i(inits), .use_fixed(use_fixed));
    initial begin
        $readmemb("vectors.mem",vectors);
        for (integer scenario=0; scenario<G+6; scenario=scenario+1) begin
            use_fixed=scenario>=G+2;
            inits=GOOD;
            fixed_key='0;
            if (scenario==1) inits=BAD;
            if (scenario>=2 && scenario<G+2) inits[(scenario-2)*4 +: 4]=4'h3;
            case (scenario-G-2)
                0: fixed_key='0;
                1: fixed_key='1;
                2: fixed_key=128'h55555555555555555555555555555555;
                3: fixed_key=128'h9fddac8bf5132c0e3b8f5580bfe8e08b;
            endcase
            vector_errors=0;
            bit_errors=0;
            for (integer batch=0; batch<M; batch=batch+1) begin
                data=vectors[batch];
                valid='1;
                if (N-batch*L<L) valid=valid >> (L-(N-batch*L));
                #1;
                if ((^data===1'bx) || (^original===1'bx) || (^actual===1'bx))
                    $fatal(1,"X/Z at scenario %0d batch %0d",scenario,batch);
                any_difference='0;
                for (integer b=0; b<PO; b=b+1) begin
                    difference=(original[b*L +: L]^actual[b*L +: L]) & valid;
                    any_difference=any_difference | difference;
                    bit_errors=bit_errors+$countones(difference);
                end
                vector_errors=vector_errors+$countones(any_difference);
            end
            if (scenario==0) begin
                if (vector_errors!=0 || bit_errors!=0) $fatal(1,"T1 mismatch");
                $display("METRIC,T1,good,%0d,%0d,%0d,%0d",vector_errors,bit_errors,N,N*PO);
            end else if (scenario==1)
                $display("METRIC,T2,all_bad,%0d,%0d,%0d,%0d",vector_errors,bit_errors,N,N*PO);
            else if (scenario<G+2)
                $display("METRIC,T3,%0d,%0d,%0d,%0d,%0d",scenario-2,vector_errors,bit_errors,N,N*PO);
            else
                $display("METRIC,T4,%b,%0d,%0d,%0d,%0d",fixed_key,vector_errors,bit_errors,N,N*PO);
        end
        $display("PASS c1908_g64_top");
        $finish;
    end
endmodule

