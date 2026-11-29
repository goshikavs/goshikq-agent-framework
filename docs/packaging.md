# Packaging

Native GitHub Release `v1.0.1`: https://github.com/goshikavs/goshikq-agent-framework/releases/tag/v1.0.1. Python `goshikq-ai` 1.0.1 is on PyPI. TypeScript `@goshikq/sdk` 1.0.1 is on npm. Rust crates are not on crates.io. `v1.0.0` remains published. `v1.0.0-rc.1` remains published and is superseded due to `jsonwebtoken` 9.3.1. `v1.0.0-rc.2` remains published.

## Python (`sdk/python`)

- `pyproject.toml` with hatchling. Published package: `pip install goshikq-ai==1.0.1` (https://pypi.org/project/goshikq-ai/1.0.1/). Public native archives are GitHub Release `v1.0.1`.
- Optional extras: `openai`, `anthropic`, `dev`
- Isolated install (temp venv **outside** the repo): `python -m pytest tests/packaging/test_isolated_install.py`
- Local smoke: `python -m build` then `pip install dist/*.whl` and `python -c "import goshikq_ai"`

## TypeScript (`sdk/typescript`)

- Published ESM package: `npm install @goshikq/sdk@1.0.1` (https://www.npmjs.com/package/@goshikq/sdk/v/1.0.1). The published tarball contains the compiled `dist/` emit.
- `engines.node: >=20`. CommonJS `require()` is not supported.
- Local smoke from a clone: `bun pm pack` then install that tarball. That local pack is not a new npm version.

## Rust runtime

- GitHub Release `v1.0.1`. crates.io is unpublished.
- `GET /health` reports `version`
- Native platforms: see `docs/release/v1.0-supported-platforms.md`. Release-profile archives are built by `.github/workflows/release-candidate.yml`.

## Studio

- `bun run build` in `apps/studio` for a production Next.js build
- Runtime URL: `GOSHIKQ_STUDIO_RUNTIME_URL` or `GOSHIKQ_RUNTIME_URL` (default `http://127.0.0.1:7400`)
- Migrations are additive (`0001`–`0006`); existing databases migrate on server start
