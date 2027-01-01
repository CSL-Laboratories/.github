<p align="center">
  <img src="./csl-banner.png" alt="CSL Laboratories. AI research, built into tools. Recursion and AI Investment Cockpit." width="100%">
</p>

# CSL Laboratories

CSL Laboratories builds software for directing AI agents, reviewing their work, and
using evidence to make decisions. We have two projects, both in development.

**Website:** [csl-laboratories.com](https://csl-laboratories.com)

## Projects

| Project | What it is | Status |
|---|---|---|
| [**Recursion**](https://github.com/CSL-Laboratories/recursion) | An open-core agent harness for software development, licensed under Apache-2.0. | In development; the first beta line is `v0.1.0b1` |
| [**AI Investment Cockpit**](https://github.com/CSL-Laboratories/ai-investment-cockpit) | A workspace for investigating investment ideas. | In development |

## Recursion

Recursion starts, supervises, and stops coding agent sessions such as Claude Code and
Codex. It runs on your own machine, with no external telemetry and no cloud control
plane.

| Area | In `v0.1.0b1` |
|---|---|
| Core | Pure Python with no mandatory third-party runtime dependencies, so the runtime can be read and audited on its own. |
| Stop | For sessions in Linux systemd units, reports `stopped` only after confirming that the control group is empty or removed. Otherwise it reports `pending`. |
| Plugins | Require a trusted Ed25519 signature and explicit grants. They run inside the daemon process with its privileges. |
| Interfaces | Command line, terminal UI, and a browser GUI served on the local machine. |
| Platforms | Local runtime on Linux, macOS, and Windows. The managed background daemon is Linux only. |

Two parts are not ready yet. The repository contains an out-of-process plugin host, but
the daemon does not use it, so install only plugins you trust. Mobile support is planned
for a later beta.

Where to start:

- [README](https://github.com/CSL-Laboratories/recursion/blob/master/README.md): overview and setup
- [Install guide](https://github.com/CSL-Laboratories/recursion/blob/master/docs/BETA-INSTALL.md): requirements and platform differences
- [Architecture](https://github.com/CSL-Laboratories/recursion/blob/master/docs/ARCHITECTURE.md): components, trust boundaries, and what is proved, tested, or out of scope
- [Security policy](https://github.com/CSL-Laboratories/recursion/blob/master/SECURITY.md): what the code defends and what it does not yet
- [Changelog](https://github.com/CSL-Laboratories/recursion/blob/master/CHANGELOG.md): release status and known limitations

## Working with us

- **Report a vulnerability:** follow the [security policy](https://github.com/CSL-Laboratories/.github/blob/main/SECURITY.md). Please do not open a public issue.
- **Contribute:** read the [contribution guide](https://github.com/CSL-Laboratories/.github/blob/main/CONTRIBUTING.md) and the [code of conduct](https://github.com/CSL-Laboratories/.github/blob/main/CODE_OF_CONDUCT.md).

---

(c) 2026 CSL Laboratories
