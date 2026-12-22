# Task 02 - Write Verilog (VLSI Design Internship)
All data is synthetic (fictional practice case). No credentials or personal data.

## Files (repository root)
- practice-data.csv, data-dictionary.csv - original inputs (unchanged)
- working-copy.csv - separate working copy of the input
- logic_module.v - DELIVERABLE: synthesizable Verilog source
- tb_logic_module.v - self-checking testbench (16 practice vectors + T01-T03)
- validate_model.py - Python reference model used to cross-check the data and fill the validation file
- validation_results.csv - 3 validation cases (expected, observed, pass/fail, evidence)
- test_log.txt - log from validate_model.py

## Workflow (original -> output)
Task 01 truth table -> logic_module.v -> tb_logic_module.v (simulation) / validate_model.py (cross-check) -> validation_results.csv + test_log.txt

## Design
output_y = (~reset) & enable & input_a & input_b   (taken from the Task 01 truth table)
Pure combinational `assign`, no latches, no clock, so it is synthesizable.

## Assumptions
- Combinational design; if a register is added later, use one clock, rising-edge sampling.
- reset is active-high and has priority over enable.
- All ports are 1 bit; valid values are 0 or 1. Missing (x/z) or out-of-range values are never silently replaced.

## How to run the simulation
With Icarus Verilog: `iverilog -o sim logic_module.v tb_logic_module.v && vvp sim`
Or paste both .v files into EDA Playground (Icarus Verilog). Expected output: "Truth table: 16 cases, 0 errors", T01 PASS, T02 PASS (output x), T03 PASS.
Python cross-check: `python3 validate_model.py`

## Validation
| ID | Case | Expected | Observed (reference model) |
|---|---|---|---|
| T01 | Normal (0,1,1,1) | 1 | 1 |
| T02 | input_b = x (missing) | x (not silently 0/1) | x |
| T03 | input_a = 2 (violates 0/1) | rejected | rejected |

## Limitations
- The observed values in validation_results.csv come from the Python reference model of the same equation. No Verilog simulator was available when this was prepared, so tb_logic_module.v has not been run here. Run it (see above) and add the simulator log as extra evidence.
- No timing or synthesis report is included.
- Out-of-range values (T03) cannot exist on a 1-bit port; the testbench checks and rejects them before driving the module.
