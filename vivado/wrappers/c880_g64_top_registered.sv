module c880_g64_top_registered(input wire clk, input wire [59:0] data_i, output reg [25:0] data_o);
    reg [59:0] launch_q;
    wire [25:0] result;
    c880_g64_top core(.data_i(launch_q), .data_o(result));
    always @(posedge clk) begin
        launch_q <= data_i;
        data_o <= result;
    end
endmodule
