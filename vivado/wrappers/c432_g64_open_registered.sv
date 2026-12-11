module c432_g64_open_registered(input wire clk, input wire [35:0] data_i, input wire [127:0] key_i, output reg [6:0] data_o);
    reg [35:0] launch_q;
    wire [6:0] result;
    reg [127:0] key_q;
    c432_g64_open core(.data_i(launch_q), .key_i(key_q), .data_o(result));
    always @(posedge clk) begin
        launch_q <= data_i;
        key_q <= key_i;
        data_o <= result;
    end
endmodule
