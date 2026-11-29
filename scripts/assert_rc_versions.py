#!/usr/bin/env python3
"""Require published v1.0.1 install targets and unchanged installer-script defaults.

Public downloads, PyPI, and npm point at 1.0.1. The checksum-pinned installer
scripts still default to v1.0.0 when no version is passed. rc.1 and rc.2 stay published.
"""

from __future__ import annotations

import json
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARGO = "1.0.1"
NPM = "1.0.0"
SDK_NPM = "1.0.1"
PY = "1.0.1"
PUBLIC_TAG = "v1.0.1"
PUBLIC_COMMIT = "0de6528dd8f7f8ee64071332122db3bf0cfb8598"
PUBLIC_HASHES = {
    "goshikq-1.0.1-linux-amd64.tar.gz": "71fab88cd1dc944cd8ca43e9ed91f4340cf7a112101ca5def5c4d9335e638bae",
    "goshikq-1.0.1-linux-arm64.tar.gz": "e767393b5a6b22bfeda3d2ddd7210371e4f6a769c69adf3ece4ac72996e54c5f",
    "goshikq-1.0.1-macos-amd64.tar.gz": "3cb7b7609f02acff79330711f78aba7b5500befa058fc92d3cf5be3cbd5f566b",
    "goshikq-1.0.1-macos-arm64.tar.gz": "99f8f48121351b5bfe95a051aa68dfcc69d1874493d6c54a710ba4564b69a199",
    "goshikq-1.0.1-windows-amd64.zip": "63aeedf505f592f1c3bbcbbbc4a61c2880403a53f07301ddd475a22d50c551c8",
    "goshikq-1.0.1-windows-arm64.zip": "211568f7303d3e044df8fcdc5847eb9eb727f771f58ec7feb2facf0d28fa5fb5",
}

errors: list[str] = []


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def check(cond: bool, msg: str) -> None:
    if not cond:
        errors.append(msg)


def cargo_workspace_version() -> str:
    data = tomllib.loads(read(ROOT / "Cargo.toml"))
    return data["workspace"]["package"]["version"]


def pyproject_version() -> str:
    data = tomllib.loads(read(ROOT / "sdk" / "python" / "pyproject.toml"))
    return data["project"]["version"]


def json_version(path: Path) -> str:
    return json.loads(read(path))["version"]


def check_release_status_and_download_links() -> None:
    """Fail CI if public status or download URLs drift from published v1.0.1."""
    readme = read(ROOT / "README.md")
    check(
        f"releases/tag/{PUBLIC_TAG}" in readme,
        "README.md must link the published v1.0.1 GitHub Release",
    )
    check(
        "**Status:** GitHub **stable** release" in readme and PUBLIC_COMMIT in readme,
        "README.md status line must identify v1.0.1 and its tag commit",
    )
    check("Latest Stable Release: v1.0.1" in readme, "README.md must lead with Latest Stable Release: v1.0.1")
    check("0.1.0-alpha" not in readme, "README.md must not advertise 0.1.0-alpha")
    check("Current release: v1.0.0-rc.2" not in readme, "README.md must not name rc.2 as the current release")
    check("pip install goshikq-ai==1.0.1" in readme, "README.md must show the PyPI install command")
    check("npm install @goshikq/sdk@1.0.1" in readme, "README.md must show the npm install command")
    check("https://pypi.org/project/goshikq-ai/1.0.1/" in readme, "README.md must link goshikq-ai 1.0.1")
    check(
        "https://www.npmjs.com/package/@goshikq/sdk/v/1.0.1" in readme,
        "README.md must link the version-specific npm page",
    )
    check("Rust crates are not on crates.io" in readme, "README.md must keep crates.io unpublished")
    check("Windows ARM64 is experimental" in readme, "README.md must keep Windows ARM64 experimental")
    check("superseded" in readme, "README.md must mark v1.0.0-rc.1 as superseded")
    check("jsonwebtoken" in readme, "README.md must explain the JWT reason rc.1 is superseded")
    check("v1.0.0-rc.2" in readme, "README.md must keep the published rc.2 release in history")

    security = read(ROOT / "SECURITY.md")
    check(
        "Current supported stable version: v1.0.1." in security,
        "SECURITY.md must name v1.0.1 as the supported stable version",
    )
    check(
        "latest public GitHub Release is stable `v1.0.1`" in security,
        "SECURITY.md must identify v1.0.1 as the latest public release",
    )
    check("historical prereleases" in security, "SECURITY.md must classify rc.1 and rc.2 as historical")
    check("superseded" in security, "SECURITY.md must mark v1.0.0-rc.1 as superseded")
    check("v1.0.0-rc.2" in security, "SECURITY.md must keep rc.2 published")

    site = read(ROOT / "apps" / "website" / "src" / "lib" / "site.ts")
    check('version: "1.0.1"' in site, "website SITE.version must be 1.0.1")
    check('pythonVersion: "1.0.1"' in site, "website SITE.pythonVersion must be the published 1.0.1 package")
    check('tsVersion: "1.0.1"' in site, "website SITE.tsVersion must be the published 1.0.1 package")
    check(
        f"releases/tag/{PUBLIC_TAG}" in site,
        "website public download links must point at published v1.0.1",
    )
    check(
        f"releases/download/{PUBLIC_TAG}" in site,
        "website asset base must be releases/download/v1.0.1",
    )
    check(
        "releases/download/v1.0.0-rc.1" not in site,
        "website must not keep v1.0.0-rc.1 as the public download target",
    )
    check(
        "releases/download/v1.0.0-rc.2" not in site,
        "website must not keep v1.0.0-rc.2 as the public download target",
    )
    check('statusLabel: "Stable"' in site, "website must label Stable")
    check("pypi.org/project" not in site, "website SITE must not claim a PyPI URL")

    download = read(ROOT / "apps" / "website" / "src" / "pages" / "download.astro")
    check(PUBLIC_COMMIT in download, "download page must name the v1.0.1 tag commit")
    check("Windows ARM64 is experimental" in download, "download page must keep Windows ARM64 experimental")
    check("stable GitHub Release" in download, "download page must identify the stable release")
    check("superseded" in download, "download page must mark rc.1 as superseded")
    check("v1.0.0-rc.2" in download, "download page must say rc.2 remains published")
    check("releases/download/v1.0.0-rc.1" not in download, "download page must not attach rc.1 archive names as current assets")
    check("releases/download/v1.0.0-rc.2" not in download, "download page must not attach rc.2 archive names as current assets")
    for name, digest in PUBLIC_HASHES.items():
        check(name in download, f"download page must list {name}")
        check(digest in download, f"download page must list SHA256 for {name}")
    check("SHA256SUMS" in download, "download page must link SHA256SUMS")
    check("goshikq-1.0.1.spdx.json" in download, "download page must link the SPDX SBOM")
    check("license-inventory.md" in download, "download page must link the license inventory")
    check("artifact-manifest.json" in download, "download page must link the provenance manifest")

    install_ps1 = read(ROOT / "scripts" / "install.ps1")
    install_sh = read(ROOT / "scripts" / "install.sh")
    check('[string]$Version = "v1.0.0"' in install_ps1, "install.ps1 must default to v1.0.0")
    check('version="v1.0.0"' in install_sh, "install.sh must default to v1.0.0")
    check("v1.0.0-rc.2" not in install_ps1, "install.ps1 must not default to or document rc.2 as current")
    check("v1.0.0-rc.2" not in install_sh, "install.sh must not default to or document rc.2 as current")

    marketing = read(ROOT / "apps" / "website" / "src" / "layouts" / "Marketing.astro")
    check("softwareVersion: SITE.version" in marketing, "structured softwareVersion must follow SITE.version")

    getting = read(ROOT / "apps" / "website" / "src" / "content" / "docs" / "docs" / "getting-started.mdx")
    check(
        "releases/tag/v1.0.1" in getting,
        "getting-started must link published v1.0.1",
    )
    check("pip install goshikq-ai==1.0.1" in getting, "getting-started must show the PyPI command")
    check("npm install @goshikq/sdk@1.0.1" in getting, "getting-started must show the npm command")

    obsolete = (
        "not on PyPI yet",
        "not on npm yet",
        "They are not on PyPI or npm",
        "Nothing is published to PyPI or npm",
        "Install a built wheel, then run this file",
    )
    current_copy = {
        "examples/quickstart/sdk_hello.py": ROOT / "examples" / "quickstart" / "sdk_hello.py",
        "examples/quickstart/hello.mjs": ROOT / "examples" / "quickstart" / "hello.mjs",
        "docs/guides/upgrade.md": ROOT / "docs" / "guides" / "upgrade.md",
        "scripts/package_release.py": ROOT / "scripts" / "package_release.py",
    }
    for label, path in current_copy.items():
        text = read(path)
        for phrase in obsolete:
            check(phrase not in text, f"{label} must not say {phrase!r}")
    py_example = read(current_copy["examples/quickstart/sdk_hello.py"])
    ts_example = read(current_copy["examples/quickstart/hello.mjs"])
    check("pip install goshikq-ai==1.0.1" in py_example, "sdk_hello.py must show the published PyPI command")
    check("GOSHIKQ_RUNTIME_URL" in py_example, "sdk_hello.py must keep the runtime prerequisite")
    check("npm install @goshikq/sdk@1.0.1" in ts_example, "hello.mjs must show the published npm command")
    check("GOSHIKQ_RUNTIME_URL" in ts_example, "hello.mjs must keep the runtime prerequisite")
    upgrade = read(current_copy["docs/guides/upgrade.md"])
    check("pip install goshikq-ai==1.0.1" in upgrade, "upgrade guide must show the published PyPI command")
    check("npm install @goshikq/sdk@1.0.1" in upgrade, "upgrade guide must show the published npm command")
    archive = read(current_copy["scripts/package_release.py"])
    check("pip install goshikq-ai==1.0.1" in archive, "release archive text must show the published PyPI command")
    check("npm install @goshikq/sdk@1.0.1" in archive, "release archive text must show the published npm command")

    changelog = read(ROOT / "CHANGELOG.md")
    check("v1.0.0 — stable GitHub Release" in changelog, "CHANGELOG.md must record v1.0.0 as the stable release")
    check("v1.0.0-rc.2 — GitHub prerelease" in changelog, "CHANGELOG.md must record rc.2 as a GitHub prerelease")
    check(PUBLIC_COMMIT in changelog, "CHANGELOG.md must name the v1.0.1 tag commit")
    check("pip install goshikq-ai==1.0.1" in changelog, "CHANGELOG.md must record the PyPI install command")


def main() -> int:
    check(cargo_workspace_version() == CARGO, f"Cargo.toml workspace.package.version must be {CARGO}")
    check(pyproject_version() == PY, f"sdk/python/pyproject.toml version must be {PY} (PEP 440)")
    check(
        f'__version__ = "{PY}"' in read(ROOT / "sdk" / "python" / "src" / "goshikq_ai" / "_version.py"),
        f"Python _version.py must be {PY}",
    )
    npm_paths = [
        ROOT / "package.json",
        ROOT / "apps" / "studio" / "package.json",
        ROOT / "apps" / "website" / "package.json",
    ]
    for p in npm_paths:
        check(json_version(p) == NPM, f"{p.relative_to(ROOT)} version must be {NPM}")
    sdk_pkg = ROOT / "sdk" / "typescript" / "package.json"
    check(json_version(sdk_pkg) == SDK_NPM, f"sdk/typescript/package.json version must be {SDK_NPM}")
    ts_ver = read(ROOT / "sdk" / "typescript" / "src" / "version.ts")
    check(f'VERSION = "{SDK_NPM}"' in ts_ver, "sdk/typescript/src/version.ts must export 1.0.1")
    cli = read(ROOT / "apps" / "cli" / "src" / "main.rs")
    check("CARGO_PKG_VERSION" in cli, "CLI user-agent must use CARGO_PKG_VERSION")
    check("0.1.0-alpha" not in cli, "CLI must not hardcode 0.1.0-alpha")
    sqlx = tomllib.loads(read(ROOT / "Cargo.toml"))["workspace"]["dependencies"]["sqlx"]
    check(str(sqlx.get("version", "")).startswith("0.9"), "workspace sqlx must be 0.9.x (drops unused 0.8 mysql/sqlite lockfile crates)")
    overrides = json.loads(read(ROOT / "package.json")).get("overrides", {})
    check(overrides.get("dompurify") == "3.4.17", "root package.json must override DOMPurify to 3.4.17 (GHSA-c6gr-qvv4-5v3f)")
    check(overrides.get("postcss") == "8.5.32", "root package.json must override PostCSS to 8.5.32")
    check(overrides.get("hono") == "4.13.16", "root package.json must override hono to 4.13.16")
    check(overrides.get("@hono/node-server") == "2.1.6", "root package.json must override @hono/node-server to 2.1.6")
    check_release_status_and_download_links()
    if errors:
        print("assert_rc_versions failed:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print(f"versions ok: cargo={CARGO} sdk_python={PY} sdk_typescript={SDK_NPM} public_download={PUBLIC_TAG}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
