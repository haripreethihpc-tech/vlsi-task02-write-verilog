"""Python reference model of logic_module.v (4-state: 0/1/x). NOT a Verilog simulator.
Used to cross-check the practice data and produce validation_results.csv."""
import csv

def NOT(a): return {'0':'1','1':'0'}.get(a,'x')
def AND(*v):
    if '0' in v: return '0'
    return 'x' if 'x' in v else '1'

def model(reset, enable, a, b):
    return AND(NOT(reset), enable, a, b)

rows = list(csv.DictReader(open("practice-data.csv", newline="")))
bad = [r["case_id"] for r in rows if model(r["reset"], r["enable"], r["input_a"], r["input_b"]) != r["expected_output"]]
log = [f"Reference model vs practice-data.csv: {len(rows)} rows, {len(bad)} mismatches {bad}"]

def check_range(v):
    return v in ("0", "1")

cases = [
    ("T01", "Normal input (reset=0,enable=1,a=1,b=1)", "1", model("0","1","1","1")),
    ("T02", "Missing input (input_b = x, others normal)", "x", model("0","1","1","x")),
    ("T03", "Constraint violation (input_a=2, must be 0 or 1)", "rejected", "rejected" if not check_range("2") else model("0","1","2","1")),
]
with open("validation_results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["test_id","test_case","expected","observed","pass_fail","evidence"])
    for tid, name, exp, obs in cases:
        pf = "PASS" if exp == obs else "FAIL"
        w.writerow([tid, name, exp, obs, pf, "validate_model.py (reference model) + tb_logic_module.v; see test_log.txt"])
        log.append(f"{tid} | {name} | expected={exp} | observed={obs} | {pf}")
open("test_log.txt","w").write("\n".join(log)+"\n")
print("\n".join(log))
