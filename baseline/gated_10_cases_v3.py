import csv
import json
from pathlib import Path

import yaml
from langchain_openai import ChatOpenAI

from vendors import Checkov, YAMLTextOutputParser


# ============================================================
# EXPERIMENT CONFIGURATION
# ============================================================

MODEL_NAME = "gemini-flash"
LITELLM_BASE_URL = "http://127.0.0.1:4000/v1"
LITELLM_API_KEY = "sk-1234"

TEMPERATURE = 0.5
NUM_CASES = 10
RETRY = 1
PARSE_RETRY = 1

DATASET = "fetch_artifacthub/gathered/top_1000_split_files.json"

# Existing pre-remediation gate evidence
GATED_FINDINGS = Path("gated_findings.csv")

# Treatment output -- deliberately separate from baseline
OUTPUT_DIR = Path("gated_control_results_10_v3")
OUTPUT_DIR.mkdir(exist_ok=True)


# ============================================================
# LOAD DATASET
# ============================================================

with open(DATASET, "r") as f:
    testset = json.load(f)


# ============================================================
# LOAD GATE DECISIONS
# ============================================================

# Resource-level policy:
#
# If ANY finding belonging to a resource is DEFER,
# the entire resource is DEFER.
#
# Otherwise the resource is AUTO.
#
# This decision is based ONLY on pre-remediation evidence.

resource_gate = {}

with open(GATED_FINDINGS, "r", newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        case = int(row["case"].replace("case_", ""))
        resource_type = row["resource_type"]
        resource_name = row["resource_name"]
        gate = row["gate_decision"]

        key = (case, resource_type, resource_name)

        if key not in resource_gate:
            resource_gate[key] = "AUTO"

        if gate == "DEFER":
            resource_gate[key] = "DEFER"


# ============================================================
# INITIALIZE LLMSecConfig
# ============================================================

model = ChatOpenAI(
    model=MODEL_NAME,
    temperature=TEMPERATURE,
    base_url=LITELLM_BASE_URL,
    api_key=LITELLM_API_KEY,
)

sat = Checkov(mode="all")

completion_chain = sat.template | model
chain = completion_chain | YAMLTextOutputParser()


# ============================================================
# RUN TREATMENT EXPERIMENT
# ============================================================

results = []

for case_number, item in enumerate(testset[:NUM_CASES], start=1):

    print("\n" + "=" * 70)
    print(f"CASE {case_number}/{NUM_CASES}")
    print("=" * 70)

    file_name = item["files"]
    result_indices = item["results"]

    for local_index, yaml_index in enumerate(result_indices):

        if local_index >= 1:
            break

        print(f"Dataset file: {file_name}")
        print(f"Configuration index: {yaml_index}")

        with open(file_name, "r") as f:
            yamls = list(
                yaml.load_all(
                    f.read(),
                    Loader=yaml.FullLoader
                )
            )

        if yaml_index >= len(yamls):
            print("ERROR: YAML index outside document range.")
            continue

        original_yaml = yamls[yaml_index]

        if not isinstance(original_yaml, dict):
            print("Skipping non-dictionary YAML document.")
            continue

        resource_kind = original_yaml.get("kind")

        metadata = original_yaml.get("metadata", {}) or {}
        resource_name = metadata.get("name")

        print(f"Resource kind: {resource_kind}")
        print(f"Resource name: {resource_name}")

        # --------------------------------------------------------
        # CASE OUTPUT DIRECTORY
        # --------------------------------------------------------

        case_dir = OUTPUT_DIR / f"case_{case_number:03d}"
        case_dir.mkdir(parents=True, exist_ok=True)

        original_file = case_dir / "original.yaml"

        with open(original_file, "w") as f:
            yaml.safe_dump(
                original_yaml,
                f,
                sort_keys=False
            )

        # --------------------------------------------------------
        # INITIAL CHECKOV
        # --------------------------------------------------------

        print("\nRunning initial Checkov scan...")

        initial_scan = sat._scan([original_yaml])

        with open(case_dir / "initial_checkov.json", "w") as f:
            json.dump(
                initial_scan,
                f,
                indent=2
            )

        initial_summary = initial_scan.get("summary", {})

        print(
            "Initial Checkov:",
            json.dumps(
                initial_summary,
                indent=2
            )
        )

        # --------------------------------------------------------
        # LOOK UP PRE-REMEDIATION GATE
        # --------------------------------------------------------

        gate_key = (
            case_number,
            resource_kind,
            resource_name,
        )

        gate_decision = resource_gate.get(
            gate_key,
            "DEFER"
        )

        print(f"\nEvidence-based gate decision: {gate_decision}")

        # --------------------------------------------------------
        # DEFER PATH
        # --------------------------------------------------------

        if gate_decision == "DEFER":

            print(
                "DEFER: resource will not be automatically "
                "remediated by LLMSecConfig."
            )

            final_result = initial_scan
            generated_file = None
            step_id = None
            passed = None
            remediation_status = "deferred"

        # --------------------------------------------------------
        # AUTO PATH
        # --------------------------------------------------------

        else:

            print(
                "AUTO: running LLMSecConfig remediation..."
            )

            try:

                fixed, final_result, step_id, passed = sat.fix(
                    [original_yaml],
                    chain,
                    retry=RETRY,
                    PARSE_RETRY=PARSE_RETRY
                )

            except Exception as e:

                print(
                    f"ERROR during remediation: {e}"
                )

                case_result = {
                    "case": case_number,
                    "dataset_file": file_name,
                    "configuration_index": yaml_index,
                    "resource": {
                        "kind": resource_kind,
                        "name": resource_name,
                    },
                    "model": MODEL_NAME,
                    "temperature": TEMPERATURE,

                    "gate": {
                        "decision": gate_decision,
                        "basis": "pre_remediation_scanner_evidence",
                    },

                    "initial_checkov": initial_summary,

                    "status": "error",
                    "error": str(e),
                }

                results.append(case_result)

                with open(
                    case_dir / "case_result.json",
                    "w"
                ) as f:
                    json.dump(
                        case_result,
                        f,
                        indent=2
                    )

                continue

            generated_file = case_dir / "generated.yaml"

            if fixed:
                sat.dump_yaml_to_file(
                    fixed,
                    str(generated_file)
                )
            else:
                generated_file = None

            remediation_status = "remediated"

        # --------------------------------------------------------
        # SAVE FINAL CHECKOV
        # --------------------------------------------------------

        with open(
            case_dir / "final_checkov.json",
            "w"
        ) as f:
            json.dump(
                final_result,
                f,
                indent=2
            )

        final_summary = final_result.get(
            "summary",
            {}
        )

        # --------------------------------------------------------
        # SAVE CASE RESULT
        # --------------------------------------------------------

        case_result = {
            "case": case_number,
            "dataset_file": file_name,
            "configuration_index": yaml_index,

            "resource": {
                "kind": resource_kind,
                "name": resource_name,
            },

            "model": MODEL_NAME,
            "temperature": TEMPERATURE,

            "gate": {
                "decision": gate_decision,
                "basis": "pre_remediation_scanner_evidence",
                "policy": "ALL_FINDINGS_MUST_AGREE",
            },

            "initial_checkov": initial_summary,
            "final_checkov": final_summary,

            "step": step_id,
            "passed": passed,

            "generated_yaml": (
                str(generated_file)
                if generated_file
                else None
            ),

            "remediation_status": remediation_status,

            "status": "completed",
        }

        results.append(case_result)

        with open(
            case_dir / "case_result.json",
            "w"
        ) as f:
            json.dump(
                case_result,
                f,
                indent=2
            )

        print("\nFinal Checkov:")

        print(
            json.dumps(
                final_summary,
                indent=2
            )
        )

        print(
            f"\nCase {case_number} completed."
        )


# ============================================================
# SAVE OVERALL RESULTS
# ============================================================

results_file = OUTPUT_DIR / "gated_results.json"

with open(results_file, "w") as f:
    json.dump(
        results,
        f,
        indent=2
    )


# ============================================================
# EXPERIMENT SUMMARY
# ============================================================

auto_count = sum(
    1
    for r in results
    if r.get("gate", {}).get("decision") == "AUTO"
)

defer_count = sum(
    1
    for r in results
    if r.get("gate", {}).get("decision") == "DEFER"
)

print("\n" + "=" * 70)
print("GATED EXPERIMENT COMPLETE")
print("=" * 70)

print(f"Cases recorded: {len(results)}")
print(f"AUTO: {auto_count}")
print(f"DEFER: {defer_count}")

if results:
    print(
        f"Resource-level automation coverage: "
        f"{(auto_count / len(results)) * 100:.2f}%"
    )

print(f"Results saved to: {results_file}")
