#!/usr/bin/env node
// shoot.mjs: screenshot a page at 390, 768 and 1280 px (Chromium via Playwright).
//   node shoot.mjs <url or file.html> <out-dir>
// Writes <out-dir>/w390.png, w768.png, w1280.png. Exit 1 if Playwright is missing.
import path from 'path';
import fs from 'fs';
import { createRequire } from 'module';
import { execSync } from 'child_process';

const [target, out] = process.argv.slice(2);
if (!target || !out) { console.error('usage: node shoot.mjs <url or file.html> <out-dir>'); process.exit(1); }
let pw = null;
for (const base of [process.cwd() + '/', ...(process.env.NODE_PATH || '').split(path.delimiter).filter(Boolean).map(p => p + '/')]) {
  try { pw = createRequire(base)('playwright'); break; } catch {}
}
if (!pw) { try { pw = createRequire(execSync('npm root -g').toString().trim() + '/')('playwright'); } catch {} }
if (!pw) { console.error('shoot.mjs: Playwright is not installed here. Ask before installing it.'); process.exit(1); }
fs.mkdirSync(out, { recursive: true });
const url = /^[a-z]+:\/\//i.test(target) ? target : 'file://' + path.resolve(target);
const browser = await pw.chromium.launch();
for (const w of [390, 768, 1280]) {
  const page = await browser.newPage({ viewport: { width: w, height: 900 } });
  await page.goto(url);
  await page.screenshot({ path: path.join(out, `w${w}.png`), fullPage: true });
  await page.close();
}
await browser.close();
console.log(`wrote ${out}/w390.png w768.png w1280.png`);
