# Soundfetch VST

Soundfetch VST is a sample-browsing product built around
[Soundfetch](https://github.com/Losera/soundfetch). It combines a desktop
companion, a thin VST3/Audio Unit client, deterministic search snapshots, and
AI-assisted sample-pack planning.

The project is in its foundation phase. The currently implemented vertical
surface is intentionally small:

- a versioned, authenticated loopback helper API;
- Soundfetch source discovery through a pinned Python dependency;
- shared JSON Schemas for searches, snapshots, AI plans, and packs;
- JUCE companion and plugin targets with no network or disk work in the audio
  callback;
- a React UI shell for the embedded browser;
- macOS and Windows CI definitions.

Soundfetch 0.4.0 is not yet available from PyPI. The helper therefore pins the
exact beta-readiness commit used to establish this foundation. Replace that Git
pin with the independently verified `soundfetch==0.4.0` release artifact before
shipping.

See [ADR 0001](docs/adr/0001-process-and-repository-boundaries.md) for the
approved system boundary and [the contributor guide](AGENTS.md) for setup and
verification commands.

## Repository layout

```text
helper/       Python helper and tests
native/       JUCE companion/plugin code
schemas/      Versioned compatibility contracts
ui/           Embedded React application
docs/adr/     Architectural decisions
```

## Security posture

The helper binds to `127.0.0.1` and requires a bearer capability token for all
non-health endpoints. The development server accepts an explicit token through
`SOUNDFETCH_VST_TOKEN`; production packaging will generate and store the token
with user-only OS permissions. Do not pass OpenAI keys through the UI or DAW.
