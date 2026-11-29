# Installation

Three installs are published for v1.0.1. They are not substitutes for each other.

1. Python SDK: [`goshikq-ai` 1.0.1](https://pypi.org/project/goshikq-ai/1.0.1/) with `pip install goshikq-ai==1.0.1`.
2. TypeScript / JavaScript SDK: [`@goshikq/sdk` 1.0.1](https://www.npmjs.com/package/@goshikq/sdk/v/1.0.1) with `npm install @goshikq/sdk@1.0.1`.
3. Standalone runtime: [GitHub Release v1.0.1](https://github.com/goshikavs/goshikq-agent-framework/releases/tag/v1.0.1).

An SDK install does not download or start `goshikq-server`. SDK examples need a runtime that is already listening. A run can finish `COMPLETED` and still be unverified. `VERIFIED` requires a goal predicate that accepts authoritative state.

`v1.0.0` remains published. `v1.0.0-rc.1` is superseded because it shipped `jsonwebtoken` 9.3.1. `v1.0.0-rc.2` remains published. Rust crates are not on crates.io. Windows ARM64 is experimental. The published 1.0.1 npm and PyPI artifacts are immutable. Later edits to this file do not change those packages.

## Published runtime

These commands download a pinned installer, check its SHA256, and install the v1.0.1 archives. They do not clone the repository and they do not install a language SDK. A clone is not required. The manual alternative is the release archive plus `SHA256SUMS`. The installer script's own default remains `v1.0.0` because that file is checksum-pinned. The commands below pass `v1.0.1` explicitly.

```bash
curl -fsSL -o goshikq-install.sh https://raw.githubusercontent.com/goshikavs/goshikq-agent-framework/b830e15efa2f7bd05af0769739c6cab6feb40d97/scripts/install.sh
echo "4630175aa8868d58b634df1043abdd0fae425d78c93326401d41e5ed5a752590  goshikq-install.sh" | sha256sum -c -
sh goshikq-install.sh --version v1.0.1
```

macOS uses `shasum -a 256 -c -` instead of `sha256sum -c -`. Windows saves `scripts/install.ps1` from the same commit (`75fdf00099a9a464fff1e0d54495037cff2d1dc6046a035ad9df2b5ea5f1822f`) and runs `powershell -ExecutionPolicy Bypass -File .\goshikq-install.ps1 -Version v1.0.1`.

Follow the printed PATH line. `goshikq --version` prints `goshikq 1.0.1`. Then start `goshikq-server` with `DATABASE_URL=embedded`, `GOSHIKQ_AUTH_MODE=none`, and `GOSHIKQ_BIND=127.0.0.1:7400`. `curl -fsS http://127.0.0.1:7400/health` includes `"version":"1.0.1"`. The first embedded PostgreSQL start downloads a database and needs network access. `GOSHIKQ_AUTH_MODE=none` is only for this loopback process.

The installer writes `hello_agent.py` beside the binaries. Run the Python command it prints. Expected text includes `verification:  VERIFIED` and `evidence:      greetings-memory@1`. That standard-library example is not the Python SDK.

After the runtime is healthy, `pip install goshikq-ai==1.0.1` and `npm install @goshikq/sdk@1.0.1` install the SDKs. The standalone examples are `examples/quickstart/sdk_hello.py` and `examples/quickstart/hello.mjs` (`node hello.mjs`, Node.js 20+, ESM only).

From-source install below was tested on Windows x64 (MSVC) with PostgreSQL on `127.0.0.1:55432`.

## Runtime

```text
# PostgreSQL
# DATABASE_URL=postgres://postgres:goshikq@127.0.0.1:55432/goshikq

scripts/with-msvc.ps1 cargo +stable-x86_64-pc-windows-msvc build -p goshikq-server
$env:DATABASE_URL="postgres://postgres:goshikq@127.0.0.1:55432/goshikq"
$env:GOSHIKQ_BIND="127.0.0.1:7400"
$env:GOSHIKQ_AUTH_MODE="none"
.\target\debug\goshikq-server.exe
```

On ARM64 Windows, compile the x86_64 target as above. Native ARM64 `link.exe` is not used.

## Studio

```text
cd apps/studio
bun install
bun run dev
# http://127.0.0.1:3000
```

## Python

What you install: `goshikq-ai` 1.0.1, the SDK. It is not the runtime.

```text
pip install goshikq-ai==1.0.1
```

Package page: https://pypi.org/project/goshikq-ai/1.0.1/ . CPython 3.11–3.14. Start `goshikq-server` first. A clone can still use `python -m pip install -e sdk/python`. `Runtime.run_sync` prints a status and a verification status. `VERIFIED` requires a goal predicate, not a successful tool return. The published 1.0.1 artifact does not change when this repository changes.

Troubleshooting: an import error means the package was not installed. A connection error means `goshikq-server` is not reachable at `GOSHIKQ_RUNTIME_URL` (default `http://127.0.0.1:7400`). `COMPLETED` without `VERIFIED` means the goal predicate did not accept the snapshot.

## TypeScript / JavaScript

What you install: `@goshikq/sdk` 1.0.1. Node.js 20+ or Bun. ESM only. It is not the runtime.

```text
npm install @goshikq/sdk@1.0.1
```

Package page: https://www.npmjs.com/package/@goshikq/sdk/v/1.0.1 . Use that version page. A clone can still build from source:

```text
cd sdk/typescript
bun install
bun run build
```

A clean consumer imports the published JavaScript:

```javascript
import { Agent, Goal, Runtime } from "@goshikq/sdk";
```

CommonJS `require()` is not supported. The published 1.0.1 tarball does not change when this repository changes.

Troubleshooting: `Cannot find module` after a source checkout means `bun run build` has not produced `dist/`. `require()` fails because the package is ESM only.

## Rust / CLI

What you install: the v1.0.1 GitHub Release binaries `goshikq` and `goshikq-server`.

```text
powershell -ExecutionPolicy Bypass -File scripts/install.ps1 -Version v1.0.1
sh scripts/install.sh --version v1.0.1
```

crates.io publication is not part of this release. Workspace crates set `publish = false`. They use path dependencies and are not a stable external Rust library.

Troubleshooting: a SHA256 mismatch means the download is discarded; do not bypass the check. Windows ARM64 prints an experimental warning and is not a supported production platform. `install.sh` is for macOS and Linux.

## Three-minute offline quickstart

1. Start Postgres and `goshikq-server` as above.
2. `python examples/hello-agent/main.py`
3. Open Studio Executions and confirm `VERIFIED`.
