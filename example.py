import sys
import os
import json
from bugswarm.common.rest_api.database_api import DatabaseAPI

def main():
    # -----------------------------
    # 1. Check for command argument
    # -----------------------------
    if len(sys.argv) < 2:
        print("Usage: python example.py <artifact-name>")
        return

    artifact_name = sys.argv[1]
    api = DatabaseAPI(token='ECS245-TOKEN')

    # ------------------------------------
    # 2. Validate artifact name via diff
    # ------------------------------------
    code_diff = api.get_diff(artifact_name)
    if code_diff is None or code_diff == {}:
        print(f"Error: Artifact '{artifact_name}' not found or diff unavailable.")
        return

    # ------------------------------------
    # 3. Get artifact metadata
    # ------------------------------------
    artifact_resp = api.find_artifact(artifact_name)
    if not artifact_resp or artifact_resp.status_code != 200:
        print(f"Error: Could not get artifact info for '{artifact_name}'")
        return

    artifact = artifact_resp.json()
    job_id = artifact["failed_job"]["job_id"]

    # ------------------------------------
    # 4. Get build log
    # ------------------------------------
    failed_build_log = api.get_build_log(str(job_id))
    if failed_build_log is None:
        print("Error: Could not retrieve build log.")
        return

    # ------------------------------------
    # 5. Create output directory
    # ------------------------------------
    out_dir = f"output/{artifact_name}"
    os.makedirs(out_dir, exist_ok=True)

    # ------------------------------------
    # 6. Write files
    # ------------------------------------
    diff_path = os.path.join(out_dir, "code_diff.json")
    build_log_path = os.path.join(out_dir, "build_log.txt")

    # Code diff → dict → JSON string
    with open(diff_path, "w", encoding="utf-8") as f:
        f.write(json.dumps(code_diff, indent=2))

    # Build log is already a string
    with open(build_log_path, "w", encoding="utf-8") as f:
        f.write(failed_build_log)

    print(f"✔ Saved code diff to {diff_path}")
    print(f"✔ Saved build log to {build_log_path}")
    print("Done.")

if __name__ == "__main__":
    main()
