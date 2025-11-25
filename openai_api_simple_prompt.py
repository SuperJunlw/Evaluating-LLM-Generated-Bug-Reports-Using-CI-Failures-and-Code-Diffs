import sys
import os
import json
from bugswarm.common.rest_api.database_api import DatabaseAPI
from openai import OpenAI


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
    # 6. Merge BUILD LOG + CODE DIFF in one file
    # ------------------------------------
    merged_path = os.path.join(out_dir, f"merged_input_{artifact_name}.txt")

    merged_text = f"""
========================
BUILD LOG
========================
{failed_build_log}

========================
CODE DIFF
========================
{json.dumps(code_diff, indent=2)}
"""

    with open(merged_path, "w", encoding="utf-8") as f:
        f.write(merged_text)

    print(f"✔ Merged build log + diff → {merged_path}")

    # ------------------------------------
    # 7. Generate bug report via OpenAI (file upload)
    # ------------------------------------
    print("Uploading merged file to OpenAI API...")

    # Use environment variable for security:
    # export OPENAI_API_KEY="your-key"
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    # Upload the merged file
    uploaded_file = client.files.create(
        file=open(merged_path, "rb"),
        purpose="user_data"
    )
    print("✔ File uploaded. Asking LLM for bug report...")

    prompt = """
The uploaded file contains TWO sections:
1. BUILD LOG
2. CODE DIFF

Both are required for full debugging context.

Create a detailed software bug report with at least:
- Concise summary of the bug
- Steps to reproduce (if inferable)
- Expected vs. actual behavior
- Root cause hypothesis referencing both log and diff
- Potential fix or next debugging steps
"""

    completion = client.chat.completions.create(
        model="gpt-4.1-mini",
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "file",
                        "file": {
                            "file_id": uploaded_file.id,
                        },
                    },
                    {
                        "type": "text",
                        "text": prompt,
                    },
                ],
            }
        ],
    )

    # Extract text from the response
    message = completion.choices[0].message
    bug_report = ""
    for part in message.content:
        if part.type == "text":
            bug_report += part.text

    # Save bug report under out_dir/openai_api/
    openai_dir = os.path.join(out_dir, "openai_api")
    os.makedirs(openai_dir, exist_ok=True)

    bug_report_path = os.path.join(openai_dir, f"openai_report_{artifact_name}.txt")

    with open(bug_report_path, "w", encoding="utf-8") as f:
        f.write(bug_report)

    print(f"✔ Bug report saved to {bug_report_path}")
    print("Done.")


if __name__ == "__main__":
    main()
