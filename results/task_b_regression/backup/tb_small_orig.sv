`timescale 1ns/1ps
module tb_small;
    reg [1:0] ab, key_value;
    wire [5:0] gate_y;
    wire id_y, gold, active;
    wire [3:0] combined;
    wire [31:0] distributed;
    reg [5:0] expected [0:15];
    reg [5:0] plain [0:3];
    integer ok [0:3][0:5];
    reg [3:0] survivors;
    integer dip;
    locked_and ga(.A(ab[1]), .B(ab[0]), .K1(key_value[1]), .K2(key_value[0]), .Y1(gate_y[5]));
    locked_nand gb(.A(ab[1]), .B(ab[0]), .K1(key_value[1]), .K2(key_value[0]), .Y2(gate_y[4]));
    locked_or gc(.A(ab[1]), .B(ab[0]), .K1(key_value[1]), .K2(key_value[0]), .Y3(gate_y[3]));
    locked_nor gd(.A(ab[1]), .B(ab[0]), .K1(key_value[1]), .K2(key_value[0]), .Y4(gate_y[2]));
    locked_xor ge(.A(ab[1]), .B(ab[0]), .K1(key_value[1]), .K2(key_value[0]), .Y5(gate_y[1]));
    locked_xnor gf(.A(ab[1]), .B(ab[0]), .K1(key_value[1]), .K2(key_value[0]), .Y6(gate_y[0]));
    idkll_original original(.A(ab[1]), .B(ab[0]), .Y(gold));
    idkll_locked locked(.A(ab[1]), .B(ab[0]), .K1(key_value[1]), .K2(key_value[0]), .Y(id_y));
    idkll_top activated(.A(ab[1]), .B(ab[0]), .Y(active));
    key_mem c17_mem(.n1(ab[1]), .n2(ab[0]), .k10_1(combined[3]), .k10_2(combined[2]),
                    .k16_1(combined[1]), .k16_2(combined[0]));
    for (genvar i=0; i<16; i=i+1) begin : memories
        gl_key2 #(.INIT(i[3:0])) lut(.a(ab[1]), .k1(distributed[2*i+1]), .k2(distributed[2*i]));
    end
    initial begin
        // Paper Table IV order is key then AB. Columns are AND, NAND, OR, NOR, XOR, XNOR.
        expected[0]=6'b010101; expected[1]=6'b011010; expected[2]=6'b100101; expected[3]=6'b010110;
        expected[4]=6'b111111; expected[5]=6'b111111; expected[6]=6'b111111; expected[7]=6'b111111;
        expected[8]=6'b000010; expected[9]=6'b000000; expected[10]=6'b000001; expected[11]=6'b000000;
        expected[12]=6'b101010; expected[13]=6'b100101; expected[14]=6'b011010; expected[15]=6'b101001;
        plain[0]=6'b010101; plain[1]=6'b011010; plain[2]=6'b011010; plain[3]=6'b101001;
        $dumpfile("small.vcd"); $dumpvars(2, tb_small);
        for (integer k=0; k<4; k=k+1) begin
            for (integer j=0; j<6; j=j+1) ok[k][j]=0;
            for (integer d=0; d<4; d=d+1) begin
                key_value=k[1:0]; ab=d[1:0]; #1;
                if (gate_y !== expected[k*4+d] || id_y !== expected[k*4+d][1])
                    $fatal(1,"Table II/IV mismatch key=%b AB=%b got %b / %b",key_value,ab,gate_y,id_y);
                if (gold !== plain[d][1] || active !== gold) $fatal(1,"IDKLL activation mismatch");
                if (k == (ab[1] ? 3 : 0) && gate_y !== plain[d]) $fatal(1,"Gate activation mismatch");
                for (integer j=0; j<6; j=j+1)
                    if (gate_y[5-j] === plain[d][5-j]) ok[k][j]=ok[k][j]+1;
                $display("TRUTH,%b,%b,%b,%b,%b",key_value,ab,gate_y,id_y,gold);
            end
            for (integer j=0; j<6; j=j+1) begin
                if (ok[k][j] == 4) $fatal(1,"Unexpected fixed truth table");
                $display("FIXED_GATE,%0d,%b,%0d",j,key_value,ok[k][j]);
            end
        end
        for (integer d=0; d<4; d=d+1) begin
            ab=d[1:0]; #1;
            if (combined !== {ab[1],ab[1],ab[0],ab[0]}) $fatal(1,"Combined row mismatch");
            $display("COMBINED,%b,%b",ab,combined);
        end
        for (integer a=0; a<2; a=a+1) begin
            ab={a[0],1'b0}; #1;
            for (integer j=0; j<16; j=j+1) begin
                if (distributed[2*j+:2] !== j[2*a+:2]) $fatal(1,"Distributed row mismatch");
                $display("DISTRIBUTED,%04b,%b,%b",j[3:0],ab[1],distributed[2*j+:2]);
            end
        end
        survivors=4'b1111;
        for (dip=1; dip<=3; dip=dip+1) begin
            for (integer k=0; k<4; k=k+1)
                if (expected[4*k+dip][1] != plain[dip][1]) survivors[k]=0;
            $display("TABLE_II,%02b,%04b",dip[1:0],survivors);
            if (survivors !== ((dip==1) ? 4'b0011 : (dip==2) ? 4'b0010 : 4'b0000))
                $fatal(1,"Table II elimination discrepancy");
        end
        $display("PASS tb_small");
        $finish;
    end
endmodule

