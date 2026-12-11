module c1908_g64_open_registered(input wire clk, input wire [32:0] data_i, input wire [127:0] key_i, output reg [24:0] data_o);
    reg [32:0] launch_q;
    wire [24:0] result;
    reg [127:0] key_q;
    c1908_g64_open core(.data_i(launch_q), .key_i(key_q), .data_o(result));
    always @(posedge clk) begin
        launch_q <= data_i;
        key_q <= key_i;
        data_o <= result;
    end
endmodule
