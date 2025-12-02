# Evaluating LLM-Generated Bug Reports Using CI Failures and Code Diffs

This project investigates how effectively modern Large Language Models (LLMs), including OpenAI and Google Gemini variants, can generate high-quality bug reports from real-world software artifacts in the [BugSwarm](http://www.bugswarm.org) dataset, a large-scale collection of reproducible CI (Continuous Integration) failures. For each failing artifact from BugSwarm, we extract build logs and code diffs (code difference before and after applying the patch), input them to LLMs, apply two prompting strategies (“simple” and “smart”), and evaluate the generated reports using a custom rubric that measures correctness, completeness, clarity, and technical accuracy.

## 1. Selecting a set of artifacts

Running the script in [fetch_artifact_set.py](fetch_artifact_set.py) will generate a list of artifact names. Those names are randomly selected from the list of all artifacts from BugSwarm. The size of the list can be adjusted by changing the `NUM_ARTIFACTS`variable in the script. The `MAX_TOKENS` variable limits the script to select an artifact that has tokens (build log + code diffs) under a threshold. Also, the script is only selecting artifact that uses Java, as the build logs between Java and Python artifacts are very different.

[java_artifacts_40.txt](java_artifacts_40.txt) already contains 40 randomly selected artifact names.

## 2. Set up and Generate Bug Reports

### 2.1. Models and Prompts

Using Google's `gemini-2.5-flash` and OpenAI's `gpt-5-mini` as LLMs. For each model, we generate one bug report using "simple" prompt and one using "smart" prompt. Thus, from one artifact, we can generate 4 bug reports.

### 2.2. Set up and Generate

#### There are two options to set up the dependencies.

#### Without using Docker

Install the dependencies:

Install google.generativeai for Gemini:  `pip3 install google.generativeai`
  
Install openai for OpenAI: `pip3 install openai`
  
Install the readability tool, we use `textdescriptives` to automatically generate a readability score for the bug report:
```
pip3 install spacy textdescriptives
python -m spacy download en_core_web_sm
```

#### Using Docker

To run the project in Docker:`
```
docker build -t llm-bug-report
docker run -it  llm-bug-report
```
To run the project in Docker within the sandbox:
```
mkdir ~/llm-sandbox
docker run -it -v ~/llm-sandbox:/sandbox llm-bug-report
```
To run the project without building and directly from DockerHub:
```
docker pull ahnaf005/llm-bug-report:latest
docker run -it ahnaf005/llm-bug-report
```
If there are any permission-related issues, try using `sudo` before the `docker` commands.

#### To generate the bug report

After the dependencies are set up in the environment, set up the LLM API key in the environment:
```
export OPENAI_API_KEY="YOUR_KEY"
export GEMINIAI_API_KEY="YOUR_KEY"
```
To generate the bug reports and readability scores for ONE artifact:
```
./run_prompts.sh <ARTIFACT_TAG>
```
This will generate all 4 reports and their readability scores, and they will be saved to the output folder. We generate reports for one artifact each time due to the LLM API usage limitations.




