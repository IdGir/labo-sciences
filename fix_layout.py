# -*- coding: utf-8 -*-
"""Corrige l'imbrication des pages : restaure les sections d'origine (backup)
et pilote l'affichage par body[data-page] au lieu d'imbriquer des div."""
import io, sys

cur = io.open("index.html", encoding="utf-8").read()
bak = io.open("index.backup.html", encoding="utf-8").read()

DEB = "<!-- ========== MÉTADONNÉES (COMPACTES) ========== -->"
FIN = "<!-- ========== PIED DE PAGE ========= -->"
for nom, txt in (("courant", cur), ("backup", bak)):
    if DEB not in txt or FIN not in txt:
        sys.exit("marqueur manquant dans " + nom)

# 1. Sections d'origine, dans l'ordre et correctement imbriquees
b0 = bak.index(DEB)
b1 = bak.index(FIN)
sections = bak[b0:b1].rstrip()

# 2. Remplacement dans le fichier courant
c0 = cur.index(DEB)
c1 = cur.index(FIN)
cur = cur[:c0] + sections + "\n\n  " + cur[c1:]
print("sections restaurees :", len(sections), "caracteres")

# 3. CSS de bascule par page (aucune imbrication necessaire)
css = r"""
  /* ---------- v4.2 : bascule d'affichage par page (sans imbrication) ---------- */
  body[data-page] .section-block,
  body[data-page] .compact-meta { display: none; }
  body[data-page="page-meta"] .compact-meta { display: flex; }
  body[data-page="page-initial"] #blockInitial,
  body[data-page="page-triggers"] #blockTriggers,
  body[data-page="page-phases"] #blockPhases,
  body[data-page="page-conclusion"] #blockConclusion,
  body[data-page="page-pyp"] #blockPYP,
  body[data-page="page-action"] #blockAction { display: block; }
  body[data-page] #blockIA { display: none; }
  body[data-page] .page-content { display: block !important; }
  @media print {
    body[data-page] .section-block,
    body[data-page] .compact-meta { display: block !important; }
    body[data-page] .compact-meta { display: flex !important; }
  }
"""
cur = cur[:cur.rindex("</style>")] + css + cur[cur.rindex("</style>"):]

# 4. JS : showPage pilote body[data-page]
old_show_start = cur.index("function showPage(id, noScroll) {")
old_show_end = cur.index("function goRelative(step) {")
new_show = r"""function showPage(id, noScroll) {
  if(PAGE_ORDER.indexOf(id) < 0) return;
  document.body.setAttribute('data-page', id);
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

"""
cur = cur[:old_show_start] + new_show + cur[old_show_end:]

# 5. PDF : toutes les sections visibles dans la copie
cur = cur.replace(
    "  clone.querySelectorAll('.page-content').forEach(function(p){ p.classList.add('active'); p.style.display = 'block'; });",
    "  clone.querySelectorAll('.section-block, .compact-meta').forEach(function(s){ s.style.display = 'block'; });",
    1)

# 6. Ne pas laisser un ancien data-page bloquer si JS absent
cur = cur.replace('<body class="theme-pastel">', '<body class="theme-pastel" data-page="page-meta">', 1)

io.open("index.html", "w", encoding="utf-8").write(cur)
print("OK — correction ecrite :", len(cur), "caracteres")
