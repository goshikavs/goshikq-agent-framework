# Upgrade and migration

Goshikq `v1.0.1` is the published GitHub Release (tag commit `0de6528dd8f7f8ee64071332122db3bf0cfb8598`). `v1.0.0` remains published (commit `83bc8e71edf46a20986f2380309e3d74d0ff3ab9`). `v1.0.0-rc.1` is superseded because it shipped `jsonwebtoken` 9.3.1. `v1.0.0-rc.2` remains published. Install `v1.0.1` for new machines.

## Database

Migrations are additive and run on `goshikq-server` startup (or `--migrate-only`).

| Version | File | Notes |
| --- | --- | --- |
| v0.1–v0.8 | `0001`–`0006` | Core, recovery, evidence, multi-agent, workflows |
| v0.9 | `0007_tenancy.sql` | Members, API keys, security events |
| v0.9.1 | `0008_retention.sql` | Index for admin retention purge |

Restore from `pg_dump` before applying a new binary if you need a rollback path (`docs/deployment/backup-restore.md`).

## Configuration

New in v0.9.1 (all optional except when `GOSHIKQ_AUTH_MODE=oidc`):

- `GOSHIKQ_OIDC_JWKS_URL` (required for production OIDC; HMAC test mode is loopback-only)
- `GOSHIKQ_OIDC_JWKS_CACHE_SECONDS`
- `GOSHIKQ_OTEL_EXPORTER_OTLP_ENDPOINT`
- `GOSHIKQ_OTEL_TRACES_SAMPLER_ARG`
- `POST /api/v1/admin/retention/purge` (owner)

## SDKs

The published packages are `goshikq-ai` 1.0.1 and `@goshikq/sdk` 1.0.1. An SDK install does not start the runtime.

```bash
pip install goshikq-ai==1.0.1
npm install @goshikq/sdk@1.0.1
```

A source checkout can still build a local wheel or tarball when validating that checkout. That local file is not a substitute for the published 1.0.1 packages:

```bash
python -m build --wheel sdk/python
pip install dist/goshikq_ai-*.whl
bun pm pack   # in sdk/typescript
```
