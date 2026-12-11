module c880_g8_open_registered(input wire clk, input wire [59:0] data_i, input wire [15:0] key_i, output reg [25:0] data_o);
    reg [59:0] launch_q;
    wire [25:0] result;
    reg [15:0] key_q;
    c880_g8_open core(.data_i(launch_q), .key_i(key_q), .data_o(result));
    always @(posedge clk) begin
        launch_q <= data_i;
        key_q <= key_i;
        data_o <= result;
    end
endmodule
