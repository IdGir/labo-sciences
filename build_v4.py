# -*- coding: utf-8 -*-
"""Reconstruit index.html : restaure le CSS d'origine, ajoute le CSS v4 (grands cadres,
12 thèmes, navigation par pages), le HTML des pages et le JS (thèmes, pages, voix)."""
import subprocess, io, re, sys

PATH = "index.html"
REPO = "."

cur = io.open(PATH, encoding="utf-8").read()
base = subprocess.run(["git", "-C", REPO, "show", "HEAD:index.html"],
                      capture_output=True, text=True, encoding="utf-8").stdout
if not base:
    sys.exit("git show a echoue")

# --- 1. CSS d'origine (entre <style> et </style> dans HEAD) ---
b_s = base.index("<style>") + len("<style>")
b_e = base.index("</style>")
orig_css = base[b_s:b_e]
assert "--bg-body" in orig_css and ".observation-block" in orig_css
print("CSS d'origine recupere :", len(orig_css), "caracteres")

# --- 2. Reinsere le CSS d'origine juste apres <style> (le CSS v4 reste apres -> il gagne) ---
marker = "<style>\n"
i = cur.index(marker) + len(marker)
cur = cur[:i] + orig_css + "\n" + cur[i:]
print("CSS d'origine restaure")

# --- 3. Suffixe CSS v4.1 (pages, 12 themes, pager, tres grands cadres) ---
css = r"""
  /* ==================================================================
     v4.1 — GRANDS CADRES, 12 THEMES, NAVIGATION PAR PAGES
     (charge en dernier : ces regles priment sur la feuille d'origine)
  ================================================================== */
  @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Baloo+2:wght@400;600;800&family=Nunito:wght@400;600;800&display=swap');

  html { font-size: 19px; }
  :root {
    --font-main: 'Fredoka','Baloo 2','Nunito','Segoe UI',system-ui,sans-serif;
    --font-ui: 'Nunito','Fredoka',system-ui,sans-serif;
    --radius: 22px;
    --shadow: 0 10px 32px rgba(0,0,0,.10);
    --focus-ring: rgba(217,70,239,.28);
  }
  body {
    font-family: var(--font-main);
    font-size: 1.02rem;
    line-height: 1.75;
    padding: 22px;
    transition: background .3s ease, color .3s ease;
  }
  .app-container {
    max-width: 1120px;
    padding: 30px;
    border-radius: 30px;
    border: 3px solid var(--border);
    box-shadow: 0 18px 60px rgba(0,0,0,.16);
  }

  /* ---------------- 12 THEMES ---------------- */
  body.theme-pastel {
    --bg-body:#fdf4ff; --bg-paper:#ffffff; --ink:#2d1b3d; --ink-light:#6b4c7a;
    --border:#ecc7f7; --accent:#d946ef; --accent-hover:#c026d3; --danger:#ef4444;
    --header-bg:#faf3ff; --phase-bg:#fdf7ff; --trigger-bg:#fef7e8; --trigger-border:#fbd38d;
  }
  body.theme-pastel-soft {
    --bg-body:#effcfa; --bg-paper:#ffffff; --ink:#134e4a; --ink-light:#2c8f86;
    --border:#a7ede3; --accent:#0d9488; --accent-hover:#0f766e; --danger:#f97316;
    --header-bg:#ecfdf7; --phase-bg:#f2fdfb; --trigger-bg:#e6fffb; --trigger-border:#5eead4;
  }
  body.theme-sunshine {
    --bg-body:#fffaeb; --bg-paper:#ffffff; --ink:#78350f; --ink-light:#b45309;
    --border:#fbe3a4; --accent:#f59e0b; --accent-hover:#d97706; --danger:#ec4899;
    --header-bg:#fefce8; --phase-bg:#fffdf3; --trigger-bg:#fef9c3; --trigger-border:#facc15;
  }
  body.theme-candy {
    --bg-body:#fdf1f7; --bg-paper:#ffffff; --ink:#831843; --ink-light:#c0265f;
    --border:#fbcfe8; --accent:#ec4899; --accent-hover:#db2777; --danger:#f97316;
    --header-bg:#fdf2f8; --phase-bg:#fdf5f9; --trigger-bg:#fce7f3; --trigger-border:#f9a8d4;
  }
  body.theme-jungle {
    --bg-body:#eefdf5; --bg-paper:#ffffff; --ink:#064e3b; --ink-light:#0f8a63;
    --border:#a7f3d0; --accent:#10b981; --accent-hover:#059669; --danger:#ec4899;
    --header-bg:#f0fdf4; --phase-bg:#f4fdf8; --trigger-bg:#d1fae5; --trigger-border:#6ee7b7;
  }
  body.theme-sunset {
    --bg-body:#fff7ed; --bg-paper:#ffffff; --ink:#7c2d12; --ink-light:#c2410c;
    --border:#fed7aa; --accent:#f97316; --accent-hover:#ea580c; --danger:#db2777;
    --header-bg:#fff8f1; --phase-bg:#fffaf5; --trigger-bg:#ffedd5; --trigger-border:#fdba74;
  }
  body.theme-minimal {
    --bg-body:#f7f7f8; --bg-paper:#ffffff; --ink:#171717; --ink-light:#525252;
    --border:#e4e4e7; --accent:#404040; --accent-hover:#171717; --danger:#dc2626;
    --header-bg:#fafafa; --phase-bg:#ffffff; --trigger-bg:#f4f4f5; --trigger-border:#d4d4d8;
  }
  body.theme-rainbow {
    --bg-body:linear-gradient(135deg,#fdf4ff 0%,#effcfa 25%,#fffaeb 50%,#eefdf5 75%,#fdf1f7 100%);
    --bg-paper:#ffffff; --ink:#2d1b3d; --ink-light:#6b4c7a;
    --border:#ecc7f7; --accent:#d946ef; --accent-hover:#c026d3; --danger:#ef4444;
    --header-bg:linear-gradient(90deg,#fae8ff,#ccfbf1,#fef3c7,#d1fae5,#fce7f3);
    --phase-bg:#fdf7ff; --trigger-bg:#fef7e8; --trigger-border:#fbd38d;
  }
  body.theme-space {
    --bg-body:#080f1e; --bg-paper:#0f172a; --ink:#f1f5f9; --ink-light:#a5b4fc;
    --border:#25324b; --accent:#60a5fa; --accent-hover:#3b82f6; --danger:#f87171;
    --header-bg:#111c31; --phase-bg:#0c1526; --trigger-bg:#1b2b47; --trigger-border:#3b82f6;
  }
  body.theme-forest-dark {
    --bg-body:#052014; --bg-paper:#0a3020; --ink:#e9fdf2; --ink-light:#8fe3b4;
    --border:#14532d; --accent:#4ade80; --accent-hover:#22c55e; --danger:#fb923c;
    --header-bg:#0a3b26; --phase-bg:#072817; --trigger-bg:#124a2e; --trigger-border:#4ade80;
  }
  body.theme-ocean {
    --bg-body:#08192b; --bg-paper:#0e2439; --ink:#eef9ff; --ink-light:#8fd4f5;
    --border:#1d3b57; --accent:#38bdf8; --accent-hover:#0ea5e9; --danger:#fda4af;
    --header-bg:#102a41; --phase-bg:#0a1e31; --trigger-bg:#163753; --trigger-border:#38bdf8;
  }
  body.theme-night {
    --bg-body:#170a26; --bg-paper:#22103a; --ink:#faf5ff; --ink-light:#d8b4fe;
    --border:#3d1a5c; --accent:#c084fc; --accent-hover:#a855f7; --danger:#f87171;
    --header-bg:#25123d; --phase-bg:#1b0b2c; --trigger-bg:#33205a; --trigger-border:#c084fc;
  }
  body[class*="theme-"] { background: var(--bg-body); color: var(--ink); }
  body[class*="theme-"] .app-container { background: var(--bg-paper); color: var(--ink); }
  body[class*="theme-"] .section-block,
  body[class*="theme-"] .observation-block,
  body[class*="theme-"] .modal-box,
  body[class*="theme-"] .trigger-card { background: var(--phase-bg); border-color: var(--border); }
  body[class*="theme-"] .section-header,
  body[class*="theme-"] .lab-header,
  body[class*="theme-"] .compact-meta { background: var(--header-bg); border-color: var(--border); }
  body[class*="theme-"] .trigger-card { background: var(--trigger-bg); border-color: var(--trigger-border); }
  body[class*="theme-"] .meta-group input,
  body[class*="theme-"] .meta-group select,
  body[class*="theme-"] textarea,
  body[class*="theme-"] .scaffolding-select,
  body[class*="theme-"] .pyp-input,
  body[class*="theme-"] .code-input { background: var(--bg-paper); color: var(--ink); border-color: var(--border); }
  body[class*="theme-"] .char-count,
  body[class*="theme-"] .lab-footer,
  body[class*="theme-"] .meta-group label { color: var(--ink-light); }

  /* ---------------- EN-TETE ---------------- */
  .lab-header { padding: 22px 26px; margin: -30px -30px 26px -30px; border-radius: 30px 30px 0 0; border-bottom: 4px solid var(--accent); }
  .lab-title { font-size: 1.85rem; font-weight: 700; color: var(--accent); }
  .lab-title .icon { font-size: 2.6rem; display:inline-block; animation: pop 3s ease-in-out infinite; }
  @keyframes pop { 0%,100%{transform:rotate(-6deg) scale(1);} 50%{transform:rotate(6deg) scale(1.08);} }

  /* ---------------- BOUTONS TRES GRANDS ---------------- */
  .btn {
    min-height: 56px; padding: 14px 26px; font-size: 1rem; font-weight: 700;
    font-family: var(--font-ui); border-radius: 16px; gap: 8px;
    transition: transform .18s cubic-bezier(.34,1.56,.64,1), box-shadow .2s, background .2s;
  }
  .btn:hover { transform: translateY(-3px) scale(1.03); }
  .btn:active { transform: translateY(1px) scale(.98); }
  .btn-small { min-height: 46px; padding: 10px 18px; font-size: .92rem; border-radius: 13px; }
  .btn-icon { width: 56px; height: 56px; font-size: 1.35rem; }
  .btn-primary { background: var(--accent); color: #fff; box-shadow: 0 6px 18px var(--focus-ring); }
  .btn-primary:hover { background: var(--accent-hover); }
  .btn-secondary { background: var(--header-bg); color: var(--ink); border: 2px solid var(--border); }
  .btn-secondary:hover { background: var(--trigger-bg); border-color: var(--accent); color: var(--accent); }
  .btn-danger { background: var(--danger); color:#fff; }
  .btn:focus-visible, input:focus-visible, select:focus-visible, textarea:focus-visible {
    outline: 4px solid var(--focus-ring); outline-offset: 2px;
  }

  /* ---------------- GAMIFICATION ---------------- */
  .gamify-bar {
    padding: 18px 22px; border-radius: 22px; margin-bottom: 24px; font-size: 1.05rem;
    border: 3px solid var(--border); box-shadow: 0 8px 24px rgba(0,0,0,.08);
    background: linear-gradient(135deg, var(--trigger-bg) 0%, var(--header-bg) 100%);
    color: var(--ink); flex-wrap: wrap; gap: 12px;
  }
  .badge-pill {
    background: var(--accent); color:#fff; font-weight: 700; padding: 8px 16px;
    border-radius: 30px; font-size: .9rem; box-shadow: 0 4px 12px var(--focus-ring);
    white-space: nowrap;
  }
  #themeSelector {
    min-height: 52px; padding: 10px 16px; font-size: .95rem; font-weight: 600;
    border-radius: 14px; border: 3px solid var(--border);
    background: var(--bg-paper); color: var(--ink); cursor: pointer; font-family: var(--font-ui);
  }
  #btnThemeToggle { min-height: 52px; padding: 10px 16px; font-size: .95rem; border-radius: 14px; }

  /* ---------------- NAVIGATION PAR PAGES ---------------- */
  .page-nav {
    display: flex; gap: 10px; flex-wrap: wrap; justify-content: center;
    position: sticky; top: 0; z-index: 500;
    padding: 12px; margin: 0 0 26px; border-radius: 20px;
    background: var(--header-bg); border: 3px solid var(--border);
    box-shadow: 0 6px 20px rgba(0,0,0,.10);
  }
  .page-btn {
    min-height: 58px; padding: 12px 22px; font-size: 1rem; font-weight: 700;
    font-family: var(--font-ui); border-radius: 16px;
    border: 3px solid var(--border); background: var(--bg-paper);
    color: var(--ink-light); cursor: pointer; display: inline-flex; align-items: center;
    gap: 8px; transition: transform .18s cubic-bezier(.34,1.56,.64,1), background .2s, color .2s;
  }
  .page-btn:hover { transform: translateY(-3px); border-color: var(--accent); color: var(--accent); }
  .page-btn.active { background: var(--accent); color:#fff; border-color: var(--accent); box-shadow: 0 8px 22px var(--focus-ring); }
  .page-btn .num {
    display:inline-flex; align-items:center; justify-content:center;
    width: 28px; height: 28px; border-radius: 50%; background: rgba(255,255,255,.35);
    font-size: .85rem; font-weight: 800;
  }
  .page-btn:not(.active) .num { background: var(--trigger-bg); color: var(--ink-light); }
  body.pyp-mode .page-btn.pyp-only { display: inline-flex !important; }

  .page-content { display: none; animation: pageIn .35s ease both; }
  .page-content.active { display: block; }
  @keyframes pageIn { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
  .page-content.pyp-only { display: none !important; }
  body.pyp-mode .page-content.pyp-only.active { display: block !important; }

  .page-title {
    font-size: 1.5rem; font-weight: 700; color: var(--accent);
    margin: 0 0 6px; display: flex; align-items: center; gap: 10px;
  }
  .page-sub { font-size: .95rem; color: var(--ink-light); margin-bottom: 20px; }

  /* Pager bas de page */
  .page-pager {
    display: flex; justify-content: space-between; gap: 14px; flex-wrap: wrap;
    margin: 8px 0 26px; padding: 16px 0; border-top: 2px dashed var(--border);
  }
  .page-pager .btn { flex: 1 1 200px; }

  /* ---------------- SECTIONS / CARTES ENORMEES ---------------- */
  .section-block { border-radius: 24px; border: 3px solid var(--border); margin-bottom: 28px; box-shadow: 0 8px 26px rgba(0,0,0,.08); overflow: hidden; }
  .section-header { padding: 20px 24px; border-bottom: 3px solid var(--border); }
  .section-header h2 { font-size: 1.25rem; gap: 10px; }
  .section-header h2 .badge { font-size: .8rem; padding: 4px 12px; border-radius: 12px; }
  .section-content { padding: 24px; }

  .observation-block { border-radius: 20px; border: 3px solid var(--border); padding: 24px; margin-bottom: 22px; background: var(--bg-paper); }
  .obs-header { gap: 14px; margin-bottom: 16px; }
  .obs-type { font-size: .88rem; padding: 7px 14px; border-radius: 12px; letter-spacing: .2px; }
  .datetime-input { font-size: .95rem; padding: 8px 12px; border-radius: 12px; min-width: 210px; min-height: 46px; }

  .img-zone { min-height: 210px; border-radius: 20px; border: 3px dashed var(--border); padding: 26px; margin: 16px 0; }
  .img-zone img { max-height: 340px; border-radius: 14px; }
  .img-zone .placeholder { font-size: 1rem; }
  .img-actions button { min-height: 50px; }

  .text-zone textarea { min-height: 170px; padding: 18px; font-size: 1.02rem; line-height: 1.8; border-radius: 16px; border: 3px solid var(--border); font-family: var(--font-main); }
  .scaffolding-select { padding: 14px 16px; font-size: .98rem; font-weight: 600; border-radius: 16px; border: 3px solid var(--border); min-height: 56px; }
  .char-count { font-size: .88rem; margin-top: 8px; }

  .compact-meta { padding: 20px 24px; border-radius: 20px; border: 3px dashed var(--border); gap: 18px; margin-bottom: 24px; }
  .meta-group label { font-size: .82rem; letter-spacing: .6px; }
  .meta-group input, .meta-group select { padding: 14px 16px; font-size: 1rem; border-radius: 14px; border: 3px solid var(--border); min-height: 56px; font-family: var(--font-main); }

  .triggers-grid { grid-template-columns: repeat(auto-fill, minmax(290px,1fr)); gap: 20px; }
  .trigger-card { border-radius: 20px; padding: 26px; min-height: 230px; border-width: 3px; }
  .trigger-card .emoji { font-size: 3.2rem; }
  .trigger-card .title { font-size: 1.12rem; }
  .trigger-card .teaser { font-size: .92rem; }

  /* ---------------- FLOTTANTS ---------------- */
  .floating-nav { position: fixed; right: 22px; bottom: 22px; display: flex; flex-direction: column; gap: 12px; z-index: 1200; }
  .fab-btn {
    width: 62px; height: 62px; border-radius: 50%; border: none; cursor: pointer;
    background: var(--accent); color: #fff; font-size: 1.5rem; display: flex;
    align-items: center; justify-content: center; box-shadow: 0 8px 22px rgba(0,0,0,.25);
    transition: transform .18s cubic-bezier(.34,1.56,.64,1), background .2s;
  }
  .fab-btn:hover { transform: scale(1.1); background: var(--accent-hover); }
  .fab-btn.listening { background: var(--danger); animation: pulseMic 1s infinite; }
  @keyframes pulseMic { 0%,100%{ transform: scale(1);} 50%{ transform: scale(1.12);} }

  .voice-btn {
    min-height: 46px; padding: 8px 16px; font-size: .9rem; font-weight: 700;
    border-radius: 12px; border: 2px solid var(--border); background: var(--header-bg);
    color: var(--ink); cursor: pointer; margin-left: 8px; font-family: var(--font-ui);
  }
  .voice-btn:hover { border-color: var(--accent); color: var(--accent); }

  /* ---------------- MODALES ---------------- */
  .modal-box { border-radius: 26px; border: 3px solid var(--border); padding: 28px; max-width: 620px; }
  .modal-box h3 { font-size: 1.35rem; color: var(--accent); border-bottom: 2px solid var(--border); padding-bottom: 12px; margin-bottom: 18px; }
  .modal-box.modal-large { max-width: 1060px; }
  .modal-actions { gap: 12px; }

  /* ---------------- RESPONSIVE ---------------- */
  @media (max-width: 780px) {
    html { font-size: 17.5px; }
    body { padding: 10px; }
    .app-container { padding: 16px; border-radius: 20px; border-width: 2px; }
    .lab-header { margin: -16px -16px 18px -16px; padding: 16px; flex-direction: column; align-items: flex-start; }
    .lab-title { font-size: 1.45rem; }
    .section-content, .observation-block { padding: 16px; }
    .page-nav { position: static; padding: 10px; gap: 8px; }
    .page-btn { flex: 1 1 calc(50% - 8px); justify-content: center; padding: 10px 12px; font-size: .92rem; }
    .compact-meta { flex-direction: column; align-items: stretch; }
    .meta-group { min-width: 100%; }
    .triggers-grid { grid-template-columns: 1fr; }
    .floating-nav { right: 12px; bottom: 12px; gap: 9px; }
    .fab-btn { width: 54px; height: 54px; font-size: 1.3rem; }
    .gamify-bar { flex-direction: column; align-items: flex-start; }
    .text-zone textarea { min-height: 140px; }
  }

  @media print {
    .page-nav, .page-pager, .floating-nav, .gamify-bar, .progress-wrap, .save-reminder { display: none !important; }
    .page-content { display: block !important; }
    .app-container { border: none; box-shadow: none; max-width: 100%; padding: 0; }
    body { background: #fff !important; color: #000 !important; padding: 0; }
  }
"""
pos = cur.rindex("</style>")
cur = cur[:pos] + css + cur[pos:]
print("CSS v4.1 ajoute")

# --- 4. body : theme par defaut ---
cur = cur.replace("<body>\n", '<body class="theme-pastel">\n', 1)

# --- 5. Selecteur de themes : 12 options + bascule clair/sombre ---
old_sel_start = cur.index('<select id="themeSelector"')
old_sel_end = cur.index("</select>", old_sel_start) + len("</select>")
themes = [
    ("theme-pastel", "🌸 Pastel magique"),
    ("theme-pastel-soft", "🌿 Menthe douce"),
    ("theme-sunshine", "☀️ Soleil doré"),
    ("theme-candy", "🍬 Bonbon rose"),
    ("theme-jungle", "🌴 Jungle"),
    ("theme-sunset", "🌅 Coucher de soleil"),
    ("theme-minimal", "⬜ Minimal"),
    ("theme-rainbow", "🌈 Arc-en-ciel"),
    ("theme-space", "🚀 Espace (sombre)"),
    ("theme-forest-dark", "🌲 Forêt de nuit (sombre)"),
    ("theme-ocean", "🌊 Océan (sombre)"),
    ("theme-night", "🌙 Nuit étoilée (sombre)"),
]
opts = "".join('\n        <option value="%s">%s</option>' % (v, l) for v, l in themes)
new_sel = ('<select id="themeSelector" class="pyp-input" title="Choisir les couleurs du cahier">'
           + opts + '\n      </select>\n'
           '      <button type="button" class="btn btn-secondary" id="btnThemeToggle" title="Basculer clair / sombre">🌙 Mode sombre</button>')
cur = cur[:old_sel_start] + new_sel + cur[old_sel_end:]
print("12 themes dans le selecteur")

# --- 6. Navigation par pages (HTML) ---
nav = """
  <!-- ========== NAVIGATION PAR PAGES (v4) ========== -->
  <nav class="page-nav" id="pageNav" role="tablist" aria-label="Pages du cahier">
    <button class="page-btn" type="button" role="tab" data-page="page-meta" aria-selected="true"><span class="num">1</span> Infos</button>
    <button class="page-btn" type="button" role="tab" data-page="page-initial" aria-selected="false"><span class="num">2</span> Idées de départ</button>
    <button class="page-btn" type="button" role="tab" data-page="page-triggers" aria-selected="false"><span class="num">3</span> Scénarios</button>
    <button class="page-btn" type="button" role="tab" data-page="page-phases" aria-selected="false"><span class="num">4</span> Phases</button>
    <button class="page-btn" type="button" role="tab" data-page="page-conclusion" aria-selected="false"><span class="num">5</span> Conclusion</button>
    <button class="page-btn pyp-only" type="button" role="tab" data-page="page-pyp" aria-selected="false"><span class="num">6</span> Cadre PYP</button>
    <button class="page-btn pyp-only" type="button" role="tab" data-page="page-action" aria-selected="false"><span class="num">7</span> Action</button>
  </nav>
"""
anchor = '  <!-- ========== AVANCEMENT (mode PYP) ========== -->'
cur = cur.replace(anchor, nav + "\n" + anchor, 1)

# --- 7. Encapsulation des sections dans des pages ---
def wrap(start_tag, page_id, first_page=False):
    global cur
    assert start_tag in cur, start_tag
    cls = "page-content active" if first_page else "page-content"
    extra = " pyp-only" if page_id in ("page-pyp", "page-action") else ""
    cur = cur.replace(start_tag, '<div class="%s%s" id="%s" role="tabpanel">\n  %s' % (cls, extra, page_id, start_tag), 1)

def close_after(tag, page_id):
    global cur
    assert tag in cur, tag
    cur = cur.replace(tag, "</div>\n\n  " + tag, 1)

wrap('<!-- ========== MÉTADONNÉES (COMPACTES) ========== -->', 'page-meta', True)
close_after('<!-- ========== SCÉNARIOS (TRIGGERS)', 'page-meta')

wrap('<!-- ========== SCÉNARIOS (TRIGGERS)', 'page-triggers')
close_after('<!-- ========== CONSTRUCTIONS INITIALES ========= -->', 'page-triggers')

wrap('<!-- ========== CONSTRUCTIONS INITIALES ========= -->', 'page-initial')
close_after('<!-- ========== PHASES ========= -->', 'page-initial')

wrap('<!-- ========== PHASES ========= -->', 'page-phases')
close_after('<!-- ========== CONCLUSION ========= -->', 'page-phases')

wrap('<!-- ========== CONCLUSION ========= -->', 'page-conclusion')
close_after('<!-- ========== ACTION / TRANSMISSION (mode PYP) ========= -->', 'page-conclusion')

wrap('<!-- ========== ACTION / TRANSMISSION (mode PYP) ========= -->', 'page-action')
close_after('<!-- ========== ASSISTANT IA ========= -->', 'page-action')

# le cadre PYP va dans sa propre page : on le deplace juste apres la page-meta
pyp_start = cur.index('<!-- ========== CADRE PYP (visible en mode PYP uniquement) ========= -->')
pyp_end = cur.index('<!-- ========== SCÉNARIOS (TRIGGERS)', pyp_start)
pyp_block = cur[pyp_start:pyp_end]
cur = cur[:pyp_start] + cur[pyp_end:]
meta_close = cur.index('<!-- ========== SCÉNARIOS (TRIGGERS)')
cur = cur[:meta_close] + '<div class="page-content pyp-only" id="page-pyp" role="tabpanel">\n  ' + pyp_block.rstrip() + '\n</div>\n\n  ' + cur[meta_close:]
print("Pages encapsulees")

# --- 8. Pager bas de page ---
pager = """
  <div class="page-pager" id="pagePager">
    <button class="btn btn-secondary" type="button" id="btnPrevPage">← Page précédente</button>
    <button class="btn btn-primary" type="button" id="btnNextPage">Page suivante →</button>
  </div>
"""
cur = cur.replace("</div>\n\n<!-- ==== MODALES ==== -->", pager + "\n</div>\n\n<!-- ==== MODALES ==== -->", 1)

# --- 9. Boutons flottants supplementaires (dictee + ecoute) ---
cur = cur.replace('<button class="fab-btn" id="btnScrollTop"',
                  '<button class="fab-btn" id="btnSpeakPage" title="Écouter la page 🔊">🔊</button>\n    <button class="fab-btn" id="btnDictate" title="Dicter dans la zone de texte 🎤">🎤</button>\n    <button class="fab-btn" id="btnScrollTop"', 1)

# --- 10. JS : themes, pages, gamification, voix ---
js = r"""
/* ============================================================
   v4 — THEMES, PAGES, GAMIFICATION, VOIX
============================================================ */
const THEME_KEY = 'labo_theme_v1';
const THEME_LIGHT_KEY = 'labo_theme_light_v1';
const THEME_DARK_KEY = 'labo_theme_dark_v1';
const THEMES_CLAIR = ['theme-pastel','theme-pastel-soft','theme-sunshine','theme-candy',
                      'theme-jungle','theme-sunset','theme-minimal','theme-rainbow'];
const THEMES_SOMBRE = ['theme-space','theme-forest-dark','theme-ocean','theme-night'];
const TOUS_THEMES = THEMES_CLAIR.concat(THEMES_SOMBRE);
const PAGE_ORDER = ['page-meta','page-initial','page-triggers','page-phases','page-conclusion','page-pyp','page-action'];
const PAGE_LABELS = {
  'page-meta':'Infos', 'page-initial':'Idées de départ', 'page-triggers':'Scénarios',
  'page-phases':'Phases', 'page-conclusion':'Conclusion', 'page-pyp':'Cadre PYP', 'page-action':'Action'
};
let CURRENT_PAGE = 'page-meta';

function applyTheme(name) {
  if(TOUS_THEMES.indexOf(name) < 0) name = 'theme-pastel';
  TOUS_THEMES.forEach(function(t){ document.body.classList.remove(t); });
  document.body.classList.add(name);
  try {
    localStorage.setItem(THEME_KEY, name);
    if(THEMES_SOMBRE.indexOf(name) >= 0) localStorage.setItem(THEME_DARK_KEY, name);
    else localStorage.setItem(THEME_LIGHT_KEY, name);
  } catch(e) {}
  const sel = document.getElementById('themeSelector');
  if(sel) sel.value = name;
  const btn = document.getElementById('btnThemeToggle');
  if(btn) btn.textContent = (THEMES_SOMBRE.indexOf(name) >= 0) ? '☀️ Mode clair' : '🌙 Mode sombre';
  const meta = document.querySelector('meta[name="theme-color"]');
  if(meta) meta.setAttribute('content', getComputedStyle(document.body).backgroundColor);
}

function toggleThemeMode() {
  const sombre = THEMES_SOMBRE.some(function(t){ return document.body.classList.contains(t); });
  let cible;
  try {
    cible = sombre ? (localStorage.getItem(THEME_LIGHT_KEY) || 'theme-pastel')
                   : (localStorage.getItem(THEME_DARK_KEY) || 'theme-space');
  } catch(e) { cible = sombre ? 'theme-pastel' : 'theme-space'; }
  applyTheme(cible);
}

function visiblePages() {
  const pyp = document.body.classList.contains('pyp-mode');
  return PAGE_ORDER.filter(function(id){
    return pyp || (id !== 'page-pyp' && id !== 'page-action');
  });
}

function showPage(id, noScroll) {
  const pages = document.querySelectorAll('.page-content');
  let existe = false;
  pages.forEach(function(p){
    const on = (p.id === id);
    p.classList.toggle('active', on);
    p.setAttribute('aria-hidden', on ? 'false' : 'true');
    if(on) existe = true;
  });
  if(!existe) return;
  CURRENT_PAGE = id;
  document.querySelectorAll('.page-btn').forEach(function(b){
    const on = b.dataset.page === id;
    b.classList.toggle('active', on);
    b.setAttribute('aria-selected', on ? 'true' : 'false');
  });
  const liste = visiblePages();
  const i = liste.indexOf(id);
  const prev = document.getElementById('btnPrevPage');
  const next = document.getElementById('btnNextPage');
  if(prev) {
    prev.disabled = (i <= 0);
    prev.textContent = i > 0 ? ('← ' + PAGE_LABELS[liste[i-1]]) : '← Début';
  }
  if(next) {
    next.disabled = (i >= liste.length - 1);
    next.textContent = (i >= 0 && i < liste.length - 1) ? (PAGE_LABELS[liste[i+1]] + ' →') : 'Fin ✓';
  }
  try { history.replaceState(null, '', '#' + id); } catch(e) {}
  if(!noScroll) window.scrollTo({ top: 0, behavior: 'smooth' });
}

function goRelative(step) {
  const liste = visiblePages();
  const i = liste.indexOf(CURRENT_PAGE);
  const j = i + step;
  if(j >= 0 && j < liste.length) showPage(liste[j]);
}

/* ---------- Gamification ---------- */
function updateGamification() {
  let etoiles = 0;
  const metaOk = ['expTitle','expAuthor','expTheme'].filter(function(id){
    const el = document.getElementById(id);
    return el && String(el.value || '').trim();
  }).length;
  etoiles += metaOk;
  document.querySelectorAll('textarea').forEach(function(ta){
    const n = (ta.value || '').trim().length;
    if(n > 9) etoiles += 1;
    if(n > 120) etoiles += 1;
  });
  if((document.getElementById('pypIdeeCentrale') || {}).value) etoiles += 1;
  const compteur = document.getElementById('starCounter');
  if(compteur) compteur.textContent = '⭐ ' + etoiles + ' étoile' + (etoiles > 1 ? 's' : '');
  const badge = document.getElementById('badgeStatus');
  if(badge) {
    let nom = '🐣 Débutant';
    if(etoiles >= 4) nom = '🚀 Apprenti';
    if(etoiles >= 8) nom = '🔬 Chercheur';
    if(etoiles >= 12) nom = '🌟 Expert du labo';
    badge.textContent = nom;
  }
}

/* ---------- Voix ---------- */
let dernierChamp = null;
document.addEventListener('focusin', function(e){
  if(e.target && e.target.tagName === 'TEXTAREA') dernierChamp = e.target;
});

function lireTexte(texte) {
  if(!('speechSynthesis' in window)) { alert("La lecture vocale n'est pas disponible dans ce navigateur."); return; }
  window.speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(texte);
  u.lang = 'fr-FR'; u.rate = 0.95; u.pitch = 1.05;
  window.speechSynthesis.speak(u);
}

function lirePageCourante() {
  const page = document.getElementById(CURRENT_PAGE);
  if(!page) return;
  const morceaux = [];
  page.querySelectorAll('h2, label, .pyp-label, .placeholder, textarea, input[type="text"]').forEach(function(el){
    if(el.tagName === 'TEXTAREA' || el.tagName === 'INPUT') {
      const ph = el.getAttribute('placeholder');
      if(ph) morceaux.push(ph);
      return;
    }
    const t = (el.textContent || '').trim();
    if(t) morceaux.push(t);
  });
  const texte = morceaux.slice(0, 14).join('. ');
  lireTexte(texte || 'Cette page est vide pour le moment.');
}

function dicter() {
  const Reco = window.SpeechRecognition || window.webkitSpeechRecognition;
  const bouton = document.getElementById('btnDictate');
  if(!Reco) { alert("La dictée vocale n'est pas disponible ici (essaie Chrome ou Edge)."); return; }
  if(!dernierChamp) {
    const cible = document.getElementById(CURRENT_PAGE);
    const ta = cible ? cible.querySelector('textarea') : null;
    if(!ta) { alert('Clique d’abord dans une zone de texte, puis appuie sur 🎤.'); return; }
    dernierChamp = ta;
  }
  const reco = new Reco();
  reco.lang = 'fr-FR';
  reco.interimResults = false;
  reco.maxAlternatives = 1;
  if(bouton) bouton.classList.add('listening');
  showStatus('🎤 Je t’écoute… parle normalement.');
  reco.onresult = function(ev){
    const txt = ev.results[0][0].transcript;
    const ta = dernierChamp;
    if(ta) {
      ta.value += (ta.value && !/\s$/.test(ta.value) ? ' ' : '') + txt;
      ta.dispatchEvent(new Event('input', { bubbles: true }));
      ta.focus();
    }
    showStatus('✅ Texte ajouté : « ' + txt + ' »');
    updateGamification();
  };
  reco.onerror = function(){ showStatus('❌ Je n’ai pas réussi à écouter. Réessaie.'); };
  reco.onend = function(){ if(bouton) bouton.classList.remove('listening'); };
  try { reco.start(); } catch(e) { if(bouton) bouton.classList.remove('listening'); }
}

/* ---------- Assistant & boîte à outils ---------- */
function initAssistantEtOutils() {
  const ouvrir = function(id){ const m = document.getElementById(id); if(m) m.classList.add('active'); };

  const bAsst = document.getElementById('btnAssistant');
  if(bAsst) bAsst.onclick = function(){ ouvrir('modalAssistant'); };
  const aClose = document.getElementById('assistantClose');
  if(aClose) aClose.onclick = function(){ closeAllModals(); };
  const aVoice = document.getElementById('assistantVoice');
  if(aVoice) aVoice.onclick = function(){
    const t = document.getElementById('assistantText');
    lireTexte(t ? t.textContent : 'Bonjour !');
  };

  const bTool = document.getElementById('btnToolkit');
  if(bTool) bTool.onclick = function(){ ouvrir('modalToolkit'); };
  const tClose = document.getElementById('toolkitClose');
  if(tClose) tClose.onclick = function(){ closeAllModals(); };

  const outils = {
    insertSticker: ' 🌟 [Badge du super scientifique obtenu !] ',
    insertChecklist: '\n- [ ] J’ai préparé mon matériel\n- [ ] J’ai observé attentivement\n- [ ] J’ai noté mes résultats\n',
    insertJoke: '\n💡 Le savais-tu ? Pourquoi les plongeurs plongent-ils en arrière ? Parce que sinon ils tombent dans le bateau ! 🚤\n'
  };
  Object.keys(outils).forEach(function(id){
    const b = document.getElementById(id);
    if(!b) return;
    b.onclick = function(){
      const ta = dernierChamp || document.querySelector('.page-content.active textarea') || document.querySelector('textarea');
      if(ta) {
        ta.value += outils[id];
        ta.dispatchEvent(new Event('input', { bubbles: true }));
        ta.focus();
      }
      closeAllModals();
      updateGamification();
    };
  });

  const haut = document.getElementById('btnScrollTop');
  if(haut) haut.onclick = function(){ window.scrollTo({ top: 0, behavior: 'smooth' }); };
  const parle = document.getElementById('btnSpeakPage');
  if(parle) parle.onclick = lirePageCourante;
  const dicte = document.getElementById('btnDictate');
  if(dicte) dicte.onclick = dicter;

  document.querySelectorAll('.text-zone').forEach(function(tz){
    if(tz.querySelector('.voice-btn')) return;
    const barre = tz.querySelector('.char-count') || tz;
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'voice-btn';
    b.innerHTML = '🎤 Dicter';
    b.title = 'Dicter ce texte à voix haute';
    b.onclick = function(){
      const ta = tz.querySelector('textarea');
      if(ta) dernierChamp = ta;
      dicter();
    };
    barre.appendChild(b);
  });
}

/* ---------- Init ---------- */
function initV4() {
  let theme = 'theme-pastel';
  try { theme = localStorage.getItem(THEME_KEY) || 'theme-pastel'; } catch(e) {}
  applyTheme(theme);

  const sel = document.getElementById('themeSelector');
  if(sel) sel.onchange = function(e){ applyTheme(e.target.value); showStatus('🎨 Couleurs changées !'); };
  const bascule = document.getElementById('btnThemeToggle');
  if(bascule) bascule.onclick = toggleThemeMode;

  const nav = document.getElementById('pageNav');
  if(nav) {
    nav.querySelectorAll('.page-btn').forEach(function(b){
      b.onclick = function(){ showPage(b.dataset.page); };
    });
    nav.addEventListener('keydown', function(e){
      const liste = Array.prototype.slice.call(document.querySelectorAll('.page-btn.active'));
      if(!liste.length) return;
      if(e.key === 'ArrowRight') { e.preventDefault(); goRelative(1); }
      if(e.key === 'ArrowLeft')  { e.preventDefault(); goRelative(-1); }
    });
  }
  const prev = document.getElementById('btnPrevPage');
  if(prev) prev.onclick = function(){ goRelative(-1); };
  const next = document.getElementById('btnNextPage');
  if(next) next.onclick = function(){ goRelative(1); };

  initAssistantEtOutils();

  let depart = 'page-meta';
  const hash = (location.hash || '').replace('#', '');
  if(hash && document.getElementById(hash)) depart = hash;
  showPage(depart, true);
  updateGamification();
}
"""
anchor_js = "/* Saisie : enregistrement automatique */"
assert anchor_js in cur
cur = cur.replace(anchor_js, js + "\n" + anchor_js, 1)

# appel a l'initialisation dans le DOMContentLoaded existant
cur = cur.replace("  applyMode();\n  showStatus(state.pypMode",
                  "  applyMode();\n  if(typeof initV4 === 'function') initV4();\n  showStatus(state.pypMode", 1)

# mise a jour gamification sur chaque saisie
cur = cur.replace("    saveBlockData(block); debounceSave();\n  }\n});",
                  "    saveBlockData(block); debounceSave();\n  }\n  if(typeof updateGamification === 'function') updateGamification();\n});", 1)

# --- 11. PDF : imprimer toutes les pages ---
cur = cur.replace("  flattenFormForPDF(source, clone);",
                  "  clone.querySelectorAll('.page-content').forEach(function(p){ p.classList.add('active'); p.style.display = 'block'; });\n  flattenFormForPDF(source, clone);", 1)
cur = cur.replace(".progress-wrap, #blockTriggers, #blockIA')",
                  ".progress-wrap, .page-nav, .page-pager, .gamify-bar, .floating-nav, #blockTriggers, #blockIA')", 1)

# --- 12. lien "aller a la page" pour les boutons d'etape du guide ---
cur = cur.replace("  const block = $$('#phases-container .observation-block')[idx];",
                  "  if(typeof showPage === 'function') showPage('page-phases');\n  const block = $$('#phases-container .observation-block')[idx];", 1)

io.open(PATH, "w", encoding="utf-8").write(cur)
print("OK — fichier ecrit :", len(cur), "caracteres")
