#!/usr/bin/env python3
"""Build dashboard.html from the newest signals/YYYY-MM-DD/signals.json.

Styled to match convertleads.pro (see DASHBOARD-SPEC.md -> Design rules).
Run after every sweep:  python3 build_dashboard.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SIGNALS_DIR = ROOT / "signals"
OUT = ROOT / "dashboard.html"


def latest_signals() -> dict:
    days = sorted(SIGNALS_DIR.glob("*/signals.json"))
    if not days:
        raise SystemExit("No signals/*/signals.json found — run research_signals.py first.")
    return json.loads(days[-1].read_text(encoding="utf-8"))


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Signals Radar</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
  :root {
    --bg: #FCFCFC;
    --text: #1C1C1C;
    --muted: #6B6B6B;
    --accent: #0080FF;
    --chip-bg: #F0F0F0;
    --card-bg: #FFFFFF;
    --border: #ECECEC;
  }
  * { box-sizing: border-box; }
  html, body {
    margin: 0; padding: 0;
    background: var(--bg);
    color: var(--text);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    -webkit-font-smoothing: antialiased;
  }
  a { color: inherit; text-decoration: none; }

  header.topbar {
    position: sticky; top: 0; z-index: 20;
    display: flex; align-items: center; justify-content: space-between;
    padding: 24px 48px;
    background: rgba(252,252,252,0.8);
    backdrop-filter: blur(10px);
    border-bottom: 1px solid var(--border);
  }
  .brand { font-size: 20px; font-weight: 500; letter-spacing: -0.02em; }
  .brand span { color: var(--muted); font-weight: 300; }

  .tabs { display: flex; gap: 8px; background: var(--chip-bg); padding: 4px; border-radius: 9999px; }
  .tab-btn {
    border: none; background: transparent; cursor: pointer;
    padding: 10px 22px; border-radius: 9999px;
    font-family: inherit; font-size: 14px; font-weight: 500; color: var(--muted);
    transition: all .2s ease;
  }
  .tab-btn.active { background: var(--accent); color: #fff; }

  main { max-width: 1100px; margin: 0 auto; padding: 64px 32px 120px; }
  .tab-panel { display: none; }
  .tab-panel.active { display: block; }

  .section-label {
    font-size: 13px; font-weight: 500; color: var(--muted);
    text-transform: uppercase; letter-spacing: 0.08em;
    margin: 0 0 24px;
  }

  /* KPI tiles */
  .kpis {
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px;
    margin-bottom: 72px;
  }
  .kpi {
    background: var(--card-bg); border: 1px solid var(--border);
    border-radius: 20px; padding: 32px 28px;
  }
  .kpi .num { font-size: 56px; font-weight: 300; line-height: 1; letter-spacing: -0.02em; }
  .kpi .num .accent { color: var(--accent); }
  .kpi .label { margin-top: 12px; font-size: 14px; color: var(--muted); font-weight: 400; }
  .kpi .sub { margin-top: 4px; font-size: 13px; color: var(--muted); font-weight: 300; }

  /* Volume bars */
  .volume { margin-bottom: 72px; }
  .vol-row { display: flex; align-items: center; gap: 16px; margin-bottom: 14px; }
  .vol-source { width: 90px; font-size: 14px; font-weight: 500; flex-shrink: 0; }
  .vol-track { flex: 1; height: 10px; background: var(--chip-bg); border-radius: 9999px; overflow: hidden; }
  .vol-fill { height: 100%; background: var(--accent); border-radius: 9999px; width: 0; transition: width 1s cubic-bezier(.16,1,.3,1); }
  .vol-fill.down { background: #D8D8D8; }
  .vol-count { width: 90px; text-align: right; font-size: 13px; color: var(--muted); flex-shrink: 0; }

  /* Cards */
  .cards { display: flex; flex-direction: column; gap: 14px; }
  .card {
    background: var(--card-bg); border: 1px solid var(--border);
    border-radius: 18px; padding: 22px 26px;
    display: flex; align-items: center; justify-content: space-between; gap: 20px;
    opacity: 0; transform: translateY(10px);
    animation: cardIn .5s ease forwards;
  }
  .card.clickable { cursor: pointer; }
  .card.clickable:hover { border-color: var(--accent); }
  @keyframes cardIn { to { opacity: 1; transform: translateY(0); } }
  .card-main { min-width: 0; }
  .card-title { font-size: 16px; font-weight: 500; margin-bottom: 6px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .card-meta { display: flex; align-items: center; gap: 10px; }
  .chip {
    font-size: 12px; font-weight: 500; color: var(--muted);
    background: var(--chip-bg); padding: 4px 12px; border-radius: 9999px;
  }
  .card-who { font-size: 13px; color: var(--muted); }
  .card-signal { flex-shrink: 0; text-align: right; font-size: 14px; font-weight: 500; color: var(--accent); white-space: nowrap; }
  .read-hint { font-size: 12px; color: var(--accent); font-weight: 500; margin-top: 4px; }

  /* Modal */
  .modal-backdrop {
    display: none; position: fixed; inset: 0; background: rgba(28,28,28,0.5);
    z-index: 50; align-items: center; justify-content: center; padding: 32px;
  }
  .modal-backdrop.open { display: flex; }
  .modal {
    background: var(--card-bg); border-radius: 24px; max-width: 720px; width: 100%;
    max-height: 80vh; display: flex; flex-direction: column; overflow: hidden;
  }
  .modal-head { padding: 28px 32px 16px; border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; align-items: flex-start; gap: 16px; }
  .modal-title { font-size: 20px; font-weight: 500; margin: 0; }
  .modal-close { border: none; background: var(--chip-bg); width: 32px; height: 32px; border-radius: 9999px; cursor: pointer; font-size: 16px; color: var(--muted); flex-shrink: 0; }
  .modal-meta { font-size: 13px; color: var(--muted); margin-top: 8px; }
  .modal-body { padding: 24px 32px; overflow-y: auto; font-size: 14px; line-height: 1.7; white-space: pre-wrap; color: var(--text); }
  .modal-foot { padding: 20px 32px; border-top: 1px solid var(--border); }
  .btn-primary { display: inline-block; background: var(--accent); color: #fff; font-weight: 500; font-size: 14px; padding: 12px 24px; border-radius: 9999px; }

  /* Pipeline tab */
  .pipeline-legend { display: flex; gap: 24px; margin-bottom: 48px; flex-wrap: wrap; }
  .legend-item { display: flex; align-items: center; gap: 8px; font-size: 13px; color: var(--muted); }
  .legend-dot { width: 10px; height: 10px; border-radius: 50%; }
  .dot-source { background: var(--accent); }
  .dot-deep { background: #9B59FF; }
  .dot-local { background: #1C1C1C; }
  .dot-output { background: #00C48C; }

  .flow-row { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-bottom: 10px; }
  .node {
    padding: 14px 20px; border-radius: 9999px; font-size: 13px; font-weight: 500;
    border: 1px solid var(--border); background: var(--card-bg);
    opacity: 0; transform: translateX(-8px); animation: nodeIn .4s ease forwards;
    white-space: nowrap;
  }
  @keyframes nodeIn { to { opacity: 1; transform: translateX(0); } }
  .node.source { border-color: var(--accent); color: var(--accent); }
  .node.deep { border-color: #9B59FF; color: #9B59FF; }
  .node.local { border-color: #1C1C1C; }
  .node.output { border-color: #00C48C; color: #00C48C; }
  .arrow { color: var(--border); font-size: 16px; }

  .pipeline-caption {
    margin-top: 56px; padding: 32px; background: var(--card-bg); border: 1px solid var(--border);
    border-radius: 20px; font-size: 16px; font-weight: 300; line-height: 1.6; color: var(--text);
  }
  .pipeline-caption b { font-weight: 500; color: var(--accent); }

  @media (max-width: 800px) {
    .kpis { grid-template-columns: repeat(2, 1fr); }
    header.topbar { padding: 20px 24px; }
    main { padding: 40px 20px 100px; }
  }
</style>
</head>
<body>

<header class="topbar">
  <div class="brand">Signals Radar <span>· convertleads.pro</span></div>
  <div class="tabs">
    <button class="tab-btn active" data-tab="radar">Radar</button>
    <button class="tab-btn" data-tab="pipeline">Pipeline</button>
  </div>
</header>

<main>
  <section id="radar" class="tab-panel active">
    <div class="kpis">
      <div class="kpi"><div class="num" data-count="__SIGNALS_COUNT__">0</div><div class="label">Signals captured</div></div>
      <div class="kpi"><div class="num"><span data-count="__CHANNELS_GREEN__">0</span><span class="accent">/5</span></div><div class="label">Channels green</div></div>
      <div class="kpi"><div class="num accent" data-count="__LOUDEST_NUM__">0</div><div class="label">Loudest signal</div><div class="sub">__LOUDEST_WHAT__</div></div>
      <div class="kpi"><div class="num" data-count="__DEEP_READS__">0</div><div class="label">Deep reads</div></div>
    </div>

    <p class="section-label">Sweep volume by channel</p>
    <div class="volume" id="volume"></div>

    <p class="section-label">Ranked signals</p>
    <div class="cards" id="cards"></div>
  </section>

  <section id="pipeline" class="tab-panel">
    <div class="pipeline-legend">
      <div class="legend-item"><span class="legend-dot dot-source"></span>External source (free)</div>
      <div class="legend-item"><span class="legend-dot dot-deep"></span>Deep read</div>
      <div class="legend-item"><span class="legend-dot dot-local"></span>Local step</div>
      <div class="legend-item"><span class="legend-dot dot-output"></span>Output</div>
    </div>

    <div class="flow-row" id="flow-top"></div>
    <div class="flow-row" id="flow-bottom"></div>

    <div class="pipeline-caption">
      Every other morning this runs before you're up: five sources scraped, deduped, the top ten
      read in full, saved as markdown + one <code>signals.json</code>, and rendered into this page
      — <b>$0.00 per run, no API keys, no subscription.</b> The watchlist is one small file.
    </div>
  </section>
</main>

<div class="modal-backdrop" id="modal-backdrop">
  <div class="modal">
    <div class="modal-head">
      <div>
        <h3 class="modal-title" id="modal-title"></h3>
        <div class="modal-meta" id="modal-meta"></div>
      </div>
      <button class="modal-close" id="modal-close">&times;</button>
    </div>
    <div class="modal-body" id="modal-body"></div>
    <div class="modal-foot"><a class="btn-primary" id="modal-link" href="#" target="_blank" rel="noopener">Open source &#8599;</a></div>
  </div>
</div>

<script>
const DATA = __DATA_JSON__;

function animateCount(el, target, duration) {
  const start = performance.now();
  function tick(now) {
    const p = Math.min((now - start) / duration, 1);
    const eased = 1 - Math.pow(1 - p, 3);
    el.textContent = Math.round(eased * target).toLocaleString();
    if (p < 1) requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}

document.querySelectorAll('[data-count]').forEach(el => {
  const target = parseInt(el.getAttribute('data-count'), 10) || 0;
  animateCount(el, target, 1200);
});

// Volume bars
const CHANNEL_LABELS = { github: 'GitHub', reddit: 'Reddit', youtube: 'YouTube', mcp: 'MCP', x: 'X' };
const CHANNEL_UNIT = { github: 'repos', reddit: 'posts', youtube: 'videos', mcp: 'servers', x: 'posts' };
const volEl = document.getElementById('volume');
const maxCount = Math.max(1, ...Object.values(DATA.channels).map(c => c.count));
Object.entries(DATA.channels).forEach(([name, ch]) => {
  const row = document.createElement('div');
  row.className = 'vol-row';
  row.innerHTML = `
    <div class="vol-source">${CHANNEL_LABELS[name] || name}</div>
    <div class="vol-track"><div class="vol-fill ${ch.status !== 'ok' ? 'down' : ''}" data-width="${(ch.count / maxCount) * 100}"></div></div>
    <div class="vol-count">${ch.status === 'ok' ? ch.count + ' ' + (CHANNEL_UNIT[name] || 'items') : 'down'}</div>
  `;
  volEl.appendChild(row);
});
setTimeout(() => {
  document.querySelectorAll('.vol-fill').forEach(f => { f.style.width = f.getAttribute('data-width') + '%'; });
}, 100);

// Cards
const cardsEl = document.getElementById('cards');
const ranked = [...DATA.items].sort((a, b) => (b.signal || 0) - (a.signal || 0));
ranked.forEach((item, i) => {
  const clickable = !!item.full_text;
  const card = document.createElement('div');
  card.className = 'card' + (clickable ? ' clickable' : '');
  card.style.animationDelay = (i * 0.03) + 's';
  card.innerHTML = `
    <div class="card-main">
      <div class="card-title">${escapeHtml(item.title)}</div>
      <div class="card-meta">
        <span class="chip">${escapeHtml(item.channel)}</span>
        <span class="card-who">${escapeHtml(item.who || '')}</span>
      </div>
      ${clickable ? '<div class="read-hint">read it here &rarr;</div>' : ''}
    </div>
    <div class="card-signal">${escapeHtml(item.signal_label || '')}</div>
  `;
  if (clickable) {
    card.addEventListener('click', () => openModal(item));
  } else {
    card.addEventListener('click', () => window.open(item.url, '_blank', 'noopener'));
  }
  cardsEl.appendChild(card);
});

function escapeHtml(s) {
  return String(s || '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}

// Modal
const backdrop = document.getElementById('modal-backdrop');
function openModal(item) {
  document.getElementById('modal-title').textContent = item.title;
  document.getElementById('modal-meta').textContent = `${item.channel} · ${item.source || ''} · ${item.scraped_date || item.date || ''}`;
  document.getElementById('modal-body').textContent = item.full_text || '';
  document.getElementById('modal-link').href = item.url;
  backdrop.classList.add('open');
}
function closeModal() { backdrop.classList.remove('open'); }
document.getElementById('modal-close').addEventListener('click', closeModal);
backdrop.addEventListener('click', e => { if (e.target === backdrop) closeModal(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') closeModal(); });

// Tabs
document.querySelectorAll('.tab-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById(btn.dataset.tab).classList.add('active');
    if (btn.dataset.tab === 'pipeline') buildPipeline();
  });
});

// Pipeline nodes
let pipelineBuilt = false;
function buildPipeline() {
  if (pipelineBuilt) return;
  pipelineBuilt = true;
  const top = [
    ['7:30am · every 2 days', 'local'],
    ['Watchlist (yaml)', 'local'],
    ['GitHub', 'source'],
    ['Reddit', 'source'],
    ['YouTube', 'source'],
    ['MCP', 'source'],
    ['X · your login', 'source'],
  ];
  const bottom = [
    ['Dedup', 'local'],
    ['Deep read · top 10, full text', 'deep'],
    ['Notes + signals.json', 'local'],
    ['Dashboard · this page', 'output'],
  ];
  renderFlow('flow-top', top);
  renderFlow('flow-bottom', bottom);
}
function renderFlow(id, nodes) {
  const el = document.getElementById(id);
  nodes.forEach(([label, cls], i) => {
    if (i > 0) {
      const arrow = document.createElement('span');
      arrow.className = 'arrow';
      arrow.textContent = '\\u2192';
      el.appendChild(arrow);
    }
    const n = document.createElement('div');
    n.className = 'node ' + cls;
    n.textContent = label;
    n.style.animationDelay = (i * 0.08) + 's';
    el.appendChild(n);
  });
}
</script>
</body>
</html>
"""


def build() -> None:
    data = latest_signals()
    channels = data["channels"]
    items = data["items"]

    signals_count = len(items)
    channels_green = sum(1 for c in channels.values() if c["status"] == "ok")
    deep_reads = sum(1 for i in items if i.get("full_text"))

    numeric = [i for i in items if i.get("signal", 0) > 0]
    if numeric:
        top = max(numeric, key=lambda i: i["signal"])
        loudest_num = top["signal"]
        loudest_what = f"{top['title']} ({top.get('signal_label', '')})"
    else:
        loudest_num = 0
        loudest_what = "no numeric signal this sweep"

    html = TEMPLATE
    html = html.replace("__SIGNALS_COUNT__", str(signals_count))
    html = html.replace("__CHANNELS_GREEN__", str(channels_green))
    html = html.replace("__LOUDEST_NUM__", str(loudest_num))
    html = html.replace("__LOUDEST_WHAT__", loudest_what.replace('"', "'"))
    html = html.replace("__DEEP_READS__", str(deep_reads))
    html = html.replace("__DATA_JSON__", json.dumps(data, ensure_ascii=False))

    OUT.write_text(html, encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    build()
