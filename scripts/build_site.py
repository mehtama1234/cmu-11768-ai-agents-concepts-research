#!/usr/bin/env python3
"""Build the static Signal Desk editorial reader in site/ using vendored kit/ assets."""
from __future__ import annotations

import hashlib
import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
KIT_SRC = ROOT / "kit"
KIT_DST = SITE / "kit"
WL_DIR = ROOT / "analysis" / "why-ladder"
SYLLABUS_PATH = ROOT / "raw-material" / "course-site" / "syllabus-manifest.json"
SLIDES_INDEX_PATH = ROOT / "raw-material" / "slides" / "slides-index.json"
LABS_PATH = ROOT / "experiments" / "results" / "summary.json"


def esc(s: object) -> str:
    return html.escape(str(s), quote=True)


def copy_kit() -> None:
    if KIT_DST.exists():
        shutil.rmtree(KIT_DST)
    KIT_DST.mkdir(parents=True, exist_ok=True)
    for name in ("tokens.css", "boards.css", "course.css", "site.css", "course.js", "charts.js"):
        src = KIT_SRC / name
        if src.exists():
            shutil.copy2(src, KIT_DST / name)
    for dname in ("fonts",):
        src_d = KIT_SRC / dname
        if src_d.exists():
            shutil.copytree(src_d, KIT_DST / dname)


READER_CSS = """
body {
  font-family: var(--font-serif, Georgia, serif);
  background: var(--bg, #f7f4ee);
  color: var(--ink, #1e1b18);
  margin: 0;
  line-height: 1.62;
}
.desk-nav {
  position: sticky;
  top: 0;
  z-index: 20;
  background: var(--bg, #f7f4ee);
  border-bottom: 1px solid var(--rule, #d8d0c3);
  padding: 0.75rem 1.25rem;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
}
.desk-nav a {
  color: inherit;
  text-decoration: none;
  font-family: var(--font-sans, system-ui, sans-serif);
  font-size: 0.9rem;
  font-weight: 600;
  margin-right: 1rem;
}
.desk-nav a:hover { color: var(--accent, #b54728); }
.desk-wrap { max-width: 1080px; margin: 0 auto; padding: 2rem 1.25rem 4rem; }
.desk-hero {
  background: #1d1815;
  color: #f6f1e8;
  padding: 2.5rem 2rem;
  border-radius: 12px;
  margin-bottom: 2rem;
}
.desk-hero h1 { font-size: clamp(1.75rem, 3.2vw, 2.6rem); margin: 0 0 0.75rem; line-height: 1.15; }
.desk-hero p { max-width: 68ch; color: #dcd3c6; margin: 0 0 1.25rem; }
.desk-stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 0.85rem; margin-top: 1.25rem; }
.desk-stat { background: rgba(255,255,255,0.07); border: 1px solid rgba(255,255,255,0.14); border-radius: 8px; padding: 0.85rem 1rem; }
.desk-stat strong { display: block; font-size: 1.45rem; color: #f4a27e; }
.desk-stat span { font-size: 0.82rem; color: #cfc5b7; font-family: var(--font-sans, system-ui, sans-serif); }
.desk-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1rem; }
.desk-card {
  background: var(--surface, #fbf8f2);
  border: 1px solid var(--rule, #d8d0c3);
  border-radius: 10px;
  padding: 1.15rem 1.25rem;
}
.desk-card h3 { margin: 0.25rem 0 0.5rem; font-size: 1.1rem; }
.desk-card h3 a { color: inherit; text-decoration: none; }
.desk-card h3 a:hover { color: var(--accent, #b54728); }
.pill {
  display: inline-block;
  font-family: var(--font-sans, system-ui, sans-serif);
  font-size: 0.72rem;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  padding: 0.18rem 0.5rem;
  border-radius: 999px;
  border: 1px solid var(--rule, #d8d0c3);
  margin-right: 0.35rem;
  margin-bottom: 0.35rem;
}
.pill-accent { border-color: #b54728; color: #b54728; font-weight: 700; }
.desk-table { width: 100%; border-collapse: collapse; font-size: 0.92rem; }
.desk-table th, .desk-table td { text-align: left; padding: 0.6rem 0.7rem; border-bottom: 1px solid var(--rule, #d8d0c3); vertical-align: top; }
.desk-table th { font-family: var(--font-sans, system-ui, sans-serif); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.03em; }
.bar-row { margin: 0.45rem 0; }
.bar-label { display: flex; justify-content: space-between; font-size: 0.86rem; font-family: var(--font-sans, system-ui, sans-serif); }
.bar-track { height: 10px; background: rgba(128,128,128,0.18); border-radius: 5px; overflow: hidden; margin-top: 3px; }
.bar-fill { height: 100%; background: #b54728; border-radius: 5px; }
.section-title { margin: 2.2rem 0 0.85rem; border-bottom: 2px solid var(--rule, #d8d0c3); padding-bottom: 0.35rem; }
.meta-box { background: rgba(181,71,40,0.06); border-left: 3px solid #b54728; padding: 0.9rem 1.1rem; border-radius: 4px; margin: 1rem 0; }
.theme-btn {
  background: transparent;
  border: 1px solid var(--rule, #d8d0c3);
  color: inherit;
  padding: 0.3rem 0.65rem;
  border-radius: 6px;
  cursor: pointer;
  font-family: var(--font-sans, system-ui, sans-serif);
  font-size: 0.82rem;
}
[data-theme="dark"] body { background: #141210; color: #ece6dc; }
[data-theme="dark"] .desk-nav { background: #141210; border-color: #2f2a25; }
[data-theme="dark"] .desk-card { background: #1d1a17; border-color: #2f2a25; }
[data-theme="dark"] .desk-table th, [data-theme="dark"] .desk-table td { border-color: #2f2a25; }
[data-theme="dark"] .pill { border-color: #3d3630; }
"""


def page_shell(title: str, body: str, depth: int = 0) -> str:
    prefix = "../" * depth
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(title)} · CMU 11-768 Signal Desk</title>
  <link rel="stylesheet" href="{prefix}kit/tokens.css" />
  <link rel="stylesheet" href="{prefix}reader.css" />
</head>
<body>
  <nav class="desk-nav">
    <div>
      <a href="{prefix}index.html">Start</a>
      <a href="{prefix}syllabus.html">Syllabus &amp; Readings</a>
      <a href="{prefix}papers.html">Research Papers</a>
      <a href="{prefix}vision.html">System Design</a>
      <a href="{prefix}labs.html">Interactive Labs</a>
    </div>
    <button class="theme-btn" id="themeToggle" type="button">Toggle theme</button>
  </nav>
  <main class="desk-wrap">
    {body}
  </main>
  <script>
    const root = document.documentElement;
    const saved = localStorage.getItem("cmu11768-theme");
    if (saved) root.setAttribute("data-theme", saved);
    document.getElementById("themeToggle").addEventListener("click", () => {{
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      localStorage.setItem("cmu11768-theme", next);
    }});
  </script>
</body>
</html>
"""


def render_bars(chart: dict) -> str:
    vals = chart["values"]
    max_v = max(vals) if vals and max(vals) > 0 else 1
    rows = []
    for lbl, val in zip(chart["labels"], vals):
        pct = max(2.0, (val / max_v) * 100.0)
        rows.append(
            f'<div class="bar-row">'
            f'<div class="bar-label"><span>{esc(lbl)}</span><strong>{esc(val)} {esc(chart.get("unit", ""))}</strong></div>'
            f'<div class="bar-track"><div class="bar-fill" style="width:{pct:.1f}%"></div></div>'
            f'</div>'
        )
    return "".join(rows)


def main() -> int:
    copy_kit()
    (SITE / "concepts").mkdir(parents=True, exist_ok=True)
    (SITE / "reader.css").write_text(READER_CSS.strip() + "\n", encoding="utf-8")

    syllabus = json.loads(SYLLABUS_PATH.read_text(encoding="utf-8"))
    slides_idx = json.loads(SLIDES_INDEX_PATH.read_text(encoding="utf-8"))
    labs_data = json.loads(LABS_PATH.read_text(encoding="utf-8"))

    packets = []
    for jp in sorted(WL_DIR.glob("*.json")):
        packets.append((jp.stem, json.loads(jp.read_text(encoding="utf-8"))))

    # Group packets by theme preserving order
    themes_order: list[str] = []
    by_theme: dict[str, list[tuple[str, dict]]] = {}
    for stem, pkt in packets:
        th = pkt.get("theme", "Core Concepts")
        if th not in by_theme:
            themes_order.append(th)
            by_theme[th] = []
        by_theme[th].append((stem, pkt))

    # 1. Concept pages
    for stem, pkt in packets:
        wl = pkt["why_ladder"]
        mml = pkt["mml"]
        prov = pkt["provenance"]
        terms_html = "".join(
            f"<li><strong>{esc(t['term'])}</strong>: {esc(t['plain_meaning'])}</li>"
            for t in mml["precise_terms"]
        )
        spans_html = "".join(f"<li>{esc(s)}</li>" for s in mml["evidence"]["source_spans"])
        ew_html = "".join(f'<span class="pill">{esc(w)}</span>' for w in mml["everyday_words"])
        sess_html = "".join(f'<span class="pill pill-accent">{esc(s)}</span>' for s in pkt.get("sessions", []))
        body = f"""
        <p><a href="../index.html">&larr; Back to CMU 11-768 Signal Desk</a></p>
        <div>{sess_html}<span class="pill">{esc(wl['fundamental_limit'])}</span><span class="pill">{esc(pkt['review_status'])}</span></div>
        <h1>{esc(pkt['title'])}</h1>
        <div class="meta-box">
          <strong>Everyday Puzzle:</strong> {esc(mml['question_and_purpose'])}
        </div>
        <h2 class="section-title">Layer 1 · Everyday Answer</h2>
        <div>{ew_html}</div>
        <p>{esc(mml['layer_1_plain_answer'])}</p>
        <p><strong>What changes the answer:</strong> {esc(mml['answer_changing_condition'])}</p>

        <h2 class="section-title">5-Rung Why-Ladder</h2>
        <ol>
          <li><strong>What changed:</strong> {esc(wl['what_changed'])}</li>
          <li><strong>Why it helps:</strong> {esc(wl['why_it_helps'])}</li>
          <li><strong>Why that matters ({esc(wl['fundamental_limit'])}):</strong> {esc(wl['why_that_matters'])}</li>
          <li><strong>Simple picture:</strong> {esc(wl['simple_picture'])}</li>
          <li><strong>Disproof test:</strong> {esc(wl['disproof_test'])}</li>
        </ol>

        <h2 class="section-title">Layer 2 · Analogy, Break Point &amp; Transfer Check</h2>
        <p><strong>Familiar situation:</strong> {esc(mml['familiar_situation'])}</p>
        <p><strong>What the analogy does not preserve:</strong> {esc(mml['what_analogy_does_not_preserve'])}</p>
        <div class="desk-card">
          <h3>Transfer Puzzle</h3>
          <p>{esc(mml['transfer']['unfamiliar_puzzle'])}</p>
          <details>
            <summary><strong>Reveal Rubric &amp; Mechanism</strong></summary>
            <p><em>Same mechanism:</em> {esc(mml['transfer']['same_mechanism_note'])}</p>
            <ul>
              <li><strong>Strong:</strong> {esc(mml['rubric']['strong'])}</li>
              <li><strong>Partial:</strong> {esc(mml['rubric']['partial'])}</li>
              <li><strong>Misconception:</strong> {esc(mml['rubric']['misconception'])}</li>
            </ul>
          </details>
        </div>

        <h2 class="section-title">Layer 3 · Technical Terms &amp; Provenance</h2>
        <ul>{terms_html}</ul>
        <p><strong>Pinned Source:</strong> <code>{esc(prov['source'])}</code> (SHA-256: <code>{esc(prov['sha256'][:16])}…</code> · scope: <code>{esc(prov['inspection_scope'])}</code>)</p>
        <ul>{spans_html}</ul>
        <p><strong>Evidence boundaries:</strong> {esc(mml['evidence']['evidence_boundaries'])}</p>
        """
        (SITE / "concepts" / f"{stem}.html").write_text(page_shell(pkt["title"], body, depth=1), encoding="utf-8")

    # 2. Index page
    theme_sections = []
    for idx_t, th in enumerate(themes_order, 1):
        cards = []
        for stem, pkt in by_theme[th]:
            wl = pkt["why_ladder"]
            mml = pkt["mml"]
            sess = " · ".join(pkt.get("sessions", []))
            cards.append(f"""
            <article class="desk-card">
              <div><span class="pill pill-accent">{esc(sess)}</span><span class="pill">{esc(wl['fundamental_limit'])}</span></div>
              <h3><a href="concepts/{esc(stem)}.html">{esc(pkt['title'])}</a></h3>
              <p>{esc(mml['question_and_purpose'])}</p>
            </article>
            """)
        theme_sections.append(f'<h2 class="section-title">Theme {idx_t} · {esc(th)}</h2><div class="desk-grid">{"".join(cards)}</div>')

    index_body = f"""
    <section class="desk-hero">
      <div class="pill" style="border-color:rgba(255,255,255,0.3);color:#f4a27e;">CMU 11-768 · Fall 2026 · Graham Neubig &amp; Daniel Fried</div>
      <h1>AI Agents from First Principles: Harness, Evals, RL Systems &amp; Trust</h1>
      <p>Evidence-pinned 5-Rung Why-Ladder and 3-Layer Plain-Language briefs covering all 30 sessions, 21 ingested slide decks, 75 syllabus readings, Assignments 1–3, and 6 deterministic zero-GPU verification labs.</p>
      <div class="desk-stats">
        <div class="desk-stat"><strong>{len(packets)}</strong><span>Agent Mechanisms Unpacked</span></div>
        <div class="desk-stat"><strong>{slides_idx['slides_ingested']} / 21</strong><span>Slide Decks ({slides_idx['total_pages']} pages)</span></div>
        <div class="desk-stat"><strong>{syllabus['readings_count']}</strong><span>Pinned Syllabus Readings</span></div>
        <div class="desk-stat"><strong>{labs_data['lab_count']}</strong><span>Hands-On Agent Experiments</span></div>
      </div>
    </section>
    {"".join(theme_sections)}
    """
    (SITE / "earlier-index.html").write_text(page_shell("How Agents Work", index_body, depth=0), encoding="utf-8")

    # 3. Syllabus & Readings page
    rows_html = []
    for i, s in enumerate(syllabus["schedule"], 1):
        sl = (s.get("slides") or {}).get("url")
        rec = (s.get("recording") or {}).get("url")
        links = []
        if sl:
            full_sl = sl if sl.startswith("http") else f"https://www.cmu-agents.com{sl}"
            links.append(f'<a href="{esc(full_sl)}" target="_blank" rel="noopener">Slides PDF</a>')
        if rec:
            links.append(f'<a href="{esc(rec)}" target="_blank" rel="noopener">YouTube</a>')
        rlist = s.get("readings") or []
        rhtml = ""
        if rlist:
            items = "".join(f'<li><a href="{esc(r["url"])}" target="_blank" rel="noopener">{esc(r["label"])}</a></li>' for r in rlist)
            rhtml = f"<details><summary>{len(rlist)} readings</summary><ul>{items}</ul></details>"
        rows_html.append(f"""
        <tr>
          <td>{i}</td>
          <td>{esc(s.get('date', ''))}</td>
          <td>{esc(s.get('module') or '—')}</td>
          <td><strong>{esc(s.get('title', ''))}</strong>{rhtml}</td>
          <td>{' · '.join(links) if links else '—'}</td>
        </tr>
        """)
    assign_cards = "".join(
        f'<div class="desk-card"><span class="pill pill-accent">Due {esc(a.get("dueDate", ""))}</span>'
        f'<h3><a href="{esc(a.get("url", "#"))}" target="_blank" rel="noopener">{esc(a["title"])}</a></h3>'
        f'<p>{esc(a.get("summary", ""))}</p></div>'
        for a in syllabus["assignments"]
    )
    syl_body = f"""
    <h1>CMU 11-768 Complete 30-Session Syllabus, Assignments &amp; Readings</h1>
    <p>Extracted directly from <code>cmu-agents.com</code> (SHA-256 pinned in <code>raw-material/course-site/</code>).</p>
    <h2 class="section-title">Assignments &amp; Project</h2>
    <div class="desk-grid">{assign_cards}</div>
    <h2 class="section-title">Full Schedule &amp; 75 Primary Readings</h2>
    <table class="desk-table">
      <thead><tr><th>#</th><th>Date</th><th>Module</th><th>Session &amp; Readings</th><th>Materials</th></tr></thead>
      <tbody>{"".join(rows_html)}</tbody>
    </table>
    """
    (SITE / "syllabus.html").write_text(page_shell("Syllabus & Readings", syl_body, depth=0), encoding="utf-8")

    # 4. Zero-GPU Labs page
    lab_cards = []
    for lid, lab in labs_data["labs"].items():
        lab_cards.append(f"""
        <article class="desk-card">
          <span class="pill pill-accent">Measured Local Run</span>
          <h3>{esc(lab['title'])}</h3>
          {render_bars(lab['chart'])}
          <details style="margin-top:0.75rem"><summary>Raw JSON Metrics</summary><pre style="overflow:auto;font-size:0.78rem">{esc(json.dumps(lab['metrics'], indent=2))}</pre></details>
        </article>
        """)
    labs_body = f"""
    <h1>Hands-On Agent Experiments</h1>
    <p>Deterministic pure-Python experiments (<code>experiments/run_all.py</code>) verifying each CMU 11-768 theme's core mechanism and boundary condition.</p>
    <div class="desk-grid">{"".join(lab_cards)}</div>
    """
    (SITE / "labs.html").write_text(page_shell("Interactive Labs", labs_body, depth=0), encoding="utf-8")

    # 4b. Papers Matrix page (61 arXiv papers)
    papers_path = ROOT / "research" / "papers" / "papers-matrix.json"
    if papers_path.is_file():
        pm = json.loads(papers_path.read_text(encoding="utf-8"))
        hl = pm["by_half_life"]
        p_rows = []
        for r in pm["papers"]:
            p_rows.append(
                f"<tr><td><a href='{esc(r['url'])}' target='_blank' rel='noopener'><code>{esc(r['arxiv_id'])}</code></a></td>"
                f"<td>{esc(r['published'])}</td>"
                f"<td><strong>{esc(r['label'])}</strong><br><small>{esc(r['core_finding'])}</small></td>"
                f"<td><span class='pill'>{esc(r['fundamental_limit'])}</span><span class='pill pill-accent'>{esc(r['half_life'])}</span></td>"
                f"<td>{esc(r['platform_plane'])}</td></tr>"
            )
        papers_body = f"""
        <h1>Primary Papers &amp; Findings Matrix ({pm['total_papers']} arXiv Papers)</h1>
        <p>Every arXiv paper linked in the CMU 11-768 syllabus, classified by fundamental limit, platform plane, and half-life (<code>durable_law</code>: {hl.get('durable_law',0)} · <code>active_systems_moat</code>: {hl.get('active_systems_moat',0)} · <code>temporary_harness_patch</code>: {hl.get('temporary_harness_patch',0)}).</p>
        <table class="desk-table">
          <thead><tr><th>arXiv</th><th>Date</th><th>Paper &amp; Grounded Finding</th><th>Limit &amp; Half-Life</th><th>Platform Plane</th></tr></thead>
          <tbody>{"".join(p_rows)}</tbody>
        </table>
        """
        (SITE / "papers.html").write_text(page_shell("Papers Matrix", papers_body, depth=0), encoding="utf-8")

    # 4c. System Design page (Multi-Product Company + Codex Handoff)
    vision_docs = [
        ("PLATFORM-NORTH-STAR.md", "Platform North Star (4-Plane Agent OS Substrate)"),
        ("PRODUCT-PORTFOLIO.md", "4 North-Star Vertical Products (ForgeProof · VaultOps · CiteDesk · ScottyStudio)"),
        ("SYSTEM-DESIGN-BACKEND.md", "Backend System Design (Postgres/TITO, Credential Proxy, Async GRPO)"),
        ("SYSTEM-DESIGN-FRONTEND.md", "Frontend & UX System Design (Post-IDE Supervision Surface)"),
        ("CODEX-HANDOFF-SPEC.md", "Codex Engineering Handoff Specification & Acceptance Tests"),
    ]
    v_cards = []
    for fname, vtitle in vision_docs:
        vp = ROOT / "research" / "vision" / fname
        if vp.is_file():
            content = vp.read_text(encoding="utf-8")
            v_cards.append(
                f'<details class="desk-card" style="margin-bottom:1rem" open>'
                f'<summary style="cursor:pointer;font-size:1.08rem;font-weight:700">{esc(vtitle)} (<code>research/vision/{esc(fname)}</code>)</summary>'
                f'<pre style="white-space:pre-wrap;font-family:var(--font-sans,system-ui,sans-serif);font-size:0.88rem;margin-top:0.8rem">{esc(content)}</pre>'
                f'</details>'
            )
    vision_body = f"""
    <section class="desk-hero">
      <div class="pill" style="border-color:rgba(255,255,255,0.3);color:#f4a27e;">Multi-Product Agent Company Blueprint</div>
      <h1>4-Plane Agent OS Substrate &amp; 4 North-Star Products</h1>
      <p>Implementation-ready backend, frontend, product portfolio, and Codex handoff specifications grounded in the 6 fundamental limits and 61 primary papers.</p>
    </section>
    {"".join(v_cards)}
    """
    (SITE / "vision.html").write_text(page_shell("System Design", vision_body, depth=0), encoding="utf-8")

    # 5. Manifest with SHA-256 hashes
    manifest_files = {}
    for p in sorted(SITE.rglob("*.html")):
        rel = str(p.relative_to(SITE))
        manifest_files[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    (SITE / "manifest.json").write_text(json.dumps({
        "course": "CMU 11-768: AI Agents (Fall 2026)",
        "html_pages": len(manifest_files),
        "files": manifest_files,
    }, indent=2) + "\n", encoding="utf-8")

    print(f"Built {len(manifest_files)} HTML pages in {SITE} -> manifest.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
