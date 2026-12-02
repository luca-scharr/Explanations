# Reasoning Models

**Anatomy of a Reasoner** follows one request ("What is the sum of all prime numbers below 100?") through the open-weight reasoning models of late 2026, in 13 stations. They cover the whole architecture and the three budgets (FLOPs, bytes and steps), then the residual stream, vision input, Engram memory, the KV cache, fast weights, mixture-of-experts, thinking and decoding, image generation, reinforcement learning and tool use. A ledger of design decisions closes the page. The six models highlighted throughout are DeepSeek-V4.1-Flash, DeepSeek-V4-Pro, Kimi K3.1 Pro, MiMo-V2.6-Pro, GLM-5.3 and Qwen3.6-35B-A3B.

Read it online at [luca-scharr.github.io/Explanations/reasoning-models](https://luca-scharr.github.io/Explanations/reasoning-models/), or open `index.html` in a browser. Every station opens with a four-part summary (situation, task, action, result). Derivations sit in collapsible detours, and about fifteen interactive benches let you change model shapes and context lengths and see the effect.

## Sources

The page cites 154 references, all primary: papers, technical reports, official model cards and configuration files, documentation, and the developers' own posts. Each was checked against the claim it supports; the 1964 paper that introduced the Ulam spiral is cited from its bibliographic record. The list sits at the end of the page, and every superscript links to its entry.

## Dependencies

The page is a single file with inline CSS and JavaScript. It loads two things from the network:

| What | From | Without network |
|---|---|---|
| Archivo, Newsreader and IBM Plex Mono | Google Fonts | Falls back to system fonts |
| MathJax 3.2.2 | cdn.jsdelivr.net | Equations show as raw TeX |

It follows the reader's light or dark preference through `prefers-color-scheme`, and it works at phone width.

## Version

This copy is version 11 of the claude.ai artifact, published 2 Dec 2026. It was written in October 2026 and brought up to date with the models and leaderboard of early December 2026. It is wrapped into a standalone page with `tools/wrap_artifact.py`.
