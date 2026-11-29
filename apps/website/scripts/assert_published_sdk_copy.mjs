import { existsSync, readdirSync, readFileSync } from "node:fs";
import { join, resolve } from "node:path";

const dist = resolve("dist");
if (!existsSync(dist)) {
  console.error("missing dist/");
  process.exit(1);
}

const forbidden = [
  "not on PyPI yet",
  "not on npm yet",
  "They are not on PyPI or npm",
  "Nothing is published to PyPI or npm",
  "Install a built wheel, then run this file",
];
const required = [
  "pip install goshikq-ai==1.0.1",
  "npm install @goshikq/sdk@1.0.1",
  "--version v1.0.1",
  "-Version v1.0.1",
];

const files = readdirSync(dist, { recursive: true })
  .map(String)
  .filter((name) => name.endsWith(".html"));
let failed = false;

for (const name of files) {
  const html = readFileSync(join(dist, name), "utf8");
  for (const phrase of forbidden) {
    if (html.includes(phrase)) {
      console.error(`${name} contains obsolete SDK copy: ${phrase}`);
      failed = true;
    }
  }
}

for (const page of ["index.html", join("download", "index.html")]) {
  const path = join(dist, page);
  if (!existsSync(path)) {
    console.error(`missing ${page}`);
    failed = true;
    continue;
  }
  const html = readFileSync(path, "utf8");
  for (const phrase of required) {
    if (!html.includes(phrase)) {
      console.error(`${page} is missing ${phrase}`);
      failed = true;
    }
  }
}

if (failed) process.exit(1);
console.log(`published SDK copy ok: ${files.length} HTML files`);
