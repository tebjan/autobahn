<h1 align="center">
  <a href="https://autolocal.app/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/autobahn-lockup-dark.svg">
      <img src="assets/autobahn-lockup.svg" width="380" alt="Autobahn">
    </picture>
  </a>
</h1>

<h3 align="center">Autobahn makes your computer the most productive local AI workstation.</h3>

<p align="center">
  Run local LLMs with the fastest AI inference engine on Windows, macOS and Linux.<br>
  Work with your files, automate routine tasks or connect Claude Code, Codex and OpenCode.
</p>

<p align="center">
  <a href="https://github.com/tebjan/autobahn/releases/latest"><img src="https://img.shields.io/badge/Download_Autobahn-8EDBE8?style=for-the-badge&logo=github&logoColor=14110C" alt="Download Autobahn" height="40"></a>
  &nbsp;
  <a href="https://discord.gg/A2TcnRJXmQ"><img src="https://img.shields.io/badge/Join_the_Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Join the Autobahn Discord" height="40"></a>
</p>

<p align="center">
  <a href="https://autolocal.app/"><strong>Website</strong></a> &nbsp;·&nbsp;
  <a href="https://autolocal.app/docs/">Documentation</a> &nbsp;·&nbsp;
  <a href="https://autolocal.app/guides/">Guides</a> &nbsp;·&nbsp;
  <a href="#performance">Benchmarks</a>
</p>

<p align="center">
  <!-- Windows icon: Devicon, MIT License. See assets/devicon-LICENSE.txt. -->
  <img src="https://img.shields.io/badge/Windows-4A4A4E?style=flat-square&logo=data:image%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxMjggMTI4Ij48cGF0aCBmaWxsPSIjZmZmZmZmIiBkPSJNNjcuMzI4IDY3LjMzMWg2MC42NjlWMTI4SDY3LjMyOHptLTY3LjMyNSAwaDYwLjY2OVYxMjhILjAwM3pNNjcuMzI4IDBoNjAuNjY5djYwLjY2OUg2Ny4zMjh6TS4wMDMgMGg2MC42Njl2NjAuNjY5SC4wMDN6Ii8+PC9zdmc+" alt="Windows">
  <img src="https://img.shields.io/badge/macOS-4A4A4E?style=flat-square&logo=apple&logoColor=white" alt="macOS">
  <img src="https://img.shields.io/badge/Linux-4A4A4E?style=flat-square&logo=linux&logoColor=white" alt="Linux">
  <img src="https://img.shields.io/badge/Android-4A4A4E?style=flat-square&logo=android&logoColor=white" alt="Android companion">
  <a href="https://github.com/tebjan/autobahn/stargazers"><img src="https://img.shields.io/github/stars/tebjan/autobahn?style=flat-square&color=4A4A4E&labelColor=4A4A4E" alt="GitHub stars"></a>
  <a href="https://github.com/tebjan/autobahn/releases"><img src="https://img.shields.io/github/v/release/tebjan/autobahn?style=flat-square&color=8EDBE8&labelColor=4A4A4E&label=Release" alt="Latest release"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/showcase-2x/workflows-dark.png">
  <img src="docs/assets/showcase-2x/workflows-light.png" width="100%" alt="A workflow in Autobahn: every week it reviews the project notes and drafts the weekly brief.">
</picture>

## Download Autobahn

Autobahn is in alpha. Choose the installer for your device on the [latest release page](https://github.com/tebjan/autobahn/releases/latest).

| Platform and setup | Installer |
| :--- | :--- |
| [Windows](https://autolocal.app/guides/local-llm-windows/) (x64) | `.exe` |
| [macOS 12 or later](https://autolocal.app/guides/local-llm-mac/) on Apple silicon | `.dmg` |
| [Ubuntu or Debian](https://autolocal.app/guides/local-llm-linux/) (x64) | `.deb` |
| [Other Linux distributions](https://autolocal.app/guides/local-llm-linux/) (x64) | `.AppImage` |
| [Android 10 or later](https://autolocal.app/guides/local-llm-android/) with a paired computer | `.apk` |

On [first launch](https://autolocal.app/docs/getting-started/), Autobahn checks your hardware and suggests a model. Once you accept, it downloads and sets up the model. You can switch models later.

Autobahn gets faster every week. It checks for updates automatically and installs new app and engine versions with one click.

## What you can do

- [Link a folder to a project](https://autolocal.app/docs/chats-and-tasks/) and ask Autobahn to compare two proposals.
- [Ask your personal assistant](https://autolocal.app/docs/personal-organization/) what you promised a client, check the original chat and set a reminder.
- [Create a workflow](https://autolocal.app/docs/workflows/) by describing it. “Every Friday, review my project notes and draft a weekly update.”
- Transcribe meetings or dictate chat messages locally in English or German.
- [Pair your Android phone](https://autolocal.app/guides/local-llm-android/) under **Devices** and continue a task while the model runs on your computer.
- [Connect a coding agent](#connect-a-coding-agent) and ask your local model to review a change.

## Connect a coding agent

Start a model in Autobahn, then paste this prompt into [Claude Code, Codex or OpenCode](https://autolocal.app/guides/install-with-ai-agent/).

```text
Run "autobahn clients list"
to find your client name.
Run "autobahn clients connect"
with that name.
```

To restore your previous settings, run `autobahn clients disconnect` with the same client name.

## Performance

<img src="assets/autobahn-no-speed-limit-sign.svg" alt="" align="right" height="56">

Measured on an **RTX 5090 Laptop GPU** (24 GB VRAM, 175 W). **Prefill** is prompt processing, **decode** is token generation, both in tokens per second (tok/s).

### Single request

16K-token prompts.

| Model | Decode tok/s | Prefill tok/s |
| :--- | ---: | ---: |
| [Qwen4-35B-A3B](https://autolocal.app/benchmarks/qwen4-35b-a3b-rtx-5090-laptop/) | 347 | 14,737 |
| [Qwen3.8 27B](https://autolocal.app/benchmarks/qwen3-8-27b-rtx-5090-laptop/) | 280 | 6,037 |
| [Mistral 5 Nano Preview](https://autolocal.app/benchmarks/mistral-5-nano-preview-rtx-5090-laptop/) | 210 | 7,611 |
| [Muse Glimmer 1.5 30B](https://autolocal.app/benchmarks/muse-glimmer-1-5-30b-rtx-5090-laptop/) | 108 | 5,777 |

### 8 concurrent requests

Aggregate decode throughput across all requests.

| Model | Prompt tokens | Decode tok/s |
| :--- | ---: | ---: |
| Qwen4-35B-A3B | 512 | 1,663 |
| Qwen3.8 27B | 512 | 750 |
| Mistral 5 Nano Preview | 16K | 442 |
| Muse Glimmer 1.5 30B | 512 | 486 |

[All benchmarks](https://autolocal.app/benchmarks/) · [How we measure](https://autolocal.app/benchmarks/method/)

### Benchmark your computer

Open **Devices**, select your computer and choose an installed model under **Benchmark**. Choose **Quick** for a single-request test or **Start** for the full test.

**Quick results stay on your computer.** After the full test, select **Contribute** to add your result to the community benchmarks and help others find the right model for their hardware. [See what gets shared.](https://autolocal.app/docs/benchmarks/#sharing)

## Help and feedback

[Contact support](https://autolocal.app/docs/support/) in the app under **Help and messages → Home → Send us a message**, or join [Discord](https://discord.gg/A2TcnRJXmQ).

[Documentation](https://autolocal.app/docs/) · [Privacy](https://autolocal.app/docs/privacy/) · [Release notes](https://github.com/tebjan/autobahn/releases) · [Watch on GitHub](https://github.com/tebjan/autobahn/subscription)
