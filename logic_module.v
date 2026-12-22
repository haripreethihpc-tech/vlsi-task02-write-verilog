// Task 02 - Write Verilog. Synthetic practice case only.
// Implements the Task 01 truth table: output_y = (~reset) & enable & input_a & input_b
// Assumptions: combinational (no clock); reset is active-high and has priority over enable;
// all inputs are single-bit (0 or 1).
module logic_module (
    input  wire reset,     // active-high, overrides everything
    input  wire enable,
    input  wire input_a,
    input  wire input_b,
    output wire output_y
);
    assign output_y = (~reset) & enable & input_a & input_b;
endmodule
