module c432_g64_top_registered(input wire clk, input wire [35:0] data_i, output reg [6:0] data_o);
    reg [35:0] launch_q;
    wire [6:0] result;
    c432_g64_top core(.data_i(launch_q), .data_o(result));
    always @(posedge clk) begin
        launch_q <= data_i;
        data_o <= result;
    end
endmodule
