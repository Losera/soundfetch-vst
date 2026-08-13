# Soundfetch VST Agent Guide

## Project

This repository contains the Soundfetch desktop companion and thin DAW plugin.
It consumes Soundfetch as a pinned dependency; it must not duplicate provider,
download, resume, or manifest behavior.

## Architecture invariants

- Keep provider access, OpenAI calls, filesystem operations, and long-running
  work in the helper process. Never perform them on the audio thread.
- Treat Soundfetch JSONL manifests as the acquisition/provenance source of
  truth. Search snapshots and pack manifests are versioned product contracts.
- The model may propose typed plans. Deterministic code validates compliance,
  invokes Soundfetch, and requires explicit approval before full downloads.
- Never expose API keys or helper capability tokens to the WebView, plugin
  state, logs, or project files.
- Bind the helper to loopback only and authenticate every API request except
  `/v1/health`.
- Changes to public schemas, process boundaries, persistence, or packaging are
  architecture changes and require human approval.

## Development

Use a task branch for nontrivial work. Before editing, inspect branch, status,
recent history, relevant source, and tests.

Helper setup and tests:

```bash
python -m venv .venv
.venv/bin/pip install -e "./helper[dev]"
.venv/bin/python -m pytest helper/tests
```

UI checks:

```bash
npm --prefix ui ci
npm --prefix ui run check
npm --prefix ui run build
```

Native configuration:

```bash
cmake -S . -B build -DSOUNDFETCH_VST_FETCH_JUCE=OFF
cmake --build build
ctest --test-dir build --output-on-failure
```

Set `SOUNDFETCH_VST_FETCH_JUCE=ON` when JUCE is not supplied through
`JUCE_DIR` or `CMAKE_PREFIX_PATH`; this requires network access.

After modifications, run targeted checks first, inspect the complete diff,
and report exactly what was and was not verified. Substantive work waits for
human semantic-diff review before commit or merge.
