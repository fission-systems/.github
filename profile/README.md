<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/fission-systems/Fission/36aa76fe8c1b323a6edaa7527f472fdeb76a7780/image/fission-logo-dark.svg" />
  <img src="https://raw.githubusercontent.com/fission-systems/Fission/36aa76fe8c1b323a6edaa7527f472fdeb76a7780/image/fission-logo.svg" alt="Fission" width="640" />
</picture>

**Open-source reverse-engineering tools, written in Rust.**

A decompiler built for agents and scripts · checked by running it · in your terminal or your browser

[**Website**](https://fission-systems.dev) · [**Docs**](https://docs.fission-systems.dev) · [**Studio**](https://studio.fission-systems.dev) · [**Blog**](https://fission-systems.dev/blog/) · [**Discussions**](https://github.com/fission-systems/Fission/discussions) · [**Discord**](https://discord.gg/grDMvFfDRx) · [**Patreon**](https://www.patreon.com/c/Fissionsystem)

</div>

---

### Fission

[**Fission**](https://github.com/fission-systems/Fission) decompiles ELF, PE and Mach-O binaries to C. It lifts machine code through Ghidra's Sleigh processor specifications, read as data, and does everything after that in its own Rust code; it never runs Ghidra. Its interface is a command line with a versioned JSON contract and an MCP server, so an agent or a script can drive it as easily as a person can. `fission_cli verify` then runs the original machine code and the decompiled function in Fission's own emulator on the same inputs and reports whether they agree.

<p align="center">
  <img src="https://raw.githubusercontent.com/fission-systems/Fission/main/docs/assets/demo/fission-demo.gif" alt="fission_cli listing functions, decompiling a switch next to its source, the same call through the JSON contract, and verify checking the result in the emulator" width="820" />
</p>

<!-- fission-release:begin v1.2.0 (scripts/profile_release.py writes this block) -->
[![Latest release](https://img.shields.io/github/v/release/fission-systems/Fission?sort=semver&label=release)](https://github.com/fission-systems/Fission/releases/latest) Current release: **[v1.2.0](https://github.com/fission-systems/Fission/releases/tag/v1.2.0)** (2026-12-14) · [release notes](https://docs.fission-systems.dev/changelog/v1.2.0/) · [checksums](https://github.com/fission-systems/Fission/releases/download/v1.2.0/SHA256SUMS)
<!-- fission-release:end -->

```bash
brew install fission-systems/tap/fission-cli
fission_cli decomp ./app --addr 0x401130                        # C for one function
fission_cli --contract v1 decomp ./app --addr 0x401130 --json   # the same, as JSON
fission_cli verify ./app --addr 0x401130 --tier ground-truth    # run both and compare
```

Other ways to install (script, `.deb`/`.rpm`, Cargo, release archives) are in the [Fission README](https://github.com/fission-systems/Fission#install). No install needed to look around: [**Fission Studio**](https://studio.fission-systems.dev) runs the same engine, compiled to WebAssembly, in the browser. The binary never leaves your machine.

### Repositories

| | |
| --- | --- |
| [**Fission**](https://github.com/fission-systems/Fission) | The decompiler and analysis CLI: loader, Sleigh lifter, IR, structuring, emulator, verifier, debugger, MCP server |
| [**studio**](https://github.com/fission-systems/studio) | Fission Studio, the browser workbench at [studio.fission-systems.dev](https://studio.fission-systems.dev) |
| [**freshbench**](https://github.com/fission-systems/freshbench) | FreshBench, a public static benchmark for decompilers that scores every tool the same way, at [bench.fission-systems.dev](https://bench.fission-systems.dev) |
| [**homebrew-tap**](https://github.com/fission-systems/homebrew-tap) | `brew install fission-systems/tap/fission-cli` |
| [**fission-data**](https://github.com/fission-systems/fission-data) | Function-ID databases installed next to the CLI, released with pinned hashes |

**Experimental:** [fission-plugin-api](https://github.com/fission-systems/fission-plugin-api) (running IDA, Ghidra, Binary Ninja and angr plugins on Fission), [Fission-scan](https://github.com/fission-systems/Fission-scan) (local threat analysis), [fission-research](https://github.com/fission-systems/fission-research) (long-term research notes and prototypes). None of these is a released product yet.

### How we work

- **Correct before pretty.** Plausible-looking C is not the goal; C that does what the binary does is. A divergence found by `verify` outranks any benchmark score.
- **Evidence, not adjectives.** Claims come with the command that measured them, the corpus, and the failures next to the successes.
- **Our own code.** Few dependencies and no C++ bindings. Reference tools are read for their invariants, never linked or copied.
- **Built for automation.** Every command speaks JSON with typed errors, so people, scripts and agents use the same interface.

### Get involved

Questions and ideas go to [Discussions](https://github.com/fission-systems/Fission/discussions), quick questions and chat to [Discord](https://discord.gg/grDMvFfDRx); bugs, including wrong C, go to [issues](https://github.com/fission-systems/Fission/issues/new/choose). Start with the [contributing guide](https://github.com/fission-systems/Fission/blob/main/CONTRIBUTING.md). Report security problems privately, as the [security policy](https://github.com/fission-systems/Fission/blob/main/SECURITY.md) explains.

To support the work, become a patron on [Patreon](https://www.patreon.com/c/Fissionsystem). Everything stays free and open source; support never unlocks features.

<div align="center">
<sub>Apache-2.0 · made in Korea 🇰🇷</sub>
</div>
