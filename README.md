# Evaluating LLM-Generated Bug Reports Using CI Failures and Code Diffs

This project investigates how effectively modern Large Language Models (LLMs), including OpenAI and Google Gemini variants, can generate high-quality bug reports from real-world software artifacts in the [BugSwarm](http://www.bugswarm.org) dataset, a large-scale collection of reproducible CI (Continuous Integration) failures. For each failing artifact from BugSwarm, we extract build logs and code diffs (code difference before and after applying the patch), apply two prompting strategies (“simple” and “smart”), and evaluate the generated reports using a custom rubric that measures correctness, completeness, clarity, and technical accuracy.

## 1. Selecting a set of artifacts

Running the script in [fetch_artifact_set.py](fetch_artifact_set.py) will generate a list of artifact names. Those names are randomly selected from the list of all artifacts from BugSwarm. The size of the list can be adjusted by changing the `NUM_ARTIFACTS`variable in the script. The `MAX_TOKENS` variable limits the script to select an artifact that has tokens (build log + code diffs) under a threshold. Also, the script is only selecting artifact that uses Java, as the build logs between Java and Python artifacts are very different.

[java_artifacts_40.txt](java_artifacts_40.txt) already contains 40 randomly selected artifact names.

## 2. 

