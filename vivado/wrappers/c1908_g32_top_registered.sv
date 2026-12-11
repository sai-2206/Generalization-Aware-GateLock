module c1908_g32_top_registered(input wire clk, input wire [32:0] data_i, output reg [24:0] data_o);
    reg [32:0] launch_q;
    wire [24:0] result;
    c1908_g32_top core(.data_i(launch_q), .data_o(result));
    always @(posedge clk) begin
        launch_q <= data_i;
        data_o <= result;
    end
endmodule
