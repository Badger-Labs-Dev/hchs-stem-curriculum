#!/usr/bin/env node
// Print a local HTML file to PDF with Chromium DevTools Protocol so custom
// running headers/footers, page numbers, tagged PDF, and document outlines are
// available. Config JSON path is passed as argv[2]:
// {chromium, htmlPath, outPath, headerLeft, headerRight, footerLeft, footerRight}

import { spawn } from "node:child_process";
import fs from "node:fs/promises";

const cfg = JSON.parse(await fs.readFile(process.argv[2], "utf8"));

function esc(s) {
  return String(s ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

const headerTemplate = `
<div style="width:100%; padding:0 0.78in; font-family:'Liberation Sans',Arial,sans-serif; font-size:7.6pt; color:#4f6071; display:flex; justify-content:space-between; align-items:center;">
  <span style="white-space:nowrap; overflow:hidden; text-overflow:ellipsis; max-width:62%;">${esc(cfg.headerLeft)}</span>
  <span style="white-space:nowrap; overflow:hidden; text-overflow:ellipsis; text-align:right; max-width:36%;">${esc(cfg.headerRight)}</span>
</div>`;

const footerTemplate = `
<div style="width:100%; padding:0 0.78in; font-family:'Liberation Sans',Arial,sans-serif; font-size:7.4pt; color:#4f6071; display:flex; justify-content:space-between; align-items:center;">
  <span style="white-space:nowrap; overflow:hidden; text-overflow:ellipsis; max-width:78%;">${esc(cfg.footerLeft)}</span>
  <span style="white-space:nowrap;">Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>
</div>`;

const chrome = spawn(
  cfg.chromium,
  [
    "--headless",
    "--no-sandbox",
    "--disable-gpu",
    "--disable-dev-shm-usage",
    "--disable-background-networking",
    "--no-first-run",
    "--hide-scrollbars",
    "--remote-debugging-port=0",
    `--user-data-dir=${cfg.profileDir}`,
    cfg.url,
  ],
  { stdio: ["ignore", "ignore", "pipe"] },
);

let stderr = "";
const wsUrl = await new Promise((resolve, reject) => {
  const timer = setTimeout(() => {
    reject(new Error("timed out waiting for Chromium DevTools endpoint: " + stderr.slice(-800)));
  }, 30000);
  chrome.stderr.on("data", (chunk) => {
    stderr += chunk.toString();
    const match = stderr.match(/DevTools listening on (ws:\/\/\S+)/);
    if (match) {
      clearTimeout(timer);
      resolve(match[1]);
    }
  });
  chrome.on("exit", (code) => {
    clearTimeout(timer);
    reject(new Error(`Chromium exited before DevTools was ready (code ${code}): ${stderr.slice(-800)}`));
  });
});

const portMatch = wsUrl.match(/^ws:\/\/([^/]+):(\d+)\//);
if (!portMatch) throw new Error(`Could not parse DevTools URL: ${wsUrl}`);

let pageWsUrl = null;
for (let attempt = 0; attempt < 100 && !pageWsUrl; attempt += 1) {
  try {
    const resp = await fetch(`http://${portMatch[1]}:${portMatch[2]}/json/list`);
    const targets = await resp.json();
    const page = targets.find((t) => t.type === "page");
    if (page?.webSocketDebuggerUrl) pageWsUrl = page.webSocketDebuggerUrl;
  } catch {
    // Chromium not ready yet.
  }
  if (!pageWsUrl) await new Promise((r) => setTimeout(r, 100));
}
if (!pageWsUrl) {
  chrome.kill("SIGTERM");
  throw new Error("Could not find Chromium page target");
}

const ws = new WebSocket(pageWsUrl);
await new Promise((resolve, reject) => {
  ws.addEventListener("open", resolve, { once: true });
  ws.addEventListener("error", () => reject(new Error("CDP websocket error")), { once: true });
});

let nextId = 0;
const pending = new Map();
ws.addEventListener("message", (ev) => {
  const msg = JSON.parse(ev.data.toString());
  if (msg.id && pending.has(msg.id)) {
    const { resolve, reject } = pending.get(msg.id);
    pending.delete(msg.id);
    if (msg.error) reject(new Error(`${msg.error.message} (${JSON.stringify(msg.error)})`));
    else resolve(msg.result);
  }
});

function cdp(method, params = {}) {
  const id = ++nextId;
  return new Promise((resolve, reject) => {
    pending.set(id, { resolve, reject });
    ws.send(JSON.stringify({ id, method, params }));
  });
}

try {
  await cdp("Runtime.enable");
  for (let i = 0; i < 100; i += 1) {
    const r = await cdp("Runtime.evaluate", {
      expression: "document.readyState",
      returnByValue: true,
    });
    if (r.result?.value === "complete") break;
    await new Promise((res) => setTimeout(res, 100));
  }
  await new Promise((res) => setTimeout(res, 250));

  const pdf = await cdp("Page.printToPDF", {
    printBackground: true,
    preferCSSPageSize: true,
    displayHeaderFooter: true,
    headerTemplate,
    footerTemplate,
    generateTaggedPDF: true,
    generateDocumentOutline: true,
  });
  if (!pdf?.data) throw new Error("Page.printToPDF returned no data");
  await fs.writeFile(cfg.outPath, Buffer.from(pdf.data, "base64"));
} finally {
  try {
    ws.close();
  } catch {}
  chrome.kill("SIGTERM");
  await new Promise((r) => setTimeout(r, 150));
  if (chrome.exitCode === null) chrome.kill("SIGKILL");
}
