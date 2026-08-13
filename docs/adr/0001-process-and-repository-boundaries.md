# ADR 0001: Repository and process boundaries

- Status: accepted
- Date: 2026-08-12

## Context

Soundfetch already owns provider integration, pagination, safe downloading,
resume checkpoints, and append-only JSONL provenance. A DAW plugin has stricter
lifecycle and real-time constraints and introduces JUCE, WebView, signing,
installer, and AI dependencies.

## Decision

Soundfetch VST is a separate repository containing both the companion and DAW
plugin. A local helper process owns Python, Soundfetch, provider credentials,
OpenAI access, jobs, and product persistence. Native clients communicate with
the helper over a versioned, authenticated loopback API.

The plugin audio callback is a no-op in the browsing MVP. It never performs
network, filesystem, process, allocation-heavy, or blocking work. The companion
and plugin share native client and UI code.

Soundfetch is pinned immutably: to a released artifact when available, and to
an exact reviewed commit during beta development. Its JSONL manifest remains
the acquisition source of truth. This repository adds immutable search
snapshots and pack manifests without changing the Soundfetch schema.

AI produces only schema-constrained search or pack plans. Application code
validates provider names, bounds, licenses, and generative-AI preferences;
users approve candidates before full downloads or pack export.

## Alternatives considered

1. Add the product to the Soundfetch repository. This couples Python provider
   releases to DAW binaries and introduces unrelated build and licensing
   dependencies into the collection engine.
2. Run Python in the plugin process. This complicates host scanning, interpreter
   lifecycle, signing, crash containment, and real-time safety.
3. Implement providers in C++. This duplicates the load-bearing Soundfetch core
   and risks divergent provenance and compliance behavior.

## Consequences and rollback

The product coordinates two versioned releases and must maintain contract tests
against its pinned Soundfetch version. The helper adds lifecycle and IPC work,
but contains failures outside the DAW process. If on-demand helper launch is not
reliable across hosts, require the companion to be running while keeping the
same local API and allowing the plugin to browse already exported packs.
