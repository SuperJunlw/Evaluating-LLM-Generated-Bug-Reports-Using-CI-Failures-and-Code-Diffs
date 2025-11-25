import os
from openai import OpenAI

# set up api key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
# windows: cmd -> set OPENAI_API_KEY=your_api_key
# OS/Linux: export OPENAI_API_KEY="your_api_key"

# get code diff and build log
txt_files = [f for f in os.listdir('.') if f.endswith('.txt')]  # get all .txt files under the directory
for filename in txt_files:
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    try:
        code_diff = content.split("===== CODE DIFF =====")[1].split("===== BUILD LOG =====")[0].strip()
        build_log = content.split("===== BUILD LOG =====")[1].strip()
    except IndexError:
        print(f"File {filename} format error, skipping.")
        continue        

# write dowm Prompt
prompt = f"""
You are a software engineer assistant. Based on the following information, generate a detailed bug report that includes:
1. **Title**: Provide a concise title describing the bug.
2. **Steps to Reproduce**: List clear, itemized steps.
3. **Triggering Input**: Include the input, parameters, or conditions that caused the bug.
4. **Expected Behavior**: Describe what the program should do.
5. **Observed Behavior**: Describe what actually happens, including error messages.
6. **Relevant Code Snippets**: Include relevant code from the diff.
7. **Stack Traces**: Include any stack trace from the build log.
8. **Patches / Suggested Fixes**: Include if available in the diff.
9. **Screenshots**: Describe any screenshots provided (if applicable).
10. **Readability**: Write in a clear and professional style, easy for a developer to understand.
11. **Keywords**: Make sure to include keywords related to actions, reproduction steps, UI, and build errors.

Code Diff:
{code_diff}

Build Log:
{build_log}

Please produce a clear, structured bug report that includes all the points above. Format it with headers corresponding to each item.
"""

# call OpenAI API
response = client.chat.completions.create(
    model="gpt-4.1-mini",  # model
    messages=[
        {"role": "system", "content": "You are a helpful software engineer assistant."},
        {"role": "user", "content": prompt}
    ],
    temperature=0,  # suggested by TA
    max_tokens=500  # adjustable
)

# generate bug report
bug_report = response.choices[0].message.content
output_file = filename.replace(".txt", "_bug_report.txt")
with open(output_file, 'w', encoding='utf-8') as out_f:
    out_f.write(bug_report)

print(f"Generated bug report saved to {output_file}")