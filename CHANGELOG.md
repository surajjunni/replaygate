# Changelog

## 0.1.1

Fixes two bugs found after the first release.

- **`replaygate benchmark` now works from a `pip install`.** The benchmark lived
  outside the shipped package, so the command only ran from a source checkout. It
  now ships inside `replaygate` and runs anywhere the package is installed.
- **New `--endpoint` flag on `diff` and `evaluate`.** Point the recompute backend
  at a different server: a remote Ollama host, or any OpenAI/Anthropic-compatible
  gateway (vLLM, LiteLLM, and similar). Defaults to local Ollama at
  `http://localhost:11434`.

## 0.1.0

First release. Causal regression testing for prompt and model changes in LLM-agent
pipelines: selective replay over the dependency graph, a three-way fail-closed
verdict (PASS / FAIL / NOT SURE), and a measured false-negative rate. Adapters for
LangGraph, MLflow, CrewAI, the OpenAI Agents SDK, and OpenTelemetry spans.
