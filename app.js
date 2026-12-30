/* ME2009 Study Hub — Vanilla JS SPA (zero-build, GitHub Pages ready) */
(() => {
  "use strict";

  const STORAGE_KEY = "me2009_study_v1";
  const DEFAULT_STATE = () => ({
    theme: "light",
    theoryAnswers: {},   // { [qid]: 'A'|'B'|'C'|'D' }
    practiceAnswers: {}, // { [qid]: 'A'|'B'|'C'|'D' }
    bookmarks: {},       // { 't:12': true, 'p:5': true }
    flashcards: {},      // { [id]: 'known'|'review' }
    examHistory: [],     // [{ ts, label, total, correct, score10, elapsedSec }]
  });

  const ICONS = {
    bookmark: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"></path></svg>',
    bookmarkFill: '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"></path></svg>',
    flag: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"></path><line x1="4" y1="22" x2="4" y2="15"></line></svg>',
    prev: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"></polyline></svg>',
    next: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>',
    shuffle: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="16 3 21 3 21 8"></polyline><line x1="4" y1="20" x2="21" y2="3"></line><polyline points="21 16 21 21 16 21"></polyline><line x1="15" y1="15" x2="21" y2="21"></line><line x1="4" y1="4" x2="9" y2="9"></line></svg>',
    reset: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="1 4 1 10 7 10"></polyline><path d="M3.51 15a9 9 0 1 0 2.13-9.36L1 10"></path></svg>',
    clock: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>',
    alert: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>',
    book: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg>',
    calc: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2"></rect><line x1="8" y1="6" x2="16" y2="6"></line><line x1="16" y1="14" x2="16" y2="18"></line><line x1="8" y1="10" x2="8.01" y2="10"></line><line x1="12" y1="10" x2="12.01" y2="10"></line><line x1="16" y1="10" x2="16.01" y2="10"></line></svg>',
    cards: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="18" height="14" rx="2"></rect><path d="M6 2h14a2 2 0 0 1 2 2v12"></path></svg>',
    search: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>',
    check: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>',
    download: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="7 10 12 15 17 10"></polyline><line x1="12" y1="15" x2="12" y2="3"></line></svg>',
    eye: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle></svg>',
  };

  let DATA = null;
  let state = loadState();
  let currentView = "overview";

  // Transient UI state (in-memory)
  const ui = {
    theory: { part: "all", diff: "all", status: "all", order: null, idx: 0 },
    practice: { topicId: 1, tab: "samples", diff: "all", status: "all", idx: 0, sampleShown: {}, samplePicked: {} },
    exam: {
      phase: "setup", // 'setup' | 'running' | 'result'
      theoryPart: "all",
      label: "",
      durationSec: 4200,
      remainingSec: 4200,
      startedAt: 0,
      questions: [], // [{ kind:'t'|'p', data, key }]
      answers: {},   // { [idx]: 'A'|'B'|'C'|'D' }
      flags: {},     // { [idx]: true }
      idx: 0,
      reviewFilter: "all",
      timerId: null,
      lastResult: null,
    },
    flash: { sectionId: "all", status: "all", order: null, idx: 0, flipped: false },
    formulas: { query: "", sectionId: "all", errataOnly: false },
  };

  const mainEl = document.getElementById("main-content");
  const titleEl = document.getElementById("page-title");
  const timerPill = document.getElementById("exam-timer-pill");
  const timerText = document.getElementById("exam-timer-text");

  // ---------- Persistence ----------
  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return DEFAULT_STATE();
      const parsed = JSON.parse(raw);
      return { ...DEFAULT_STATE(), ...parsed };
    } catch {
      return DEFAULT_STATE();
    }
  }
  function saveState() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch {
      // ignore quota/privacy mode errors
    }
  }

  // ---------- Helpers ----------
  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function renderMath(expr, displayMode) {
    if (window.katex && typeof window.katex.renderToString === "function") {
      try {
        return window.katex.renderToString(expr.trim(), {
          displayMode: Boolean(displayMode),
          throwOnError: false,
          strict: false,
        });
      } catch {
        return `<code>${escapeHtml(expr)}</code>`;
      }
    }
    return displayMode
      ? `<div class="math-fallback">${escapeHtml(expr)}</div>`
      : `<code>${escapeHtml(expr)}</code>`;
  }

  function figureSrc(src) {
    const match = /^(?:\.?\/)?(figures\/(?:[a-z0-9_-]+\/)*[a-z0-9_-]+\.svg)$/.exec(src);
    return match ? `./${match[1]}` : "";
  }

  function renderFigure(alt, src) {
    const path = figureSrc(src);
    const label = escapeHtml(alt.trim());
    if (!path || !label) return label;
    return `<figure class="q-figure">` +
      `<button type="button" class="q-figure-btn" data-zoom-src="${path}" data-zoom-alt="${label}" aria-label="Phóng to hình: ${label}">` +
      `<img src="${path}" alt="${label}" loading="lazy" decoding="async"></button>` +
      `<figcaption>${label}</figcaption></figure>`;
  }

  function renderRichText(input, lineBreaks = false) {
    if (!input) return "";
    const tokens = [];
    const stash = (html) => {
      const id = tokens.length;
      tokens.push(html);
      return `\u0000T${id}\u0000`;
    };
    let s = String(input);
    // 1. Inline code
    s = s.replace(/`([^`]+)`/g, (_, code) => stash(`<code>${escapeHtml(code)}</code>`));
    // 2. Display math $$...$$
    s = s.replace(/\$\$([\s\S]+?)\$\$/g, (_, expr) => stash(renderMath(expr, true)));
    // 3. Inline math $...$
    s = s.replace(/(?<!\\)\$([^$\n]+?)(?<!\\)\$/g, (_, expr) => stash(renderMath(expr, false)));
    // 4. Only allow local diagrams outside code and math.
    s = s.replace(/!\[([^\]\n]+)\]\(([^)\n]+)\)/g, (_, alt, src) => stash(renderFigure(alt, src)));
    // 5. Escape remaining HTML
    s = escapeHtml(s);
    // 6. Bold / italic
    s = s.replace(/\*\*([^*]+?)\*\*/g, "<strong>$1</strong>");
    s = s.replace(/(?<!\*)\*([^*\n]+?)\*(?!\*)/g, "<em>$1</em>");
    // Convert prose line breaks before restoring KaTeX, whose SVG paths can span lines.
    if (lineBreaks) s = s.replace(/\n/g, "<br>");
    // 7. Restore tokens
    s = s.replace(/\u0000T(\d+)\u0000/g, (_, i) => tokens[Number(i)]);
    return s;
  }

  function renderParagraphs(input) {
    if (!input) return "";
    return String(input)
      .split(/\n{2,}/)
      .map((chunk) => {
        const trimmed = chunk.trim();
        if (!trimmed) return "";
        if (trimmed.startsWith("$$") && trimmed.endsWith("$$")) {
          return renderRichText(trimmed);
        }
        const html = renderRichText(trimmed, true);
        // Figures are block elements, including when embedded in a line of text.
        return html.includes("<figure ") ? html : `<p>${html}</p>`;
      })
      .join("");
  }

  // A native modal keeps keyboard focus inside the viewer and handles Escape.
  const lightbox = document.createElement("dialog");
  lightbox.className = "figure-lightbox";
  lightbox.setAttribute("aria-label", "Hình phóng to");
  lightbox.innerHTML = `<div class="figure-lightbox-panel">
    <button type="button" class="figure-lightbox-close" aria-label="Đóng hình" autofocus>×</button>
    <img alt="">
  </div>`;
  document.body.append(lightbox);
  const zoomImage = lightbox.querySelector("img");
  let zoomOpener = null;
  mainEl.addEventListener("click", (event) => {
    const button = event.target.closest(".q-figure-btn");
    if (!button || lightbox.open) return;
    const src = figureSrc(button.dataset.zoomSrc);
    if (!src) return;
    zoomOpener = button;
    zoomImage.alt = button.dataset.zoomAlt;
    zoomImage.src = src;
    lightbox.showModal();
  });
  lightbox.querySelector("button").addEventListener("click", () => lightbox.close());
  lightbox.addEventListener("click", (event) => {
    if (event.target === lightbox) lightbox.close();
  });
  lightbox.addEventListener("close", () => {
    if (lightbox.open) return;
    zoomImage.removeAttribute("src");
    if (zoomOpener?.isConnected) zoomOpener.focus({ preventScroll: true });
    zoomOpener = null;
  });

  function normVN(str) {
    return String(str || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/đ/g, "d");
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function diffBadge(diff) {
    const cls = diff === "Dễ" ? "badge-easy" : diff === "Khó" ? "badge-hard" : "badge-mid";
    return `<span class="badge ${cls}">${escapeHtml(diff)}</span>`;
  }

  function formatTime(sec) {
    const s = Math.max(0, Math.floor(sec));
    const m = Math.floor(s / 60);
    const r = s % 60;
    return `${String(m).padStart(2, "0")}:${String(r).padStart(2, "0")}`;
  }

  function showConfirm(title, message, onConfirm, confirmLabel = "Xác nhận", danger = false) {
    const overlay = document.getElementById("modal-overlay");
    const t = document.getElementById("modal-title");
    const m = document.getElementById("modal-message");
    const btnOk = document.getElementById("modal-confirm");
    const btnCancel = document.getElementById("modal-cancel");
    t.textContent = title;
    m.textContent = message;
    btnOk.textContent = confirmLabel;
    btnOk.className = danger ? "btn btn-danger-ghost" : "btn btn-primary";
    overlay.hidden = false;

    const close = () => {
      overlay.hidden = true;
      btnOk.onclick = null;
      btnCancel.onclick = null;
      overlay.onclick = null;
    };
    btnCancel.onclick = close;
    overlay.onclick = (e) => { if (e.target === overlay) close(); };
    btnOk.onclick = () => {
      close();
      onConfirm();
    };
  }

  function applyTheme(theme) {
    state.theme = theme === "dark" ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", state.theme);
    saveState();
  }

  function allPracticeQuestions() {
    const out = [];
    for (const t of DATA.topics) {
      for (const q of t.questions) out.push(q);
    }
    return out;
  }

  function computeStats() {
    const tTotal = DATA.theory.length;
    let tDone = 0, tCorrect = 0, tWrong = 0;
    for (const q of DATA.theory) {
      const pick = state.theoryAnswers[q.id];
      if (pick) {
        tDone++;
        if (pick === q.answer) tCorrect++;
        else tWrong++;
      }
    }
    const pAll = allPracticeQuestions();
    const pTotal = pAll.length;
    let pDone = 0, pCorrect = 0, pWrong = 0;
    for (const q of pAll) {
      const pick = state.practiceAnswers[q.id];
      if (pick) {
        pDone++;
        if (pick === q.answer) pCorrect++;
        else pWrong++;
      }
    }
    const fcTotal = DATA.flashcards.length;
    const fcKnown = DATA.flashcards.filter((c) => state.flashcards[c.id] === "known").length;
    const bestExam = state.examHistory.reduce((acc, h) => Math.max(acc, h.score10), 0);
    return { tTotal, tDone, tCorrect, tWrong, pTotal, pDone, pCorrect, pWrong, fcTotal, fcKnown, bestExam };
  }

  // ---------- View 1: Overview ----------
  function renderOverview() {
    const st = computeStats();
    const tPct = st.tTotal ? Math.round((st.tDone / st.tTotal) * 100) : 0;
    const tAcc = st.tDone ? Math.round((st.tCorrect / st.tDone) * 100) : 0;
    const pPct = st.pTotal ? Math.round((st.pDone / st.pTotal) * 100) : 0;
    const pAcc = st.pDone ? Math.round((st.pCorrect / st.pDone) * 100) : 0;
    const fcPct = st.fcTotal ? Math.round((st.fcKnown / st.fcTotal) * 100) : 0;
    const wrongTotal = st.tWrong + st.pWrong;
    const lastExam = state.examHistory[0];

    const historyHtml = state.examHistory.length
      ? `<div class="table-wrap"><table class="data-table">
          <thead><tr><th>Đề thi</th><th>Điểm</th><th>Đúng</th><th>Thời gian</th></tr></thead>
          <tbody>
            ${state.examHistory.slice(0, 6).map((h) => `
              <tr>
                <td><strong>${escapeHtml(h.label)}</strong><br><span class="kpi-sub">${new Date(h.ts).toLocaleString("vi-VN")}</span></td>
                <td><strong>${h.score10.toFixed(2)}</strong>/10</td>
                <td>${h.correct}/${h.total}</td>
                <td>${formatTime(h.elapsedSec)}</td>
              </tr>`).join("")}
          </tbody>
        </table></div>`
      : `<div class="empty-state" style="padding:20px 10px">Chưa có bài thi thử nào. Bấm <strong>Thi thử 70 phút</strong> để bắt đầu.</div>`;

    const pdfHtml = DATA.meta.pdfs
      .map(
        (p) => `
        <div class="pdf-row">
          <div>
            <div class="pdf-row-title">${escapeHtml(p.label)}</div>
            <div class="pdf-row-meta">${p.pages} trang • PDF đã kiểm chứng</div>
          </div>
          <a class="btn btn-secondary btn-sm" href="${escapeHtml(p.file)}" target="_blank" rel="noopener">${ICONS.download} Mở PDF</a>
        </div>`
      )
      .join("");

    mainEl.innerHTML = `
      <section class="hero-banner">
        <div>
          <div class="hero-eyebrow">${escapeHtml(DATA.meta.course)} • HCMUT</div>
          <h2 class="hero-title">Ôn tập cuối kỳ Kỹ Thuật Điều Khiển Tự Động</h2>
          <p class="hero-sub">200 câu lý thuyết • 12 dạng bài tập (24 mẫu + 120 tự luyện) • ${DATA.flashcards.length} flashcard công thức &amp; MATLAB</p>
        </div>
        <div class="hero-actions">
          <button class="btn btn-hero" type="button" data-go="exam">${ICONS.clock} Thi thử 70 phút</button>
          <button class="btn btn-hero-ghost" type="button" data-go="formulas">${ICONS.search} Tra cứu công thức</button>
        </div>
      </section>

      <section class="kpi-grid">
        <div class="card kpi-card">
          <span class="kpi-label">Lý thuyết MCQ</span>
          <span class="kpi-value">${st.tDone}/${st.tTotal}</span>
          <div class="progress-track"><div class="progress-fill" style="width:${tPct}%"></div></div>
          <span class="kpi-sub">Đúng ${st.tCorrect} câu (${tAcc}%) • Sai ${st.tWrong}</span>
        </div>
        <div class="card kpi-card">
          <span class="kpi-label">Bài tập tự luyện</span>
          <span class="kpi-value">${st.pDone}/${st.pTotal}</span>
          <div class="progress-track"><div class="progress-fill" style="width:${pPct}%"></div></div>
          <span class="kpi-sub">Đúng ${st.pCorrect} câu (${pAcc}%) • Sai ${st.pWrong}</span>
        </div>
        <div class="card kpi-card">
          <span class="kpi-label">Flashcard công thức</span>
          <span class="kpi-value">${st.fcKnown}/${st.fcTotal}</span>
          <div class="progress-track"><div class="progress-fill success" style="width:${fcPct}%"></div></div>
          <span class="kpi-sub">Đã thuộc ${fcPct}% • ${DATA.meta.counts.errata} cảnh báo lỗi slide</span>
        </div>
        <div class="card kpi-card">
          <span class="kpi-label">Điểm thi thử cao nhất</span>
          <span class="kpi-value">${state.examHistory.length ? st.bestExam.toFixed(1) : "—"}</span>
          <span class="kpi-sub">${lastExam ? `Gần nhất: ${lastExam.score10.toFixed(2)}/10 (${lastExam.correct}/${lastExam.total})` : "Chưa có lượt thi"}</span>
        </div>
      </section>

      <h3 class="section-heading">Bắt đầu nhanh</h3>
      <section class="quick-grid">
        <button type="button" class="card quick-card" data-go="exam">
          <div class="quick-icon">${ICONS.clock}</div>
          <div class="quick-title">Thi thử Cuối kỳ (70 phút)</div>
          <p class="quick-desc">Trộn phân tầng 30 câu lý thuyết + 20 bài tập phủ đều 12 dạng, bấm giờ thực chiến.</p>
        </button>
        <button type="button" class="card quick-card" id="quick-review-wrong">
          <div class="quick-icon danger">${ICONS.alert}</div>
          <div class="quick-title">Ôn lại câu làm sai (${wrongTotal})</div>
          <p class="quick-desc">${st.tWrong} lý thuyết và ${st.pWrong} bài tập cần làm lại để nắm chắc.</p>
        </button>
        <button type="button" class="card quick-card" data-go="theory">
          <div class="quick-icon">${ICONS.book}</div>
          <div class="quick-title">Lý thuyết 200 câu</div>
          <p class="quick-desc">Chia 4 phần 50 câu, lọc theo độ khó, giải thích chi tiết và trích dẫn slide.</p>
        </button>
        <button type="button" class="card quick-card" data-go="practice">
          <div class="quick-icon success">${ICONS.calc}</div>
          <div class="quick-title">Bài tập 12 Dạng</div>
          <p class="quick-desc">Phương pháp giải nhanh, 24 bài mẫu có ẩn/hiện lời giải và 120 câu tự luyện.</p>
        </button>
        <button type="button" class="card quick-card" data-go="flashcards">
          <div class="quick-icon warn">${ICONS.cards}</div>
          <div class="quick-title">Flashcard công thức</div>
          <p class="quick-desc">Lật thẻ 3D ghi nhớ nhanh ${DATA.flashcards.length} công thức, đơn vị SI và lệnh MATLAB.</p>
        </button>
        <button type="button" class="card quick-card" id="quick-errata">
          <div class="quick-icon warn">${ICONS.alert}</div>
          <div class="quick-title">Cảnh báo lỗi in slide (${DATA.meta.counts.errata})</div>
          <p class="quick-desc">Xem ngay các lỗi in ấn trên slide gốc ME2009 để không bị mất điểm oan.</p>
        </button>
      </section>

      <div class="two-col-overview">
        <div class="card">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;gap:8px;flex-wrap:wrap">
            <h3 style="margin:0;font-size:15px">Lịch sử thi thử gần đây</h3>
            <button type="button" class="btn btn-danger-ghost btn-sm" id="btn-reset-all">${ICONS.reset} Đặt lại tiến độ</button>
          </div>
          ${historyHtml}
        </div>
        <div class="card">
          <h3 style="margin:0 0 10px 0;font-size:15px">Tài liệu PDF gốc</h3>
          <div class="pdf-list">${pdfHtml}</div>
        </div>
      </div>
    `;

    mainEl.querySelectorAll("[data-go]").forEach((el) => {
      el.addEventListener("click", () => navigate(el.getAttribute("data-go")));
    });
    document.getElementById("quick-review-wrong").addEventListener("click", () => {
      if (st.tWrong > 0) {
        ui.theory.part = "all";
        ui.theory.diff = "all";
        ui.theory.status = "wrong";
        ui.theory.order = null;
        ui.theory.idx = 0;
        navigate("theory");
      } else if (st.pWrong > 0) {
        ui.practice.tab = "quiz";
        ui.practice.status = "wrong";
        ui.practice.idx = 0;
        navigate("practice");
      } else {
        navigate("theory");
      }
    });
    document.getElementById("quick-errata").addEventListener("click", () => {
      ui.formulas.errataOnly = true;
      ui.formulas.sectionId = "all";
      ui.formulas.query = "";
      navigate("formulas");
    });
    document.getElementById("btn-reset-all").addEventListener("click", () => {
      showConfirm(
        "Đặt lại toàn bộ tiến độ?",
        "Mọi đáp án đã làm, bookmark, trạng thái flashcard và lịch sử thi thử lưu trên trình duyệt này sẽ bị xóa.",
        () => {
          const theme = state.theme;
          state = DEFAULT_STATE();
          state.theme = theme;
          saveState();
          renderOverview();
        },
        "Xóa & đặt lại",
        true
      );
    });
  }

  // ---------- View 2: Theory MCQ (200) ----------
  function getTheoryFiltered() {
    let list = DATA.theory.slice();
    if (ui.theory.part !== "all") {
      const p = Number(ui.theory.part);
      list = list.filter((q) => q.part === p);
    }
    if (ui.theory.diff !== "all") {
      list = list.filter((q) => q.difficulty === ui.theory.diff);
    }
    if (ui.theory.status === "unanswered") {
      list = list.filter((q) => !state.theoryAnswers[q.id]);
    } else if (ui.theory.status === "wrong") {
      list = list.filter((q) => state.theoryAnswers[q.id] && state.theoryAnswers[q.id] !== q.answer);
    } else if (ui.theory.status === "bookmarked") {
      list = list.filter((q) => state.bookmarks[`t:${q.id}`]);
    }
    if (ui.theory.order) {
      const pos = new Map(ui.theory.order.map((id, i) => [id, i]));
      list.sort((a, b) => (pos.has(a.id) ? pos.get(a.id) : 9999) - (pos.has(b.id) ? pos.get(b.id) : 9999));
    }
    return list;
  }

  function renderTheory() {
    const list = getTheoryFiltered();
    if (ui.theory.idx >= list.length) ui.theory.idx = Math.max(0, list.length - 1);
    const q = list[ui.theory.idx];

    const filtersHtml = `
      <div class="card filter-bar" style="padding:12px 14px">
        <div class="filter-group">
          <label class="filter-label" for="th-part">Phần</label>
          <select id="th-part" class="select">
            <option value="all" ${ui.theory.part === "all" ? "selected" : ""}>Tất cả (200)</option>
            <option value="1" ${ui.theory.part === "1" ? "selected" : ""}>Phần I (1–50)</option>
            <option value="2" ${ui.theory.part === "2" ? "selected" : ""}>Phần II (51–100)</option>
            <option value="3" ${ui.theory.part === "3" ? "selected" : ""}>Phần III (101–150)</option>
            <option value="4" ${ui.theory.part === "4" ? "selected" : ""}>Phần IV (151–200)</option>
          </select>
        </div>
        <div class="filter-group">
          <label class="filter-label" for="th-diff">Độ khó</label>
          <select id="th-diff" class="select">
            <option value="all" ${ui.theory.diff === "all" ? "selected" : ""}>Tất cả</option>
            <option value="Dễ" ${ui.theory.diff === "Dễ" ? "selected" : ""}>Dễ</option>
            <option value="Trung bình" ${ui.theory.diff === "Trung bình" ? "selected" : ""}>Trung bình</option>
            <option value="Khó" ${ui.theory.diff === "Khó" ? "selected" : ""}>Khó</option>
          </select>
        </div>
        <div class="filter-group">
          <label class="filter-label" for="th-status">Trạng thái</label>
          <select id="th-status" class="select">
            <option value="all" ${ui.theory.status === "all" ? "selected" : ""}>Tất cả</option>
            <option value="unanswered" ${ui.theory.status === "unanswered" ? "selected" : ""}>Chưa làm</option>
            <option value="wrong" ${ui.theory.status === "wrong" ? "selected" : ""}>Làm sai</option>
            <option value="bookmarked" ${ui.theory.status === "bookmarked" ? "selected" : ""}>Đã đánh dấu</option>
          </select>
        </div>
        <button type="button" class="btn btn-secondary btn-sm" id="th-shuffle">${ICONS.shuffle} Trộn câu</button>
        <button type="button" class="btn btn-danger-ghost btn-sm" id="th-reset">${ICONS.reset} Làm lại bộ lọc</button>
      </div>
    `;

    if (!q) {
      mainEl.innerHTML = `${filtersHtml}<div class="card empty-state">Không có câu hỏi nào khớp bộ lọc hiện tại.</div>`;
      bindTheoryFilters([]);
      return;
    }

    const picked = state.theoryAnswers[q.id];
    const isBm = Boolean(state.bookmarks[`t:${q.id}`]);
    const optionsHtml = ["A", "B", "C", "D"]
      .map((letter) => {
        let cls = "option-btn";
        if (picked) {
          if (letter === q.answer) cls += " correct";
          else if (letter === picked) cls += " wrong";
        }
        return `
          <button type="button" class="${cls}" data-opt="${letter}">
            <span class="option-key">${letter}</span>
            <span class="option-body">${renderRichText(q.options[letter])}</span>
          </button>`;
      })
      .join("");

    const expHtml = picked
      ? `<div class="explanation-box ${picked === q.answer ? "is-correct" : "is-wrong"}">
          <div class="explanation-head">
            <span>${picked === q.answer ? "Chính xác!" : `Chưa đúng — Đáp án đúng là ${q.answer}`}</span>
            ${diffBadge(q.difficulty)}
          </div>
          <div>${renderRichText(q.explanation)}</div>
          <span class="source-tag">Nguồn: ${escapeHtml(q.source)}</span>
        </div>`
      : "";

    const qmapBtns = list
      .map((item, i) => {
        const ans = state.theoryAnswers[item.id];
        let cls = "qmap-btn";
        if (ans) cls += ans === item.answer ? " correct" : " wrong";
        if (state.bookmarks[`t:${item.id}`]) cls += " bookmarked";
        if (i === ui.theory.idx) cls += " current";
        return `<button type="button" class="${cls}" data-jump="${i}" title="Câu ${item.id}">${item.id}</button>`;
      })
      .join("");

    mainEl.innerHTML = `
      ${filtersHtml}
      <div class="quiz-layout">
        <div class="card">
          <div class="q-card-header">
            <div class="q-meta">
              <span class="q-number">Câu ${q.id} (${ui.theory.idx + 1}/${list.length})</span>
              <span class="badge badge-primary">Phần ${q.part}</span>
              ${diffBadge(q.difficulty)}
            </div>
            <button type="button" class="btn btn-sm ${isBm ? "btn-warning" : "btn-secondary"}" id="th-bookmark" aria-label="Đánh dấu câu hỏi">
              ${isBm ? ICONS.bookmarkFill : ICONS.bookmark} ${isBm ? "Đã lưu" : "Đánh dấu"}
            </button>
          </div>
          <div class="q-stem">${renderParagraphs(q.question)}</div>
          <div class="options-list">${optionsHtml}</div>
          ${expHtml}
          <div class="q-nav-footer">
            <button type="button" class="btn btn-secondary" id="th-prev" ${ui.theory.idx === 0 ? "disabled" : ""}>${ICONS.prev} Câu trước</button>
            <span class="kbd-hint">Phím tắt: <kbd>A–D</kbd> chọn • <kbd>←</kbd><kbd>→</kbd> chuyển • <kbd>B</kbd> đánh dấu</span>
            <button type="button" class="btn btn-primary" id="th-next" ${ui.theory.idx >= list.length - 1 ? "disabled" : ""}>Câu sau ${ICONS.next}</button>
          </div>
        </div>
        <aside class="card qmap-card">
          <div class="qmap-title">
            <span>Bảng câu hỏi</span>
            <span class="kpi-sub">${list.filter((x) => state.theoryAnswers[x.id]).length}/${list.length} đã làm</span>
          </div>
          <div class="qmap-grid">${qmapBtns}</div>
          <div class="qmap-legend">
            <span><i class="legend-dot" style="background:var(--success)"></i>Đúng</span>
            <span><i class="legend-dot" style="background:var(--danger)"></i>Sai</span>
            <span><i class="legend-dot" style="background:var(--warning-border)"></i>Đã lưu</span>
          </div>
        </aside>
      </div>
    `;

    bindTheoryFilters(list);
    mainEl.querySelectorAll("[data-opt]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.theoryAnswers[q.id] = btn.getAttribute("data-opt");
        saveState();
        renderTheory();
      });
    });
    document.getElementById("th-bookmark").addEventListener("click", () => {
      const key = `t:${q.id}`;
      if (state.bookmarks[key]) delete state.bookmarks[key];
      else state.bookmarks[key] = true;
      saveState();
      renderTheory();
    });
    document.getElementById("th-prev").addEventListener("click", () => {
      if (ui.theory.idx > 0) { ui.theory.idx--; renderTheory(); }
    });
    document.getElementById("th-next").addEventListener("click", () => {
      if (ui.theory.idx < list.length - 1) { ui.theory.idx++; renderTheory(); }
    });
    mainEl.querySelectorAll("[data-jump]").forEach((btn) => {
      btn.addEventListener("click", () => {
        ui.theory.idx = Number(btn.getAttribute("data-jump"));
        renderTheory();
      });
    });
  }

  function bindTheoryFilters(list) {
    document.getElementById("th-part").addEventListener("change", (e) => {
      ui.theory.part = e.target.value; ui.theory.idx = 0; renderTheory();
    });
    document.getElementById("th-diff").addEventListener("change", (e) => {
      ui.theory.diff = e.target.value; ui.theory.idx = 0; renderTheory();
    });
    document.getElementById("th-status").addEventListener("change", (e) => {
      ui.theory.status = e.target.value; ui.theory.idx = 0; renderTheory();
    });
    document.getElementById("th-shuffle").addEventListener("click", () => {
      ui.theory.order = shuffle(DATA.theory.map((q) => q.id));
      ui.theory.idx = 0;
      renderTheory();
    });
    document.getElementById("th-reset").addEventListener("click", () => {
      if (!list.length) return;
      showConfirm(
        "Làm lại các câu đang lọc?",
        `Xóa đáp án đã lưu của ${list.length} câu trong bộ lọc hiện tại?`,
        () => {
          for (const q of list) delete state.theoryAnswers[q.id];
          ui.theory.idx = 0;
          saveState();
          renderTheory();
        },
        "Xóa & làm lại",
        true
      );
    });
  }

  // ---------- View 3: Practice 12 Topics ----------
  function renderPractice() {
    const topic = DATA.topics.find((t) => t.id === ui.practice.topicId) || DATA.topics[0];

    const topicsHtml = DATA.topics
      .map((t) => {
        const done = t.questions.filter((q) => state.practiceAnswers[q.id]).length;
        const pct = Math.round((done / t.questions.length) * 100);
        return `
          <button type="button" class="topic-pill ${t.id === topic.id ? "active" : ""}" data-topic="${t.id}">
            <div class="topic-pill-head">
              <span class="topic-num">Dạng ${t.id}</span>
              <span class="topic-stat">${done}/${t.questions.length}</span>
            </div>
            <div class="topic-name">${escapeHtml(t.title)}</div>
            <div class="progress-track"><div class="progress-fill ${done === 10 ? "success" : ""}" style="width:${pct}%"></div></div>
          </button>`;
      })
      .join("");

    let contentHtml = "";
    if (ui.practice.tab === "samples") {
      const samplesHtml = topic.samples
        .map((s) => {
          const picked = ui.practice.samplePicked[s.id];
          const shown = Boolean(ui.practice.sampleShown[s.id]) || Boolean(picked);
          const opts = ["A", "B", "C", "D"]
            .map((l) => {
              let cls = "option-btn";
              if (picked) {
                if (l === s.answer) cls += " correct";
                else if (l === picked) cls += " wrong";
              }
              return `<button type="button" class="${cls}" data-sample-opt="${s.id}:${l}">
                <span class="option-key">${l}</span>
                <span class="option-body">${renderRichText(s.options[l])}</span>
              </button>`;
            })
            .join("");
          return `
            <div class="card sample-card">
              <div class="q-card-header">
                <div class="q-meta">
                  <span class="q-number">Mẫu ${escapeHtml(s.id)}</span>
                  ${diffBadge(s.difficulty)}
                </div>
                <button type="button" class="btn btn-secondary btn-sm" data-toggle-sol="${escapeHtml(s.id)}">
                  ${ICONS.eye} ${shown ? "Ẩn lời giải" : "Hiện lời giải"}
                </button>
              </div>
              <div class="q-stem">${renderParagraphs(s.question)}</div>
              <div class="options-list">${opts}</div>
              ${shown ? `<div class="sample-sol">
                <div class="explanation-head"><span>Lời giải mẫu — Đáp án: ${s.answer}</span></div>
                ${renderParagraphs(s.solution)}
                <span class="source-tag">Nguồn: ${escapeHtml(s.source)}</span>
              </div>` : ""}
            </div>`;
        })
        .join("");

      contentHtml = `
        <div class="card" style="margin-bottom:16px">
          <h3 style="margin:0 0 8px 0;font-size:15px;color:var(--primary)">Phương pháp giải nhanh — Dạng ${topic.id}</h3>
          <ul class="method-list">${topic.method.map((m) => `<li>${renderRichText(m)}</li>`).join("")}</ul>
        </div>
        ${samplesHtml}
      `;
    } else {
      let list = topic.questions.slice();
      if (ui.practice.diff !== "all") list = list.filter((q) => q.difficulty === ui.practice.diff);
      if (ui.practice.status === "wrong") list = list.filter((q) => state.practiceAnswers[q.id] && state.practiceAnswers[q.id] !== q.answer);
      else if (ui.practice.status === "bookmarked") list = list.filter((q) => state.bookmarks[`p:${q.id}`]);
      if (ui.practice.idx >= list.length) ui.practice.idx = Math.max(0, list.length - 1);
      const q = list[ui.practice.idx];

      const fbar = `
        <div class="filter-bar">
          <div class="filter-group">
            <label class="filter-label" for="pr-diff">Độ khó</label>
            <select id="pr-diff" class="select">
              <option value="all" ${ui.practice.diff === "all" ? "selected" : ""}>Tất cả</option>
              <option value="Dễ" ${ui.practice.diff === "Dễ" ? "selected" : ""}>Dễ</option>
              <option value="Trung bình" ${ui.practice.diff === "Trung bình" ? "selected" : ""}>Trung bình</option>
              <option value="Khó" ${ui.practice.diff === "Khó" ? "selected" : ""}>Khó</option>
            </select>
          </div>
          <div class="filter-group">
            <label class="filter-label" for="pr-status">Trạng thái</label>
            <select id="pr-status" class="select">
              <option value="all" ${ui.practice.status === "all" ? "selected" : ""}>Tất cả</option>
              <option value="wrong" ${ui.practice.status === "wrong" ? "selected" : ""}>Làm sai</option>
              <option value="bookmarked" ${ui.practice.status === "bookmarked" ? "selected" : ""}>Đã đánh dấu</option>
            </select>
          </div>
          <button type="button" class="btn btn-danger-ghost btn-sm" id="pr-reset">${ICONS.reset} Làm lại Dạng ${topic.id}</button>
        </div>`;

      if (!q) {
        contentHtml = `${fbar}<div class="card empty-state">Không có bài tập nào khớp bộ lọc.</div>`;
      } else {
        const picked = state.practiceAnswers[q.id];
        const isBm = Boolean(state.bookmarks[`p:${q.id}`]);
        const opts = ["A", "B", "C", "D"]
          .map((l) => {
            let cls = "option-btn";
            if (picked) {
              if (l === q.answer) cls += " correct";
              else if (l === picked) cls += " wrong";
            }
            return `<button type="button" class="${cls}" data-pr-opt="${l}">
              <span class="option-key">${l}</span>
              <span class="option-body">${renderRichText(q.options[l])}</span>
            </button>`;
          })
          .join("");
        const qmap = list
          .map((it, i) => {
            const ans = state.practiceAnswers[it.id];
            let cls = "qmap-btn";
            if (ans) cls += ans === it.answer ? " correct" : " wrong";
            if (state.bookmarks[`p:${it.id}`]) cls += " bookmarked";
            if (i === ui.practice.idx) cls += " current";
            return `<button type="button" class="${cls}" data-pr-jump="${i}">${it.id}</button>`;
          })
          .join("");

        contentHtml = `
          ${fbar}
          <div class="quiz-layout">
            <div class="card">
              <div class="q-card-header">
                <div class="q-meta">
                  <span class="q-number">Câu ${q.id} (Dạng ${topic.id})</span>
                  ${diffBadge(q.difficulty)}
                </div>
                <button type="button" class="btn btn-sm ${isBm ? "btn-warning" : "btn-secondary"}" id="pr-bm">
                  ${isBm ? ICONS.bookmarkFill : ICONS.bookmark} ${isBm ? "Đã lưu" : "Đánh dấu"}
                </button>
              </div>
              <div class="q-stem">${renderParagraphs(q.question)}</div>
              <div class="options-list">${opts}</div>
              ${picked ? `<div class="explanation-box ${picked === q.answer ? "is-correct" : "is-wrong"}">
                <div class="explanation-head">
                  <span>${picked === q.answer ? "Chính xác!" : `Chưa đúng — Đáp án đúng là ${q.answer}`}</span>
                </div>
                <div>${renderParagraphs(q.explanation)}</div>
                <span class="source-tag">Nguồn: ${escapeHtml(q.source)}</span>
              </div>` : ""}
              <div class="q-nav-footer">
                <button type="button" class="btn btn-secondary" id="pr-prev" ${ui.practice.idx === 0 ? "disabled" : ""}>${ICONS.prev} Câu trước</button>
                <span class="kbd-hint">Phím tắt: <kbd>A–D</kbd> • <kbd>←</kbd><kbd>→</kbd> • <kbd>B</kbd></span>
                <button type="button" class="btn btn-primary" id="pr-next" ${ui.practice.idx >= list.length - 1 ? "disabled" : ""}>Câu sau ${ICONS.next}</button>
              </div>
            </div>
            <aside class="card qmap-card">
              <div class="qmap-title">
                <span>Tự luyện Dạng ${topic.id}</span>
                <span class="kpi-sub">${topic.questions.filter((x) => state.practiceAnswers[x.id]).length}/10</span>
              </div>
              <div class="qmap-grid">${qmap}</div>
            </aside>
          </div>`;
      }
    }

    mainEl.innerHTML = `
      <div class="topics-grid">${topicsHtml}</div>
      <div class="card" style="margin-bottom:14px;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap">
        <div>
          <span class="badge badge-primary">Dạng ${topic.id}</span>
          <strong style="margin-left:8px">${escapeHtml(topic.title)}</strong>
        </div>
        <div class="tabs" style="margin:0">
          <button type="button" class="tab-btn ${ui.practice.tab === "samples" ? "active" : ""}" data-tab="samples">Phương pháp &amp; 2 Mẫu</button>
          <button type="button" class="tab-btn ${ui.practice.tab === "quiz" ? "active" : ""}" data-tab="quiz">10 Câu tự luyện</button>
        </div>
      </div>
      ${contentHtml}
    `;

    mainEl.querySelectorAll("[data-topic]").forEach((btn) => {
      btn.addEventListener("click", () => {
        ui.practice.topicId = Number(btn.getAttribute("data-topic"));
        ui.practice.idx = 0;
        ui.practice.status = "all";
        ui.practice.diff = "all";
        renderPractice();
      });
    });
    mainEl.querySelectorAll("[data-tab]").forEach((btn) => {
      btn.addEventListener("click", () => {
        ui.practice.tab = btn.getAttribute("data-tab");
        renderPractice();
      });
    });
    mainEl.querySelectorAll("[data-toggle-sol]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const sid = btn.getAttribute("data-toggle-sol");
        ui.practice.sampleShown[sid] = !ui.practice.sampleShown[sid];
        renderPractice();
      });
    });
    mainEl.querySelectorAll("[data-sample-opt]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const [sid, letter] = btn.getAttribute("data-sample-opt").split(":");
        ui.practice.samplePicked[sid] = letter;
        ui.practice.sampleShown[sid] = true;
        renderPractice();
      });
    });

    const prDiff = document.getElementById("pr-diff");
    if (prDiff) prDiff.addEventListener("change", (e) => { ui.practice.diff = e.target.value; ui.practice.idx = 0; renderPractice(); });
    const prStatus = document.getElementById("pr-status");
    if (prStatus) prStatus.addEventListener("change", (e) => { ui.practice.status = e.target.value; ui.practice.idx = 0; renderPractice(); });
    const prReset = document.getElementById("pr-reset");
    if (prReset) {
      prReset.addEventListener("click", () => {
        showConfirm(
          `Làm lại Dạng ${topic.id}?`,
          "Xóa đáp án đã làm của 10 câu tự luyện thuộc dạng này?",
          () => {
            for (const q of topic.questions) delete state.practiceAnswers[q.id];
            ui.practice.idx = 0;
            saveState();
            renderPractice();
          },
          "Làm lại",
          true
        );
      });
    }
    const list = getPracticeFiltered();
    const curQ = list[ui.practice.idx];
    mainEl.querySelectorAll("[data-pr-opt]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (!curQ) return;
        state.practiceAnswers[curQ.id] = btn.getAttribute("data-pr-opt");
        saveState();
        renderPractice();
      });
    });
    const prBm = document.getElementById("pr-bm");
    if (prBm && curQ) {
      prBm.addEventListener("click", () => {
        const key = `p:${curQ.id}`;
        if (state.bookmarks[key]) delete state.bookmarks[key];
        else state.bookmarks[key] = true;
        saveState();
        renderPractice();
      });
    }
    const prPrev = document.getElementById("pr-prev");
    if (prPrev) prPrev.addEventListener("click", () => { if (ui.practice.idx > 0) { ui.practice.idx--; renderPractice(); } });
    const prNext = document.getElementById("pr-next");
    if (prNext) prNext.addEventListener("click", () => { if (ui.practice.idx < list.length - 1) { ui.practice.idx++; renderPractice(); } });
    mainEl.querySelectorAll("[data-pr-jump]").forEach((btn) => {
      btn.addEventListener("click", () => { ui.practice.idx = Number(btn.getAttribute("data-pr-jump")); renderPractice(); });
    });
  }

  function getPracticeFiltered() {
    const topic = DATA.topics.find((t) => t.id === ui.practice.topicId) || DATA.topics[0];
    let list = topic.questions.slice();
    if (ui.practice.diff !== "all") list = list.filter((q) => q.difficulty === ui.practice.diff);
    if (ui.practice.status === "wrong") list = list.filter((q) => state.practiceAnswers[q.id] && state.practiceAnswers[q.id] !== q.answer);
    else if (ui.practice.status === "bookmarked") list = list.filter((q) => state.bookmarks[`p:${q.id}`]);
    return list;
  }

  // ---------- View 4: Mock Exam ----------
  function stopExamTimer() {
    if (ui.exam.timerId) {
      clearInterval(ui.exam.timerId);
      ui.exam.timerId = null;
    }
    timerPill.hidden = true;
  }

  function startExam(preset) {
    stopExamTimer();
    let qs = [];
    let durationSec = 4200;
    let label = "";

    if (preset === "mixed") {
      // 30 Theory (stratified across 4 parts: 8+8+7+7) + 20 Practice (spread across 12 topics)
      const pCounts = [8, 8, 7, 7];
      for (let p = 1; p <= 4; p++) {
        const pool = shuffle(DATA.theory.filter((q) => q.part === p));
        pool.slice(0, pCounts[p - 1]).forEach((q) => qs.push({ kind: "t", data: q, key: `t:${q.id}` }));
      }
      const topicPools = shuffle(DATA.topics.map((t) => shuffle(t.questions)));
      const picks = [];
      let round = 0;
      while (picks.length < 20) {
        for (const pool of topicPools) {
          if (picks.length >= 20) break;
          if (pool[round]) picks.push(pool[round]);
        }
        round++;
      }
      picks.forEach((q) => qs.push({ kind: "p", data: q, key: `p:${q.id}` }));
      durationSec = 70 * 60;
      label = "Đề chuẩn Cuối kỳ (30 LT + 20 BT)";
    } else if (preset === "theory") {
      const tp = ui.exam.theoryPart;
      if (tp === "all") {
        qs = shuffle(DATA.theory).slice(0, 50).map((q) => ({ kind: "t", data: q, key: `t:${q.id}` }));
        label = "Lý thuyết ngẫu nhiên (50 câu)";
      } else {
        qs = shuffle(DATA.theory.filter((q) => q.part === Number(tp))).map((q) => ({ kind: "t", data: q, key: `t:${q.id}` }));
        label = `Lý thuyết Phần ${tp} (50 câu)`;
      }
      durationSec = 40 * 60;
    } else {
      const topicPools = DATA.topics.map((t) => shuffle(t.questions));
      const picks = [];
      let round = 0;
      while (picks.length < 30) {
        for (const pool of topicPools) {
          if (picks.length >= 30) break;
          if (pool[round]) picks.push(pool[round]);
        }
        round++;
      }
      qs = picks.map((q) => ({ kind: "p", data: q, key: `p:${q.id}` }));
      durationSec = 60 * 60;
      label = "Bài tập tổng hợp 12 Dạng (30 câu)";
    }

    ui.exam.phase = "running";
    ui.exam.label = label;
    ui.exam.durationSec = durationSec;
    ui.exam.remainingSec = durationSec;
    ui.exam.startedAt = Date.now();
    ui.exam.questions = qs;
    ui.exam.answers = {};
    ui.exam.flags = {};
    ui.exam.idx = 0;
    ui.exam.reviewFilter = "all";

    timerPill.hidden = false;
    timerPill.classList.remove("danger");
    timerText.textContent = formatTime(ui.exam.remainingSec);

    ui.exam.timerId = setInterval(() => {
      ui.exam.remainingSec--;
      timerText.textContent = formatTime(ui.exam.remainingSec);
      if (ui.exam.remainingSec <= 300) timerPill.classList.add("danger");
      if (ui.exam.remainingSec <= 0) submitExam(true);
    }, 1000);

    renderExam();
  }

  function submitExam(auto = false) {
    if (lightbox.open) lightbox.close();
    stopExamTimer();
    const qs = ui.exam.questions;
    let correct = 0;
    const byKind = { t: { ok: 0, total: 0 }, p: { ok: 0, total: 0 } };
    const byDiff = { "Dễ": { ok: 0, total: 0 }, "Trung bình": { ok: 0, total: 0 }, "Khó": { ok: 0, total: 0 } };

    qs.forEach((item, idx) => {
      const pick = ui.exam.answers[idx];
      const ok = pick === item.data.answer;
      if (ok) correct++;
      byKind[item.kind].total++;
      if (ok) byKind[item.kind].ok++;
      const d = item.data.difficulty;
      if (!byDiff[d]) byDiff[d] = { ok: 0, total: 0 };
      byDiff[d].total++;
      if (ok) byDiff[d].ok++;

      // Sync answered items into study progress
      if (pick) {
        if (item.kind === "t") state.theoryAnswers[item.data.id] = pick;
        else state.practiceAnswers[item.data.id] = pick;
      }
    });

    const elapsedSec = Math.min(ui.exam.durationSec, Math.max(1, ui.exam.durationSec - ui.exam.remainingSec));
    const score10 = qs.length ? (correct / qs.length) * 10 : 0;

    state.examHistory.unshift({
      ts: Date.now(),
      label: ui.exam.label + (auto ? " (Hết giờ)" : ""),
      total: qs.length,
      correct,
      score10,
      elapsedSec,
    });
    state.examHistory = state.examHistory.slice(0, 20);
    saveState();

    ui.exam.lastResult = { correct, total: qs.length, score10, elapsedSec, byKind, byDiff };
    ui.exam.phase = "result";
    ui.exam.reviewFilter = "all";
    renderExam();
  }

  function renderExam() {
    if (ui.exam.phase === "setup") {
      timerPill.hidden = true;
      mainEl.innerHTML = `
        <div class="exam-presets">
          <div class="card preset-card">
            <div class="preset-meta">
              <span class="badge badge-primary">Khuyên dùng</span>
              <span class="badge">50 câu</span>
              <span class="badge">70 phút</span>
            </div>
            <h3 class="preset-title">Đề chuẩn Cuối kỳ</h3>
            <p class="preset-desc">Trộn phân tầng <strong>30 câu lý thuyết</strong> (đều 4 phần) + <strong>20 câu bài tập</strong> (phủ đều 12 dạng). Chấm sau khi nộp bài.</p>
            <button type="button" class="btn btn-primary" data-start="mixed">${ICONS.clock} Bắt đầu thi (70 phút)</button>
          </div>
          <div class="card preset-card">
            <div class="preset-meta">
              <span class="badge">50 câu</span>
              <span class="badge">40 phút</span>
            </div>
            <h3 class="preset-title">Đề Lý thuyết</h3>
            <p class="preset-desc">Tự kiểm tra tốc độ nhớ khái niệm, đặc tính cảm biến, cơ cấu chấp hành &amp; điều khiển.</p>
            <select id="exam-th-part" class="select" aria-label="Chọn phần lý thuyết">
              <option value="all" ${ui.exam.theoryPart === "all" ? "selected" : ""}>Ngẫu nhiên 50 / 200 câu</option>
              <option value="1" ${ui.exam.theoryPart === "1" ? "selected" : ""}>Phần I (Câu 1–50)</option>
              <option value="2" ${ui.exam.theoryPart === "2" ? "selected" : ""}>Phần II (Câu 51–100)</option>
              <option value="3" ${ui.exam.theoryPart === "3" ? "selected" : ""}>Phần III (Câu 101–150)</option>
              <option value="4" ${ui.exam.theoryPart === "4" ? "selected" : ""}>Phần IV (Câu 151–200)</option>
            </select>
            <button type="button" class="btn btn-secondary" data-start="theory">Bắt đầu thi (40 phút)</button>
          </div>
          <div class="card preset-card">
            <div class="preset-meta">
              <span class="badge">30 câu</span>
              <span class="badge">60 phút</span>
            </div>
            <h3 class="preset-title">Đề Bài tập tổng hợp</h3>
            <p class="preset-desc">Chọn ngẫu nhiên đều khắp 12 dạng tính toán: sơ đồ khối, Laplace, Routh, gán cực, Bode, ADC, Schmitt...</p>
            <button type="button" class="btn btn-secondary" data-start="practice">Bắt đầu thi (60 phút)</button>
          </div>
        </div>
        ${state.examHistory.length ? `
          <div class="card">
            <h3 style="margin:0 0 10px 0;font-size:15px">Lịch sử thi thử (${state.examHistory.length})</h3>
            <div class="table-wrap"><table class="data-table">
              <thead><tr><th>Thời điểm</th><th>Đề thi</th><th>Điểm</th><th>Đúng</th><th>Thời gian</th></tr></thead>
              <tbody>
                ${state.examHistory.map((h) => `
                  <tr>
                    <td>${new Date(h.ts).toLocaleString("vi-VN")}</td>
                    <td><strong>${escapeHtml(h.label)}</strong></td>
                    <td><strong>${h.score10.toFixed(2)}</strong>/10</td>
                    <td>${h.correct}/${h.total}</td>
                    <td>${formatTime(h.elapsedSec)}</td>
                  </tr>`).join("")}
              </tbody>
            </table></div>
          </div>` : ""}
      `;
      const sel = document.getElementById("exam-th-part");
      sel.addEventListener("change", (e) => { ui.exam.theoryPart = e.target.value; });
      mainEl.querySelectorAll("[data-start]").forEach((btn) => {
        btn.addEventListener("click", () => startExam(btn.getAttribute("data-start")));
      });
      return;
    }

    if (ui.exam.phase === "running") {
      const qs = ui.exam.questions;
      const item = qs[ui.exam.idx];
      const q = item.data;
      const picked = ui.exam.answers[ui.exam.idx];
      const flagged = Boolean(ui.exam.flags[ui.exam.idx]);
      const answeredCount = Object.keys(ui.exam.answers).length;

      const opts = ["A", "B", "C", "D"]
        .map((l) => `
          <button type="button" class="option-btn ${picked === l ? "selected" : ""}" data-ex-opt="${l}">
            <span class="option-key">${l}</span>
            <span class="option-body">${renderRichText(q.options[l])}</span>
          </button>`)
        .join("");

      const qmap = qs
        .map((_, i) => {
          let cls = "qmap-btn";
          if (ui.exam.flags[i]) cls += " flagged";
          else if (ui.exam.answers[i]) cls += " answered";
          if (i === ui.exam.idx) cls += " current";
          return `<button type="button" class="${cls}" data-ex-jump="${i}">${i + 1}</button>`;
        })
        .join("");

      mainEl.innerHTML = `
        <div class="quiz-layout">
          <div class="card">
            <div class="q-card-header">
              <div class="q-meta">
                <span class="q-number">Câu ${ui.exam.idx + 1}/${qs.length}</span>
                <span class="badge badge-primary">${item.kind === "t" ? `Lý thuyết #${q.id}` : `Bài tập Dạng ${q.topicId} #${q.id}`}</span>
                ${diffBadge(q.difficulty)}
              </div>
              <button type="button" class="btn btn-sm ${flagged ? "btn-warning" : "btn-secondary"}" id="ex-flag">
                ${ICONS.flag} ${flagged ? "Đã gắn cờ" : "Xem lại sau"}
              </button>
            </div>
            <div class="q-stem">${renderParagraphs(q.question)}</div>
            <div class="options-list">${opts}</div>
            <div class="q-nav-footer">
              <button type="button" class="btn btn-secondary" id="ex-prev" ${ui.exam.idx === 0 ? "disabled" : ""}>${ICONS.prev} Câu trước</button>
              <button type="button" class="btn btn-danger-ghost btn-sm" id="ex-abort">Thoát đề</button>
              <button type="button" class="btn btn-primary" id="ex-next" ${ui.exam.idx >= qs.length - 1 ? "disabled" : ""}>Câu sau ${ICONS.next}</button>
            </div>
          </div>
          <aside class="card qmap-card">
            <div class="qmap-title">
              <span>${escapeHtml(ui.exam.label)}</span>
            </div>
            <div class="kpi-sub" style="margin-bottom:8px">Đã chọn: <strong>${answeredCount}/${qs.length}</strong></div>
            <div class="qmap-grid">${qmap}</div>
            <div class="qmap-legend">
              <span><i class="legend-dot" style="background:var(--accent)"></i>Đã chọn</span>
              <span><i class="legend-dot" style="background:var(--warning-border)"></i>Gắn cờ</span>
            </div>
            <button type="button" class="btn btn-success" style="width:100%;margin-top:14px" id="ex-submit">${ICONS.check} Nộp bài</button>
          </aside>
        </div>
      `;

      mainEl.querySelectorAll("[data-ex-opt]").forEach((btn) => {
        btn.addEventListener("click", () => {
          ui.exam.answers[ui.exam.idx] = btn.getAttribute("data-ex-opt");
          renderExam();
        });
      });
      document.getElementById("ex-flag").addEventListener("click", () => {
        if (ui.exam.flags[ui.exam.idx]) delete ui.exam.flags[ui.exam.idx];
        else ui.exam.flags[ui.exam.idx] = true;
        renderExam();
      });
      document.getElementById("ex-prev").addEventListener("click", () => { if (ui.exam.idx > 0) { ui.exam.idx--; renderExam(); } });
      document.getElementById("ex-next").addEventListener("click", () => { if (ui.exam.idx < qs.length - 1) { ui.exam.idx++; renderExam(); } });
      mainEl.querySelectorAll("[data-ex-jump]").forEach((btn) => {
        btn.addEventListener("click", () => { ui.exam.idx = Number(btn.getAttribute("data-ex-jump")); renderExam(); });
      });
      document.getElementById("ex-submit").addEventListener("click", () => {
        const unanswered = qs.length - Object.keys(ui.exam.answers).length;
        showConfirm(
          "Nộp bài thi?",
          unanswered > 0
            ? `Bạn còn ${unanswered} câu chưa chọn đáp án. Vẫn muốn nộp bài ngay?`
            : "Bạn đã hoàn thành tất cả câu hỏi. Nộp bài để xem điểm và lời giải?",
          () => submitExam(false),
          "Nộp bài"
        );
      });
      document.getElementById("ex-abort").addEventListener("click", () => {
        showConfirm(
          "Thoát bài thi đang làm?",
          "Kết quả bài thi hiện tại sẽ không được lưu.",
          () => { stopExamTimer(); ui.exam.phase = "setup"; renderExam(); },
          "Thoát đề",
          true
        );
      });
      return;
    }

    // Result view
    const res = ui.exam.lastResult;
    const scoreCls = res.score10 >= 8 ? "good" : res.score10 < 5 ? "low" : "";
    const rf = ui.exam.reviewFilter;
    const reviewItems = ui.exam.questions
      .map((item, idx) => ({ item, idx, pick: ui.exam.answers[idx], flag: Boolean(ui.exam.flags[idx]) }))
      .filter((x) => {
        if (rf === "wrong") return x.pick && x.pick !== x.item.data.answer;
        if (rf === "blank") return !x.pick;
        if (rf === "flagged") return x.flag;
        return true;
      });

    mainEl.innerHTML = `
      <div class="card" style="margin-bottom:18px">
        <div class="score-hero">
          <div class="score-circle ${scoreCls}">
            <span class="score-big">${res.score10.toFixed(1)}</span>
            <span class="score-unit">/ 10 điểm</span>
          </div>
          <div style="flex:1;min-width:220px">
            <h2 style="margin:0 0 6px 0;font-size:19px">${escapeHtml(ui.exam.label)}</h2>
            <p class="kpi-sub" style="margin:0 0 12px 0">Đúng <strong>${res.correct}/${res.total}</strong> câu • Thời gian làm: <strong>${formatTime(res.elapsedSec)}</strong></p>
            <div style="display:flex;gap:8px;flex-wrap:wrap">
              <span class="badge badge-primary">Lý thuyết: ${res.byKind.t.ok}/${res.byKind.t.total}</span>
              <span class="badge badge-primary">Bài tập: ${res.byKind.p.ok}/${res.byKind.p.total}</span>
              ${Object.entries(res.byDiff).filter(([, v]) => v.total > 0).map(([k, v]) => `${diffBadge(`${k}: ${v.ok}/${v.total}`)}`).join("")}
            </div>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap">
            <button type="button" class="btn btn-primary" id="ex-new">Thi đề mới</button>
            <button type="button" class="btn btn-secondary" data-go="overview">Về Tổng quan</button>
          </div>
        </div>
      </div>

      <div class="tabs">
        <button type="button" class="tab-btn ${rf === "all" ? "active" : ""}" data-rf="all">Tất cả (${res.total})</button>
        <button type="button" class="tab-btn ${rf === "wrong" ? "active" : ""}" data-rf="wrong">Sai</button>
        <button type="button" class="tab-btn ${rf === "blank" ? "active" : ""}" data-rf="blank">Bỏ trống</button>
        <button type="button" class="tab-btn ${rf === "flagged" ? "active" : ""}" data-rf="flagged">Gắn cờ</button>
      </div>

      ${reviewItems.length ? reviewItems.map(({ item, idx, pick }) => {
        const q = item.data;
        const ok = pick === q.answer;
        return `
          <div class="card" style="margin-bottom:14px">
            <div class="q-card-header">
              <div class="q-meta">
                <span class="q-number">Câu ${idx + 1}</span>
                <span class="badge ${ok ? "badge-easy" : "badge-hard"}">${ok ? "Đúng" : pick ? `Sai (Chọn ${pick})` : "Bỏ trống"}</span>
                ${diffBadge(q.difficulty)}
              </div>
              <span class="kpi-sub">Đáp án: <strong>${q.answer}</strong></span>
            </div>
            <div class="q-stem">${renderParagraphs(q.question)}</div>
            <div class="explanation-box ${ok ? "is-correct" : "is-wrong"}">
              <div><strong>Đáp án ${q.answer}:</strong> ${renderRichText(q.options[q.answer])}</div>
              <div style="margin-top:6px">${renderParagraphs(q.explanation)}</div>
              <span class="source-tag">Nguồn: ${escapeHtml(q.source)}</span>
            </div>
          </div>`;
      }).join("") : `<div class="card empty-state">Không có câu hỏi nào trong mục này.</div>`}
    `;

    document.getElementById("ex-new").addEventListener("click", () => { ui.exam.phase = "setup"; renderExam(); });
    mainEl.querySelectorAll("[data-go]").forEach((el) => el.addEventListener("click", () => navigate(el.getAttribute("data-go"))));
    mainEl.querySelectorAll("[data-rf]").forEach((btn) => {
      btn.addEventListener("click", () => { ui.exam.reviewFilter = btn.getAttribute("data-rf"); renderExam(); });
    });
  }

  // ---------- View 5: Flashcards ----------
  function getFlashFiltered() {
    let list = DATA.flashcards.slice();
    if (ui.flash.sectionId !== "all") {
      list = list.filter((c) => c.sectionId === Number(ui.flash.sectionId));
    }
    if (ui.flash.status === "unseen") list = list.filter((c) => state.flashcards[c.id] !== "known");
    else if (ui.flash.status === "review") list = list.filter((c) => state.flashcards[c.id] === "review");
    else if (ui.flash.status === "errata") list = list.filter((c) => c.hasErrata);
    if (ui.flash.order) {
      const pos = new Map(ui.flash.order.map((id, i) => [id, i]));
      list.sort((a, b) => (pos.has(a.id) ? pos.get(a.id) : 9999) - (pos.has(b.id) ? pos.get(b.id) : 9999));
    }
    return list;
  }

  function renderFlashcards() {
    const list = getFlashFiltered();
    if (ui.flash.idx >= list.length) ui.flash.idx = Math.max(0, list.length - 1);
    const card = list[ui.flash.idx];
    const knownAll = DATA.flashcards.filter((c) => state.flashcards[c.id] === "known").length;
    const pct = Math.round((knownAll / DATA.flashcards.length) * 100);

    const filterHtml = `
      <div class="card filter-bar" style="padding:12px 14px">
        <div class="filter-group">
          <label class="filter-label" for="fc-sec">Mục</label>
          <select id="fc-sec" class="select">
            <option value="all" ${ui.flash.sectionId === "all" ? "selected" : ""}>Tất cả (${DATA.flashcards.length})</option>
            ${DATA.formulas.map((s) => `<option value="${s.id}" ${Number(ui.flash.sectionId) === s.id ? "selected" : ""}>${escapeHtml(s.shortTitle)}</option>`).join("")}
          </select>
        </div>
        <div class="filter-group">
          <label class="filter-label" for="fc-status">Trạng thái</label>
          <select id="fc-status" class="select">
            <option value="all" ${ui.flash.status === "all" ? "selected" : ""}>Tất cả</option>
            <option value="unseen" ${ui.flash.status === "unseen" ? "selected" : ""}>Chưa thuộc</option>
            <option value="review" ${ui.flash.status === "review" ? "selected" : ""}>Cần ôn lại</option>
            <option value="errata" ${ui.flash.status === "errata" ? "selected" : ""}>Cảnh báo lỗi slide</option>
          </select>
        </div>
        <button type="button" class="btn btn-secondary btn-sm" id="fc-shuffle">${ICONS.shuffle} Trộn thẻ</button>
      </div>`;

    if (!card) {
      mainEl.innerHTML = `<div class="flash-wrap">${filterHtml}<div class="card empty-state">Không có thẻ nào khớp bộ lọc.</div></div>`;
      bindFlashFilters();
      return;
    }

    const status = state.flashcards[card.id];
    mainEl.innerHTML = `
      <div class="flash-wrap">
        ${filterHtml}
        <div style="display:flex;justify-content:space-between;align-items:center;font-size:13px;color:var(--text-muted);margin-bottom:6px">
          <span>Thẻ <strong>${ui.flash.idx + 1}/${list.length}</strong></span>
          <span>Đã thuộc tổng cộng: <strong>${knownAll}/${DATA.flashcards.length}</strong> (${pct}%)</span>
        </div>
        <div class="progress-track"><div class="progress-fill success" style="width:${pct}%"></div></div>

        <div class="flash-scene">
          <div class="flash-card ${ui.flash.flipped ? "flipped" : ""}" id="fc-card" role="button" tabindex="0" aria-label="Lật thẻ flashcard">
            <div class="flash-face flash-front">
              <div style="display:flex;justify-content:space-between;gap:8px;align-items:center;flex-wrap:wrap">
                <span class="badge badge-primary">${escapeHtml(card.sectionTitle)}</span>
                <div style="display:flex;gap:6px">
                  ${card.hasErrata ? '<span class="badge badge-warn">Lưu ý lỗi slide</span>' : ""}
                  ${status === "known" ? '<span class="badge badge-easy">Đã thuộc</span>' : status === "review" ? '<span class="badge badge-warn">Cần ôn</span>' : ""}
                </div>
              </div>
              <div class="flash-front-title">${renderRichText(card.front)}</div>
              <div class="flash-hint">Chạm vào thẻ hoặc nhấn <kbd>Space</kbd> để xem công thức</div>
            </div>
            <div class="flash-face flash-back">
              <div style="display:flex;justify-content:space-between;gap:8px;align-items:center;flex-wrap:wrap">
                <span class="badge badge-primary">${escapeHtml(card.sectionTitle)}</span>
                ${card.hasErrata ? '<span class="badge badge-warn">Cảnh báo lỗi slide</span>' : ""}
              </div>
              <div class="flash-formula-box">${renderRichText(card.formula)}</div>
              <div>
                ${card.symbols ? `<p class="flash-detail"><strong>Ký hiệu &amp; đơn vị:</strong> ${renderRichText(card.symbols)}</p>` : ""}
                ${card.notes ? `<p class="flash-detail"><strong>Ghi chú:</strong> ${renderRichText(card.notes)}</p>` : ""}
              </div>
            </div>
          </div>
        </div>

        <div class="flash-controls">
          <button type="button" class="btn btn-secondary" id="fc-prev" ${ui.flash.idx === 0 ? "disabled" : ""}>${ICONS.prev} Trước</button>
          <div class="flash-rate">
            <button type="button" class="btn btn-warning" id="fc-review">Cần ôn lại <kbd>1</kbd></button>
            <button type="button" class="btn btn-success" id="fc-known">${ICONS.check} Đã thuộc <kbd>2</kbd></button>
          </div>
          <button type="button" class="btn btn-secondary" id="fc-next" ${ui.flash.idx >= list.length - 1 ? "disabled" : ""}>Sau ${ICONS.next}</button>
        </div>
      </div>
    `;

    bindFlashFilters();
    const cardEl = document.getElementById("fc-card");
    const flip = () => { ui.flash.flipped = !ui.flash.flipped; cardEl.classList.toggle("flipped", ui.flash.flipped); };
    cardEl.addEventListener("click", flip);
    cardEl.addEventListener("keydown", (e) => { if (e.key === "Enter") { e.preventDefault(); flip(); } });
    document.getElementById("fc-prev").addEventListener("click", () => { if (ui.flash.idx > 0) { ui.flash.idx--; ui.flash.flipped = false; renderFlashcards(); } });
    document.getElementById("fc-next").addEventListener("click", () => { if (ui.flash.idx < list.length - 1) { ui.flash.idx++; ui.flash.flipped = false; renderFlashcards(); } });
    document.getElementById("fc-review").addEventListener("click", () => rateFlash("review", list));
    document.getElementById("fc-known").addEventListener("click", () => rateFlash("known", list));
  }

  function rateFlash(val, list) {
    const card = list[ui.flash.idx];
    if (!card) return;
    state.flashcards[card.id] = val;
    saveState();
    ui.flash.flipped = false;
    if (ui.flash.idx < list.length - 1) ui.flash.idx++;
    renderFlashcards();
  }

  function bindFlashFilters() {
    document.getElementById("fc-sec").addEventListener("change", (e) => {
      ui.flash.sectionId = e.target.value; ui.flash.idx = 0; ui.flash.flipped = false; renderFlashcards();
    });
    document.getElementById("fc-status").addEventListener("change", (e) => {
      ui.flash.status = e.target.value; ui.flash.idx = 0; ui.flash.flipped = false; renderFlashcards();
    });
    document.getElementById("fc-shuffle").addEventListener("click", () => {
      ui.flash.order = shuffle(DATA.flashcards.map((c) => c.id));
      ui.flash.idx = 0;
      ui.flash.flipped = false;
      renderFlashcards();
    });
  }

  // ---------- View 6: Formulas & MATLAB ----------
  function renderFormulas() {
    const qNorm = normVN(ui.formulas.query.trim());
    const secFilter = ui.formulas.sectionId;
    const errOnly = ui.formulas.errataOnly;

    const sectionsHtml = DATA.formulas
      .filter((s) => secFilter === "all" || s.id === Number(secFilter))
      .map((s) => {
        const blocksHtml = s.blocks
          .map((b) => {
            const rows = (b.rows || []).filter((r) => {
              const rowText = r.join(" ");
              const hasErr = /Lỗi slide|Cảnh báo lỗi slide/i.test(rowText);
              if (errOnly && !hasErr) return false;
              if (qNorm && !normVN(rowText + " " + s.title + " " + (b.subtitle || "")).includes(qNorm)) return false;
              return true;
            });
            if (!rows.length && (qNorm || errOnly)) return "";
            if (!rows.length && !b.notes.length) return "";

            const notesHtml = !errOnly && !qNorm
              ? (b.notes || []).map((n) => `<div class="callout">${renderRichText(n)}</div>`).join("")
              : "";
            const tableHtml = rows.length
              ? `<div class="table-wrap"><table class="data-table">
                  <thead><tr>${b.headers.map((h) => `<th>${escapeHtml(h)}</th>`).join("")}</tr></thead>
                  <tbody>
                    ${rows.map((r) => {
                      const isErr = /Lỗi slide|Cảnh báo lỗi slide/i.test(r.join(" "));
                      return `<tr class="${isErr ? "row-errata" : ""}">
                        ${r.map((cell, ci) => {
                          let html = renderRichText(cell);
                          if (isErr && ci === r.length - 1) html = `<span class="errata-tag">Lỗi slide</span> ` + html;
                          return `<td>${html}</td>`;
                        }).join("")}
                      </tr>`;
                    }).join("")}
                  </tbody>
                </table></div>`
              : "";

            return `
              ${b.subtitle ? `<h4 class="formula-sub-title">${renderRichText(b.subtitle)}</h4>` : ""}
              ${notesHtml}
              ${tableHtml}
            `;
          })
          .join("");

        if (!blocksHtml.trim()) return "";
        return `
          <section class="card formula-section">
            <h3 class="formula-sec-title">${escapeHtml(s.title)}</h3>
            ${blocksHtml}
          </section>`;
      })
      .join("");

    mainEl.innerHTML = `
      <div class="card" style="margin-bottom:14px">
        <div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap">
          <input id="fm-search" class="input" type="search" style="flex:1;min-width:160px" placeholder="Tìm công thức, ký hiệu, lệnh MATLAB (vd: Routh, Bode, Schmitt, ADC, margin)..." value="${escapeHtml(ui.formulas.query)}">
          <button type="button" class="chip warn ${errOnly ? "active" : ""}" id="fm-errata">Chỉ cảnh báo lỗi slide (${DATA.meta.counts.errata})</button>
        </div>
        <div class="chips" style="margin-bottom:0">
          <button type="button" class="chip ${secFilter === "all" ? "active" : ""}" data-fsec="all">Tất cả</button>
          ${DATA.formulas.map((s) => `<button type="button" class="chip ${Number(secFilter) === s.id ? "active" : ""}" data-fsec="${s.id}">${escapeHtml(s.shortTitle)}</button>`).join("")}
        </div>
      </div>
      <div id="fm-results">
        ${sectionsHtml || `<div class="card empty-state">Không tìm thấy công thức nào phù hợp.</div>`}
      </div>
    `;

    const searchEl = document.getElementById("fm-search");
    searchEl.addEventListener("input", (e) => {
      ui.formulas.query = e.target.value;
      const pos = e.target.selectionStart;
      renderFormulas();
      const s2 = document.getElementById("fm-search");
      s2.focus();
      s2.setSelectionRange(pos, pos);
    });
    document.getElementById("fm-errata").addEventListener("click", () => {
      ui.formulas.errataOnly = !ui.formulas.errataOnly;
      renderFormulas();
    });
    mainEl.querySelectorAll("[data-fsec]").forEach((btn) => {
      btn.addEventListener("click", () => {
        ui.formulas.sectionId = btn.getAttribute("data-fsec");
        renderFormulas();
      });
    });
  }

  // ---------- Routing & Shell ----------
  const VIEW_TITLES = {
    overview: "Tổng quan",
    theory: "Lý thuyết MCQ (200 câu)",
    practice: "Bài tập 12 Dạng",
    exam: "Thi thử Cuối kỳ",
    flashcards: "Flashcard công thức",
    formulas: "Tra cứu Công thức & MATLAB",
  };

  function closeDrawer() {
    document.getElementById("sidebar").classList.remove("open");
    document.getElementById("drawer-backdrop").hidden = true;
  }

  function navigate(view) {
    if (lightbox.open) lightbox.close();
    const target = VIEW_TITLES[view] ? view : "overview";
    if (currentView !== target && window.location.hash !== `#${target}`) {
      window.location.hash = target;
    }
    currentView = target;
    closeDrawer();
    titleEl.textContent = VIEW_TITLES[target];
    document.querySelectorAll(".nav-item").forEach((el) => {
      el.classList.toggle("active", el.getAttribute("data-view") === target);
    });
    if (!DATA) return;
    if (target === "overview") renderOverview();
    else if (target === "theory") renderTheory();
    else if (target === "practice") renderPractice();
    else if (target === "exam") renderExam();
    else if (target === "flashcards") renderFlashcards();
    else if (target === "formulas") renderFormulas();
    window.scrollTo({ top: 0, behavior: "instant" });
  }

  // ---------- Keyboard Shortcuts ----------
  document.addEventListener("keydown", (e) => {
    if (lightbox.open) return;
    const tag = (e.target && e.target.tagName) || "";
    if (["INPUT", "TEXTAREA", "SELECT"].includes(tag)) return;
    if (!document.getElementById("modal-overlay").hidden) return;
    if (!DATA) return;

    const k = e.key.toLowerCase();
    const mapChoice = { a: "A", b: "B", c: "C", d: "D", 1: "A", 2: "B", 3: "C", 4: "D" };

    if (currentView === "theory") {
      const list = getTheoryFiltered();
      const q = list[ui.theory.idx];
      if (!q) return;
      if (k === "b") {
        const key = `t:${q.id}`;
        if (state.bookmarks[key]) delete state.bookmarks[key];
        else state.bookmarks[key] = true;
        saveState();
        renderTheory();
      } else if (mapChoice[k]) {
        state.theoryAnswers[q.id] = mapChoice[k];
        saveState();
        renderTheory();
      } else if (e.key === "ArrowLeft" && ui.theory.idx > 0) {
        ui.theory.idx--; renderTheory();
      } else if (e.key === "ArrowRight" && ui.theory.idx < list.length - 1) {
        ui.theory.idx++; renderTheory();
      }
    } else if (currentView === "practice" && ui.practice.tab === "quiz") {
      const list = getPracticeFiltered();
      const q = list[ui.practice.idx];
      if (!q) return;
      if (k === "b") {
        const key = `p:${q.id}`;
        if (state.bookmarks[key]) delete state.bookmarks[key];
        else state.bookmarks[key] = true;
        saveState();
        renderPractice();
      } else if (mapChoice[k]) {
        state.practiceAnswers[q.id] = mapChoice[k];
        saveState();
        renderPractice();
      } else if (e.key === "ArrowLeft" && ui.practice.idx > 0) {
        ui.practice.idx--; renderPractice();
      } else if (e.key === "ArrowRight" && ui.practice.idx < list.length - 1) {
        ui.practice.idx++; renderPractice();
      }
    } else if (currentView === "exam" && ui.exam.phase === "running") {
      if (mapChoice[k]) {
        ui.exam.answers[ui.exam.idx] = mapChoice[k];
        renderExam();
      } else if (e.key === "ArrowLeft" && ui.exam.idx > 0) {
        ui.exam.idx--; renderExam();
      } else if (e.key === "ArrowRight" && ui.exam.idx < ui.exam.questions.length - 1) {
        ui.exam.idx++; renderExam();
      }
    } else if (currentView === "flashcards") {
      const list = getFlashFiltered();
      if (!list.length) return;
      if (e.code === "Space") {
        e.preventDefault();
        ui.flash.flipped = !ui.flash.flipped;
        const c = document.getElementById("fc-card");
        if (c) c.classList.toggle("flipped", ui.flash.flipped);
      } else if (k === "1") {
        rateFlash("review", list);
      } else if (k === "2") {
        rateFlash("known", list);
      } else if (e.key === "ArrowLeft" && ui.flash.idx > 0) {
        ui.flash.idx--; ui.flash.flipped = false; renderFlashcards();
      } else if (e.key === "ArrowRight" && ui.flash.idx < list.length - 1) {
        ui.flash.idx++; ui.flash.flipped = false; renderFlashcards();
      }
    }
  });

  // ---------- Init ----------
  applyTheme(state.theme);

  document.getElementById("theme-toggle").addEventListener("click", () => {
    applyTheme(state.theme === "dark" ? "light" : "dark");
  });
  document.getElementById("drawer-open").addEventListener("click", () => {
    document.getElementById("sidebar").classList.add("open");
    document.getElementById("drawer-backdrop").hidden = false;
  });
  document.getElementById("drawer-close").addEventListener("click", closeDrawer);
  document.getElementById("drawer-backdrop").addEventListener("click", closeDrawer);

  window.addEventListener("hashchange", () => {
    const h = window.location.hash.replace(/^#/, "") || "overview";
    navigate(h);
  });

  fetch("./data.json")
    .then((res) => {
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    })
    .then((json) => {
      DATA = json;
      document.getElementById("nav-theory-count").textContent = DATA.theory.length;
      document.getElementById("nav-practice-count").textContent = DATA.meta.counts.practice;
      document.getElementById("nav-flash-count").textContent = DATA.flashcards.length;
      const initial = window.location.hash.replace(/^#/, "") || "overview";
      navigate(initial);
    })
    .catch((err) => {
      mainEl.innerHTML = `<div class="card empty-state"><strong>Không tải được dữ liệu (<code>./data.json</code>).</strong><p>${escapeHtml(err.message)}</p><p>Hãy mở trang qua HTTP server (GitHub Pages hoặc <code>python -m http.server</code>), không mở trực tiếp bằng <code>file://</code>.</p></div>`;
    });
})();
