import json
import shutil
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

# Small controlled experiment first.
NUM_CASES = 10

# Keep these modest for the first experiment.
RETRY = 1
PARSE_RETRY = 1

DATASET = "fetch_artifacthub/gathered/top_1000_split_files.json"

OUTPUT_DIR = Path("baseline_control_results_10_v3")
OUTPUT_DIR.mkdir(exist_ok=True)


# ============================================================
# LOAD DATASET
# ============================================================

with open(DATASET, "r") as f:
    testset = json.load(f)


# ============================================================
# LLM
# ============================================================

model = ChatOpenAI(
    model=MODEL_NAME,
    temperature=TEMPERATURE,
    base_url=LITELLM_BASE_URL,
    api_key=LITELLM_API_KEY,
)


# ============================================================
# LLMSecConfig PIPELINE
# ============================================================

sat = Checkov(mode="all")

completion_chain = sat.template | model
chain = completion_chain | YAMLTextOutputParser()


# ============================================================
# RESULTS
# ============================================================

results = []


# ============================================================
# RUN CASES
# ============================================================

for case_number, item in enumerate(testset[:NUM_CASES], start=1):

    print("\n" + "=" * 70)
    print(f"CASE {case_number}/{NUM_CASES}")
    print("=" * 70)

    file_name = item["files"]

    # The dataset may contain multiple YAML documents.
    result_indices = item["results"]

    for local_index, yaml_index in enumerate(result_indices):

        if local_index >= 1:
            # For the first controlled experiment, process only
            # one configuration from each dataset entry.
            break

        print(f"Dataset file: {file_name}")
        print(f"Configuration index: {yaml_index}")

        # --------------------------------------------------------
        # Load YAML document
        # --------------------------------------------------------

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
        # Create case directory
        # --------------------------------------------------------

        case_dir = OUTPUT_DIR / f"case_{case_number:03d}"
        case_dir.mkdir(parents=True, exist_ok=True)

        # --------------------------------------------------------
        # Save original YAML
        # --------------------------------------------------------

        original_file = case_dir / "original.yaml"

        with open(original_file, "w") as f:
            yaml.safe_dump(
                original_yaml,
                f,
                sort_keys=False
            )

        # --------------------------------------------------------
        # Initial Checkov scan
        # --------------------------------------------------------

        print("Running initial Checkov scan...")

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
            json.dumps(initial_summary, indent=2)
        )

        # --------------------------------------------------------
        # LLMSecConfig remediation
        # --------------------------------------------------------

        print("Running LLMSecConfig remediation...")

        try:

            fixed, final_result, step_id, passed = sat.fix(
                [original_yaml],
                chain,
                retry=RETRY,
                PARSE_RETRY=PARSE_RETRY
            )

        except Exception as e:

            print(f"ERROR during remediation: {e}")

            case_result = {
                "case": case_number,
                "dataset_file": file_name,
                "configuration_index": yaml_index,
                "resource_kind": resource_kind,
                "resource_name": resource_name,
                "model": MODEL_NAME,
                "temperature": TEMPERATURE,
                "status": "error",
                "error": str(e),
            }

            results.append(case_result)

            with open(case_dir / "case_result.json", "w") as f:
                json.dump(
                    case_result,
                    f,
                    indent=2
                )

            continue

        # --------------------------------------------------------
        # Save generated YAML
        # --------------------------------------------------------

        generated_file = case_dir / "generated.yaml"

        if fixed:

            sat.dump_yaml_to_file(
                fixed,
                str(generated_file)
            )

        else:

            generated_file = None

        # --------------------------------------------------------
        # Save final Checkov result
        # --------------------------------------------------------

        with open(case_dir / "final_checkov.json", "w") as f:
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
        # Build case record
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

            "initial_checkov": initial_summary,
            "final_checkov": final_summary,

            "step": step_id,
            "passed": passed,

            "generated_yaml": (
                str(generated_file)
                if generated_file
                else None
            ),

            "status": "completed",
        }

        results.append(case_result)

        with open(case_dir / "case_result.json", "w") as f:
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

        print(f"\nCase {case_number} completed.")


# ============================================================
# SAVE OVERALL RESULTS
# ============================================================

results_file = OUTPUT_DIR / "baseline_results.json"

with open(results_file, "w") as f:
    json.dump(
        results,
        f,
        indent=2
    )


print("\n" + "=" * 70)
print("BASELINE EXPERIMENT COMPLETE")
print("=" * 70)

print(f"Cases recorded: {len(results)}")
print(f"Results saved to: {results_file}")
