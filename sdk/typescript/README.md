# @goshikq/sdk

TypeScript and JavaScript client for the Goshikq runtime.

[`@goshikq/sdk` 1.0.1](https://www.npmjs.com/package/@goshikq/sdk/v/1.0.1) is published. The stable runtime install is GitHub Release [`v1.0.1`](https://github.com/goshikavs/goshikq-agent-framework/releases/tag/v1.0.1). Use the version-specific npm page above. The published 1.0.1 tarball is immutable. Edits to this file do not change that npm release, including the README that was packed with it.

The package is ESM (`"type": "module"`). Node.js 20 or newer can import it. CommonJS `require()` is not provided. Bun can import the same build. Installing this package does not install or start `goshikq-server`.

## Install

```bash
npm install @goshikq/sdk@1.0.1
```

From this repository:

```bash
cd sdk/typescript
bun install
bun run build
```

## Minimal example

```javascript
import { Agent, Goal, Runtime, MockModel } from "@goshikq/sdk";

const agent = new Agent({
  name: "hello",
  model: new MockModel({ script: [{ content: "done" }] }),
});
const result = await new Runtime(agent).run(new Goal({ description: "Say hello" }));
console.log(result.status, result.verification);
```

`GOSHIKQ_RUNTIME_URL` defaults to `http://127.0.0.1:7400`. A completed run is not `VERIFIED` unless the goal predicate accepts authoritative state.

Apache-2.0. See the repository `LICENSE`.
