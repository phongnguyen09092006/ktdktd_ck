// Run with Node 22+ and marked, playwright, Chrome. Local KaTeX is preferred.
// Example: npm install --no-save marked@17 playwright katex@0.16.11
//          node scripts/build_pdf.mjs
import assert from "node:assert/strict";
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = fileURLToPath(new URL("../", import.meta.url));
const require = createRequire(import.meta.url);
// Also support Node distributions with packages in their own node_modules directory.
const resolve = (name) => require.resolve(name, { paths: [root, dirname(dirname(process.execPath))] });
const { marked } = await import(pathToFileURL(resolve("marked")).href);
const { chromium } = require(resolve("playwright"));
const chrome = process.env.CHROME_PATH || "C:/Program Files/Google/Chrome/Application/chrome.exe";
const name = "02_Bai_Tap_MCQ";
const source = readFileSync(join(root, name + ".md"), "utf8").replace(/\r\n?/g, "\n");
const escape = (s) => s.replaceAll("&", "&amp;").replaceAll("<", "&lt;")
  .replaceAll(">", "&gt;").replaceAll('"', "&quot;");

// Protect TeX before Markdown can interpret underscores, backslashes or pipes.
const formulas = [];
const md = source.replace(/\$\$([\s\S]+?)\$\$|\$([^$\n]+)\$/g, (_, block, inline) => {
  const expr = block ? block.replace(/^> ?/gm, "").trim() : inline.trim();
  formulas.push({ expr, displayMode: Boolean(block) });
  return `MEFORMULA${formulas.length - 1}END`;
}).replace(/^---$/gm, "");
assert(!md.includes("$"), "Unpaired math delimiter");
const inline = (text) => marked.parseInline(text.trim(), { async: false })
  .replace(/MEFORMULA(\d+)END/g, '<span data-math="$1"></span>');
const figures = new Set();
function paragraph(line) {
  const image = /^!\[([^\]]+)\]\((figures\/[a-z0-9_]+\.svg)\)$/.exec(line);
  if (image) {
    const [, alt, src] = image;
    assert(!figures.has(src), `Duplicate image ${src}`);
    figures.add(src);
    // Independent SVG documents keep their own marker IDs and vector geometry.
    const bytes = readFileSync(join(root, src)).toString("base64");
    return `<figure><img src="data:image/svg+xml;base64,${bytes}" alt="${escape(alt)}" data-src="${src}">
      <figcaption>${escape(alt)}</figcaption></figure>`;
  }
  if (line.startsWith("- ")) return `<p class="bullet">${inline(line.slice(2))}</p>`;
  return `<p>${inline(line)}</p>`;
}
function prose(text) {
  return text.split("\n").map((s) => s.replace(/^> ?/, "").trim()).filter(Boolean).map(paragraph).join("");
}
function unit(id, kind, content, label) {
  return `<section id="${id}" class="unit ${kind}" data-label="${escape(label)}">${content}</section>`;
}
function tocLink(id, label, title) {
  return `<a href="#${id}"><b>${label}</b><span>${escape(title)}</span><strong></strong></a>`;
}

const [body, answers] = md.split(/^# (?=PHẦN ĐÁP ÁN)/m);
const [intro, ...topics] = body.trim().split(/^## Dạng /m);
const [title, summary, tocTitle, entriesText] = intro.trim().split(/\n\n+/);
const [heading, course] = title.slice(2).split(" — ");
const entries = entriesText.split("\n");
const [answerTitle, key, references, details] = answers.trim().split(/^## /m);
const [keyTitle, , , ...rows] = key.trim().split("\n").filter(Boolean);
const [refTitle, ...refLines] = references.trim().split("\n").filter(Boolean);
const [detailTitle, ...solutions] = details.trim().split(/\n(?=- \*\*Câu )/);
assert.equal(topics.length, 12);
assert.equal(entries.length, 12);
assert.equal(rows.length, 12);
assert.equal(refLines.length, 24);
assert.equal(solutions.length, 120);
const toc = entries.map((entry, i) => {
  const match = /^\d+\. \*\*Dạng (\d+):\*\* (.+) \*\(2 mẫu \+ 10 tự luyện\)\*$/.exec(entry);
  assert(match && Number(match[1]) === i + 1, entry);
  return tocLink(`topic-${i + 1}`, `Dạng ${i + 1}`, match[2]);
}).join("");
const cover = unit("contents", "cover", `<h1>${escape(heading)}</h1><div class="course">${escape(course)}</div>
  <div class="summary">${prose(summary)}</div>
  <h2>${escape(tocTitle.slice(3))}</h2><p>Mỗi dạng gồm 2 bài giải mẫu và 10 câu tự luyện.</p>
  <nav>${toc}${tocLink("answers", "Đáp án", keyTitle)}${tocLink("refs", "Nguồn", refTitle)}
  ${tocLink("solution-1", "Lời giải", detailTitle.trim())}</nav>`, "Mục lục");

const questions = [];
const keys = new Map();
for (const [i, topic] of topics.entries()) {
  const [topicTitle, method, samples, practice] = topic.trim().split(/^### /m);
  const label = `Dạng ${i + 1}`;
  const [methodTitle, ...steps] = method.trim().split("\n");
  questions.push(unit(`topic-${i + 1}`, "method",
    `<h2>Dạng ${escape(topicTitle.trim())}</h2><h3>${escape(methodTitle)}</h3>${prose(steps.join("\n"))}`, label));
  for (const [group, sample] of [[samples, true], [practice, false]]) {
    const [section, ...blocks] = group.trim().split(/\n(?=\*\*(?:Mẫu|Câu) \d)/);
    assert.equal(blocks.length, sample ? 2 : 10, label);
    for (const [idx, block] of blocks.entries()) {
      const [task, solution] = block.split(/\n(?=> \*\*Lời giải mẫu:)/);
      const [stem, ...choices] = task.trim().split(/\n(?=[A-D]\. )/);
      const id = sample ? `${i + 1}.${idx + 1}` : String(i * 10 + idx + 1);
      const code = sample ? `Mẫu ${id}` : `Câu ${id}`;
      assert(stem.startsWith(`**${code}.**`), code);
      assert.equal(choices.length, 4, code);
      const options = choices.map((s, j) => {
        const letter = "ABCD"[j];
        assert(s.startsWith(letter + ". "), code);
        return `<div class="choice"><b>${letter}.</b><span>${inline(s.slice(3))}</span></div>`;
      }).join("");
      const head = idx === 0 ? `<h3>${escape(section.trim())}</h3>` : "";
      questions.push(unit(`${sample ? "sample" : "q"}-${id}`, "question",
        `${head}<div class="stem">${prose(stem)}</div><div class="choices">${options}</div>`, label));
      if (sample) {
        assert(solution && /> \*\*Đáp án: [ABCD]\*\*\s*$/.test(solution), code);
        keys.set(id, solution.match(/\*\*Đáp án: ([ABCD])\*\*/)[1]);
        const text = solution.replace(/^> \*\*Lời giải mẫu:\*\*\s*/, "");
        questions.push(unit(`worked-${id}`, "worked",
          `<blockquote><h4>Lời giải mẫu · ${code}</h4>${prose(text)}</blockquote>`, label));
      } else assert(!solution, code);
    }
  }
}

const quick = rows.map((row, i) => {
  const [topic, range, values] = row.slice(1, -1).split("|").map((s) => s.trim());
  const cells = [...values.matchAll(/\*\*(\d+):\*\* ([A-D])/g)];
  assert.equal(cells.length, 10, range);
  const links = cells.map(([, id, answer], j) => {
    assert.equal(Number(id), i * 10 + j + 1);
    keys.set(id, answer);
    return `<td><a href="#solution-${id}"><small>${id}</small> ${answer}</a></td>`;
  }).join("");
  return `<tr><th>${escape(topic)}</th><td>${escape(range)}</td>${links}</tr>`;
}).join("");
const keyPage = unit("answers", "key", `<h1>${escape(answerTitle.trim())}</h1><h2>${escape(keyTitle)}</h2>
  <p>Chọn số câu trong bảng để đến lời giải tương ứng.</p>
  <table><thead><tr><th>Dạng</th><th>Câu hỏi</th><th colspan="10">Đáp án</th></tr></thead><tbody>${quick}</tbody></table>`, "Đáp án");
const refRows = refLines.map((line) => {
  const fields = /^- \*\*Mẫu (\d+\.\d+) — Đáp án: ([A-D])\*\* \*\(Độ khó: ([^)]+)\)\* — \*\*\[Nguồn: (.+)\]\*\*$/.exec(line);
  assert(fields, line);
  const [, id, answer, level, src] = fields;
  assert.equal(keys.get(id), answer, id);
  return `<tr><th><a href="#sample-${id}">Mẫu ${id}</a></th><td>${answer}</td><td>${escape(level)}</td><td>${escape(src)}</td></tr>`;
}).join("");
const refPage = unit("refs", "refs", `<h2>${escape(refTitle)}</h2><table>
  <thead><tr><th>Bài mẫu</th><th>Đáp án</th><th>Độ khó</th><th>Nguồn</th></tr></thead><tbody>${refRows}</tbody></table>`, "Nguồn đối chiếu");
const explanations = solutions.map((item, i) => {
  const [line, ...extra] = item.trim().split("\n");
  const fields = /^- \*\*Câu (\d+) \(Dạng (\d+)\) — Đáp án: ([A-D])\*\* \*\(Độ khó: ([^)]+)\)\* — (.+) — \*\*\[Nguồn: (.+)\]\*\*$/.exec(line);
  assert(fields, line.slice(0, 70));
  const [, id, topic, answer, level, text, src] = fields;
  assert.equal(Number(id), i + 1);
  assert.equal(keys.get(id), answer, id);
  const heading = i === 0 ? `<h2>${escape(detailTitle.trim())}</h2>` : "";
  return unit(`solution-${id}`, "explanation", `${heading}
    <h4><a href="#q-${id}">Câu ${id} (Dạng ${topic})</a> — Đáp án: ${answer} <span>Độ khó: ${escape(level)}</span></h4>
    <p>${inline(text)}</p>${prose(extra.join("\n"))}<div class="source">Nguồn: ${escape(src)}</div>`, `Lời giải · Dạng ${topic}`);
});
assert.equal(figures.size, 62);

const css = `
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
:root { --ink:#14283f; --navy:#163859; --blue:#155299; --rule:#c7d5e4; --soft:#f2f6fa; }
body { margin: 0; color: var(--ink); font: 10pt/1.38 'Segoe UI', Arial, sans-serif; print-color-adjust:exact; }
#flow, .page-body { width:179mm; }
.sheet { position:relative; width:210mm; height:296.5mm; padding:15.5mm; break-after:page; }
.sheet:last-child { break-after:auto; }
.page-body { display:flex; flex-direction:column; height:265mm; gap:var(--gap, 4mm); }
header, footer { position:absolute; left:15.5mm; right:15.5mm; display:flex; align-items:center;
  justify-content:space-between; color:#4c637e; font-size:8.3pt; }
header { top:7mm; padding-bottom:1.7mm; border-bottom:.3mm solid var(--rule); }
header b { color:var(--navy); font-weight:650; letter-spacing:.3pt; }
footer { bottom:6.5mm; border-top:.24mm solid var(--rule); padding-top:1.6mm; }
footer span { font-variant-numeric:tabular-nums; }
.unit { display:flow-root; flex:none; break-inside:avoid; }
h1,h2,h3,h4,p,blockquote,figure { margin:0; }
h1,h2,h3,h4 { line-height:1.3; break-after:avoid; color:var(--navy); }
h1 { font-size:17pt; margin:2mm 0 6mm; }
h2 { font-size:13pt; background:var(--soft); border-left:1.1mm solid var(--navy); padding:2mm 3mm; margin-bottom:3mm; }
h3 { font-size:11.3pt; margin-bottom:1.9mm; color:var(--blue); }
h4 { font-size:10.4pt; margin-bottom:1.4mm; }
strong, b { color:var(--navy); }
p + p { margin-top:1mm; }
code { color:#112f53; font: 0.95em Consolas, monospace; overflow-wrap:anywhere; }
a { color:inherit; text-decoration:none; }
.bullet { position:relative; padding-left:4.2mm; }
.bullet::before { content:'•'; position:absolute; left:.7mm; color:var(--blue); }
.cover h1 { font-size:21pt; margin:4mm 0 1.2mm; }
.course { font-weight:600; color:var(--blue); font-size:13pt; padding-bottom:4mm; border-bottom:.7mm solid var(--navy); }
.summary { margin:4mm 0 6mm; }
.cover h2 { margin-bottom:2mm; }
nav { margin-top:3mm; }
nav a { display:grid; align-items:center; grid-template-columns:21mm 1fr 10mm; border-bottom:.2mm solid var(--rule); min-height:11.5mm; font-size:10pt; }
nav a:nth-last-child(3) { border-top:.55mm solid var(--navy); }
nav strong { text-align:right; color:var(--blue); font-variant-numeric:tabular-nums; }
.stem p:first-child > strong:first-child { color:var(--navy); font-size:1.05em; }
.choices { display:grid; gap:1.4mm 5mm; padding-left:2.3mm; margin-top:1.8mm; }
.choices.paired { grid-template-columns:repeat(2,minmax(0,1fr)); }
.choice { display:grid; grid-template-columns:6mm minmax(0,1fr); align-items:baseline; }
.choice b { color:var(--navy); }
blockquote { background:#f4f7fa; border-left:.8mm solid #547899; padding:2.4mm 3mm; font-size:9.8pt; break-inside:avoid; }
blockquote > p:last-child { margin-top:2mm; }
.explanation { font-size:9.8pt; position:relative; }
.explanation h4 span { margin-left:2mm; font-size:9pt; font-weight:400; color:#4d647d; }
.explanation + .explanation::before { content:''; position:absolute; top:calc(var(--gap) / -2); left:0; right:0; border-top:.22mm solid var(--rule); }
.source { font-size:8.7pt; color:#47617d; margin-top:1.6mm; }
figure { break-inside:avoid; margin:2.4mm auto; text-align:center; }
figure img { display:block; margin:auto; width:auto; height:auto; max-width:100%; max-height:98mm;
  border:.22mm solid var(--rule); background:white; }
figcaption { font-size:8.8pt; color:#465e79; margin-top:1.1mm; }
.katex { font-size:1.06em; color:#101c2e; }
.katex-display { margin:1.5mm 0; }
[data-math].display { display:block; }
table { width:100%; border-collapse:collapse; font-size:9.3pt; font-variant-numeric:tabular-nums; margin-top:4mm; }
th, td { border-bottom:.2mm solid var(--rule); text-align:center; }
thead th { background:var(--navy); color:white; }
tbody th { color:var(--navy); }
tbody tr:nth-child(even) { background:var(--soft); }
.key table { font-size:10.2pt; }
.key th, .key td { padding:5mm .5mm; }
.key td:nth-child(n+3) { font-weight:700; color:var(--navy); }
.key small { color:#47617d; font-weight:400; font-size:8.6pt; }
.refs th, .refs td { padding:2.15mm 1.2mm; }
.refs tr > :last-child { text-align:left; }
`;

// Measure in Chromium after loading all the fonts used by the actual formulas.
async function typeset(expressions) {
  const math = [...document.querySelectorAll("[data-math]")];
  if (math.length !== expressions.length || new Set(math.map((el) => el.dataset.math)).size !== math.length) {
    throw new Error(`Expected ${expressions.length} distinct expressions, got ${math.length}`);
  }
  for (const el of math) {
    const { expr, displayMode } = expressions[Number(el.dataset.math)];
    el.classList.toggle("display", displayMode);
    window.katex.render(expr, el, { displayMode, output:"html", strict:false, throwOnError:true });
  }
  await Promise.all([...document.images].map((image) => image.decode()));
  document.body.getBoundingClientRect();
  await document.fonts.ready;
  if (!document.fonts.check("12pt KaTeX_Main") || [...document.fonts].some((f) => f.status === "error")) {
    throw new Error("Failed to load KaTeX fonts");
  }
  const images = [...document.images];
  if (images.length !== 62 || images.some((im) => !im.complete || !im.naturalWidth || !im.naturalHeight)) {
    throw new Error("Invalid or missing figures");
  }
  if (document.querySelector(".katex-error") || /\$|MEFORMULA|!\[.+\]\(figures\//.test(document.body.innerText)) {
    throw new Error("Unrendered Markdown or math");
  }
  return { formulas: math.length, displays: document.querySelectorAll(".katex-display").length,
    images: images.length, katex: window.katex.version };
}

function paginate() {
  const px = 96 / 25.4;
  const max = 265 * px - 2;
  const gap = 3.3 * px;
  const flow = document.getElementById("flow");
  const groups = [...flow.children];
  for (const choices of flow.querySelectorAll(".choices")) {
    const limit = (choices.clientWidth - 14 * px) / 2;
    const fits = [...choices.querySelectorAll(".choice > span")].every((el) => {
      const range = document.createRange();
      range.selectNodeContents(el);
      return range.getBoundingClientRect().width < limit;
    });
    choices.classList.toggle("paired", fits);
  }
  // Keep full question blocks and worked answers together. Balance the unused
  // space over adjacent pages instead of stranding a heading or a short last page.
  const heights = new Map(groups.map((el) => [el, el.getBoundingClientRect().height]));
  // Shorten only diagrams wide enough to stay legible, and only on pages that need it.
  const flexibility = new Map(groups.map((el) => {
    const img = el.querySelector("img");
    if (!img) return [el, 0];
    const box = img.getBoundingClientRect();
    const minWidth = Math.max(138 * px, box.width * .79);
    return [el, Math.max(0, box.height * (1 - minWidth / box.width))];
  }));
  for (const [el, height] of heights) {
    if (height > max) throw new Error(`${el.id} needs ${(height / px).toFixed(1)} mm`);
  }
  function pack(items) {
    const cost = Array(items.length + 1).fill(Infinity);
    const next = [];
    cost[items.length] = 0;
    for (let start = items.length - 1; start >= 0; start--) {
      let used = 0;
      let flexible = 0;
      for (let end = start; end < items.length; end++) {
        used += heights.get(items[end]) + (end > start ? gap : 0);
        flexible += flexibility.get(items[end]);
        if (used - flexible > max) break;
        const following = items[end + 1];
        const split = following?.classList.contains("worked") ? .11 : 0;
        const section = following?.classList.contains("method") ? -.06 : 0;
        const slack = Math.max(0, max - used) / max;
        const reduction = Math.max(0, used - max) / (flexible || 1);
        const value = .46 + slack ** 2 + .08 * reduction ** 2 + split + section + cost[end + 1];
        if (value < cost[start]) {
          cost[start] = value;
          next[start] = end + 1;
        }
      }
    }
    const pages = [];
    for (let pos = 0; pos < items.length; pos = next[pos]) {
      if (!next[pos]) throw new Error(`Cannot paginate ${items[pos].id}`);
      pages.push(items.slice(pos, next[pos]));
    }
    return pages;
  }
  const startKey = groups.indexOf(document.getElementById("answers"));
  const pages = [[groups[0]], ...pack(groups.slice(1, startKey)), [groups[startKey]],
    [groups[startKey + 1]], ...pack(groups.slice(startKey + 2))];
  const figurePages = {};
  const pageNumbers = new Map();
  pages.forEach((items, i) => {
    const sheet = document.createElement("article");
    sheet.className = "sheet";
    const head = items[0].dataset.label;
    const last = items.at(-1).dataset.label;
    const label = head === last ? head : `${head} – ${last.replace(/^Lời giải · /, "")}`;
    sheet.innerHTML = `<header><b>ME2009 &nbsp; / &nbsp; Kỹ thuật điều khiển tự động</b><span>${label}</span></header>
      <div class="page-body"></div><footer><a href="#contents">Mục lục</a><span>Trang ${i + 1} / ${pages.length}</span></footer>`;
    const body = sheet.querySelector(".page-body");
    const space = max - items.reduce((total, item) => total + heights.get(item), 0);
    if (items.length > 1) {
      const gapSize = Math.max(gap, Math.min(7 * px, space / (items.length - 1)));
      body.style.setProperty("--gap", gapSize + "px");
      const deficit = gap * (items.length - 1) - space;
      if (deficit > 0) {
        const total = items.reduce((sum, item) => sum + flexibility.get(item), 0);
        for (const item of items) {
          if (!flexibility.get(item)) continue;
          const img = item.querySelector("img");
          const cut = deficit * flexibility.get(item) / total;
          img.style.maxHeight = Math.floor(img.getBoundingClientRect().height - cut) + "px";
        }
      }
    }
    body.append(...items);
    document.body.append(sheet);
    for (const item of items) pageNumbers.set(item.id, i + 1);
    for (const img of sheet.querySelectorAll("img")) figurePages[img.dataset.src] = i + 1;
  });
  flow.remove();
  for (const link of document.querySelectorAll("a[href^='#']")) {
    const number = pageNumbers.get(link.hash.slice(1));
    if (!number) throw new Error(`Broken internal link ${link.hash}`);
    if (link.closest("nav")) link.querySelector("strong").textContent = number;
  }
  const troubles = [];
  for (const el of document.querySelectorAll(".page-body, .unit, .choice, .choice > span, p, th, td, .katex-display")) {
    // KaTeX uses invisible vertical struts. Measure the final block edge for page fit.
    const tooTall = el.classList.contains("page-body") &&
      el.lastElementChild.getBoundingClientRect().bottom > el.getBoundingClientRect().bottom + 1;
    if (el.scrollWidth > el.clientWidth + 2 || tooTall) {
      troubles.push([el.closest(".unit")?.id, el.tagName, el.scrollWidth - el.clientWidth,
        el.scrollHeight - el.clientHeight, el.textContent.slice(0, 48)]);
    }
  }
  if (troubles.length) throw new Error(`Layout overflow ${JSON.stringify(troubles.slice(0, 10))}`);
  const fill = [...document.querySelectorAll(".page-body")].map((el) => {
    const box = el.getBoundingClientRect();
    return Math.round(100 * (el.lastElementChild.getBoundingClientRect().bottom - box.top) / box.height);
  });
  return { pages: pages.length, fill, figurePages, answerPage: pageNumbers.get("answers") };
}

function katexDir() {
  try {
    return dirname(resolve("katex"));
  } catch (error) {
    if (error.code === "MODULE_NOT_FOUND") return null;
    throw error;
  }
}

async function build() {
  const local = katexDir();
  const dist = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/";
  const browser = await chromium.launch({ executablePath: chrome, headless: true });
  try {
    const page = await browser.newPage();
    const failures = [];
    page.on("pageerror", (error) => failures.push(error.message));
    page.on("console", (msg) => { if (msg.type() === "error") failures.push(msg.text()); });
    page.on("requestfailed", (req) => failures.push(req.url()));
    page.on("response", (res) => { if (!res.ok()) failures.push(`${res.status()} ${res.url()}`); });
    if (local) {
      await page.route(dist + "**", async (route) => {
        const rel = route.request().url().slice(dist.length);
        if (!/^(?:katex\.min\.(?:css|js)|fonts\/[\w.-]+)$/.test(rel)) return route.abort();
        await route.fulfill({ path: join(local, rel), headers:{ "Access-Control-Allow-Origin":"*" } });
      });
    }
    await page.emulateMedia({ media: "print" });
    await page.setContent(`<!doctype html><html lang="vi"><head><meta charset="utf-8">
      <title>Ngân hàng bài tập MCQ — ME2009</title>
      <link rel="stylesheet" href="${dist}katex.min.css"><style>${css}</style>
      <script src="${dist}katex.min.js"></script></head><body>
      <main id="flow">${[cover, ...questions, keyPage, refPage, ...explanations].join("")}</main>
      </body></html>`, { waitUntil:"load" });
    assert.deepEqual(failures, [], "Check local KaTeX files or CDN connectivity");
    const stats = await page.evaluate(typeset, formulas);
    const layout = await page.evaluate(paginate);
    await page.evaluate(async () => {
      await document.fonts.ready;
      await Promise.all([...document.images].map((img) => img.decode()));
    });
    assert.equal(Object.keys(layout.figurePages).length, 62);
    const pdf = await page.pdf({ format:"A4", preferCSSPageSize:true, printBackground:true, tagged:true, outline:true });
    assert.deepEqual(failures, []);
    writeFileSync(join(root, name + ".pdf"), pdf);
    console.log(`${name}.pdf · ${layout.pages} pages · ${pdf.length} bytes · KaTeX ${stats.katex} (${local ? "local" : "CDN"})`);
    console.log(`${stats.formulas} formulas (${stats.displays} display), ${stats.images} SVGs, answers p. ${layout.answerPage}`);
    if (process.argv.includes("--report")) console.log(JSON.stringify(layout));
  } finally {
    await browser.close();
  }
}

assert(existsSync(chrome), "Set CHROME_PATH to an installed Chrome executable");
await build();
