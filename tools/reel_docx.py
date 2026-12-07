import re
"""
Générateur de scripts reels au format « 22script ».
Format : 1 réplique = 1 ligne surlignée = 1 plan = 1 commentaire Word en marge
(🎬 PLAN / 🎭 JEU / 🗣️ VOIX / ✂️ MONTAGE). La feuille de tournage est calculée
automatiquement à partir de l'angle écrit au début de chaque commentaire « 🎬 PLAN : FACE|GAUCHE|DROITE ».

Usage dans un épisode : voir episodes/ep01_couts_irrecuperables.py
    from reel_docx import *
    section('HOOK — 0:00 à 0:04')
    line('texte dit', ['🎬 PLAN : FACE, …', '🎭 JEU : …', '🗣️ VOIX : …', '✂️ MONTAGE : …'])
    build(title=..., subtitle=..., out=..., annex=fonction_annexe)
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

d = Document()
st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
for s in d.sections:
    s.left_margin = s.right_margin = Cm(1.8); s.top_margin = s.bottom_margin = Cm(1.6)

GOLD = RGBColor(0xC9, 0x9A, 0x00)

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hexcol)
    tcPr.append(sh)

def p(text, bold=False, italic=False, size=None, color=None, align=None):
    para = d.add_paragraph()
    # support **bold** segments
    parts = text.split('**')
    for i, part in enumerate(parts):
        if not part: continue
        r = para.add_run(part)
        r.bold = bold or (i % 2 == 1); r.italic = italic
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color
    if align: para.alignment = align
    return para

def h(text, lvl):
    hh = d.add_heading(text, lvl)
    return hh

def voice(text):
    para = d.add_paragraph()
    r = para.add_run('🎙️ ' + text); r.font.size = Pt(12.5); r.bold = False
    para.paragraph_format.left_indent = Cm(0.6)
    return para

def note(label, text):
    para = d.add_paragraph()
    para.paragraph_format.left_indent = Cm(0.6)
    r = para.add_run(label + ' : '); r.bold = True; r.font.color.rgb = GOLD; r.font.size = Pt(10)
    r2 = para.add_run(text); r2.font.size = Pt(10); r2.italic = True

def bullet(text):
    para = d.add_paragraph(style='List Bullet')
    parts = text.split('**')
    for i, part in enumerate(parts):
        if part:
            r = para.add_run(part); r.bold = (i % 2 == 1)

def table(rows, header, widths=None):
    t = d.add_table(rows=1, cols=len(header)); t.style = 'Table Grid'
    for i, c in enumerate(header):
        cell = t.rows[0].cells[i]; cell.text = ''
        r = cell.paragraphs[0].add_run(c); r.bold = True; r.font.size = Pt(9.5)
        shade(cell, 'F4C430')
    for row in rows:
        cells = t.add_row().cells
        for i, c in enumerate(row):
            cells[i].text = ''
            r = cells[i].paragraphs[0].add_run(c); r.font.size = Pt(9.5)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Cm(w)
    d.add_paragraph()
    return t

from docx.enum.text import WD_BREAK
AUTHOR, INI = 'Réalisation', 'R'

def hl_run(para, text, bold=False):
    r = para.add_run(text); r.bold = bold; r.font.size = Pt(12)
    rPr = r._r.get_or_add_rPr()
    sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), 'FCE8B2')
    rPr.append(sh)
    return r

def comment(run, lines):
    c = d.add_comment(run, text=lines[0], author=AUTHOR, initials=INI)
    for l in lines[1:]:
        c.add_paragraph(l)
    return c


ANGLES = ('FACE', 'GAUCHE', 'DROITE')
_SCRIPT = []   # [('section', titre) | ('line', texte, notes, angle)]

def section(title):
    _SCRIPT.append(('section', title))

def line(text, notes, angle=None):
    """Une réplique = un plan. L'angle est lu dans « 🎬 PLAN : <ANGLE> » si non fourni."""
    if angle is None:
        m = re.search(r'PLAN\s*:\s*(FACE|GAUCHE|DROITE)', ' '.join(notes))
        if not m:
            raise ValueError(f'Angle introuvable pour la ligne : {text!r}')
        angle = m.group(1)
    _SCRIPT.append(('line', text, notes, angle))

def _render_line(n, text, notes):
    para = d.add_paragraph()
    para.paragraph_format.space_after = Pt(22)
    num = para.add_run(f'{n:02d}  '); num.font.size = Pt(9); num.font.color.rgb = GOLD; num.bold = True
    comment(hl_run(para, text), notes)

def _header(title, subtitle, props):
    d.add_heading(title, 0)
    para = d.add_paragraph(); r = para.add_run(subtitle); r.italic = True; r.font.size = Pt(10)
    comment(r, [
     'COMMENT LIRE CE SCRIPT',
     'Chaque ligne surlignée = 1 plan = 1 commentaire en marge. Le numéro (01, 02…) est celui que tu annonces au clap vocal.',
     'Chaque commentaire suit le même ordre :',
     '🎬 PLAN = angle de caméra + cadrage',
     '🎭 JEU = regard, visage, gestes, posture',
     '🗣️ VOIX = ton, débit, pauses, mot à appuyer',
     '✂️ MONTAGE = ce que le monteur ajoute (zoom, son, texte, IA). Tu n\'as rien à jouer pour ces points.',
     'Pour l\'ouvrir dans Google Docs : glisse le fichier dans Drive → « Ouvrir avec Google Docs ». Les commentaires apparaissent dans la marge.',
    ])
    para = d.add_paragraph()
    r = para.add_run('Environnement : bureau éclairé en lumière jaune, écrans allumés, zéro lumière de fond (noir), trois angles exploités (FACE, GAUCHE, DROITE) & animation IA')
    r.bold = True; r.font.size = Pt(11.5)
    comment(r, ['SET-UP AVANT DE TOURNER (checklist)'] + [f'• Accessoire : {x}' for x in props] + [
     '• Lumière : lampe jaune sur ton visage côté gauche, rien sur le mur du fond. Mêmes réglages pour toute la session (sinon les plans ne raccordent pas).',
     '• FACE = objectif à hauteur des yeux, cadré poitrine (tête en haut du tiers supérieur). GAUCHE = 3/4 gauche, plus serré (épaules). DROITE = 3/4 droit, plus large (on voit le bureau et l\'écran).',
     '• Micro : même position pour toutes les prises, même distance de la bouche.',
     '• Tenue : t-shirt uni foncé, sans logo, identique d\'un épisode à l\'autre.',
    ])
    para = d.add_paragraph()
    r = para.add_run('Tournage dans le désordre (par angle) : voir la feuille de tournage juste en dessous.')
    r.bold = True; r.font.size = Pt(11.5)
    comment(r, ['POURQUOI DANS LE DÉSORDRE',
     'Tu ne bouges la caméra que 2 fois en tout. Tu tournes toutes les lignes FACE, puis toutes les lignes GAUCHE, puis toutes les lignes DROITE. Le monteur (Claude) remet ensuite les lignes dans l\'ordre grâce au clap vocal que tu annonces avant chaque ligne.'])

def _shooting_sheet(numbered, first_last_note):
    d.add_heading('FEUILLE DE TOURNAGE', 1)
    p('**La règle d\'or : avant CHAQUE prise, annonce son numéro à voix haute.** C\'est ce qui permet au monteur de tout remettre dans l\'ordre.')
    p('**Une prise se déroule toujours comme ça :**')
    bullet('**1. Le clap vocal :** « Ligne cinq, prise un » à voix normale, puis un clap des mains, en restant dans le cadre.')
    bullet('**2. 2 secondes de silence :** tu te mets dans l\'expression du début de la ligne, regard en place.')
    bullet('**3. La ligne :** tu la joues comme indiqué dans le commentaire.')
    bullet('**4. 1 seconde de silence :** tu gardes l\'expression de fin sans bouger. Ce sont les « marges » qui permettent au monteur de couper proprement, au bon frame.')
    bullet('**Prise ratée ?** Pas besoin de couper l\'enregistrement : tu enchaînes « Ligne cinq, prise deux », et ainsi de suite.')
    bullet('**Prise réussie ?** Dis « garde » juste après. Sans « garde », le monteur prend la dernière prise de la ligne.')
    p('**Laisse la caméra tourner** pendant tout un bloc : 1 bloc = 1 fichier, à donner au monteur avec ce document.')
    rows, b = [], 0
    for ang in ANGLES:
        nums = [n for n, a in numbered if a == ang]
        if not nums: continue
        b += 1
        note = f'{len(nums)} ligne(s).'
        if ang == 'FACE' and first_last_note:
            note += ' ' + first_last_note
        rows.append([str(b), ang, f'{ang}.mp4', ', '.join(f'{n:02d}' for n in nums), note])
    table(rows, ['Bloc', 'Angle', 'Fichier', 'Lignes à tourner (dans cet ordre)', 'Notes'], [1.2, 1.8, 2.6, 5.2, 6.7])
    p('**Ce que tu envoies au monteur :** les fichiers de chaque bloc + ce document. Le monteur transcrit l\'audio avec les horodatages, repère chaque « Ligne X, prise Y », garde la bonne prise, la recoupe avec les marges et remonte le tout dans l\'ordre, en suivant l\'angle indiqué dans chaque commentaire. Les claps vocaux n\'apparaissent jamais dans la vidéo finale.', size=10)
    p('**Le son :** garde la même énergie et la même distance au micro sur tous les blocs. Garde le bloc FACE (le plus long) pour quand tu es le plus en forme.', size=10)

def build(title, subtitle, out, props, annex=None, first_last_note='Tourne d\'abord les premières et les dernières lignes à la suite, pour que la boucle début/fin raccorde (accessoire, position, énergie).'):
    numbered, n = [], 0
    for item in _SCRIPT:
        if item[0] == 'line':
            n += 1; numbered.append((n, item[3]))
    _header(title, subtitle, props)
    _shooting_sheet(numbered, first_last_note)
    n = 0
    for item in _SCRIPT:
        if item[0] == 'section':
            d.add_heading(item[1], 2)
        else:
            n += 1; _render_line(n, item[1], item[2])
    if annex:
        d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        d.add_heading('ANNEXES (pour le monteur)', 1)
        annex()
    d.save(out)
    print(f'{out} : {n} lignes, ' + ', '.join(f'{a} {sum(1 for _, x in numbered if x == a)}' for a in ANGLES))


PROMPT_BASE = ('« Vertical 9:16, pure black background with a subtle grid of glowing golden dots (#F4C430), '
               'clean flat 2.5D motion-design style, high contrast, sharp and readable, no blur, no extra text '
               'except the one specified, smooth camera push-in, 4 seconds. »')


def annexe_standard(prompts, montage, hooks, facts, sources):
    """Annexes standard : prompts IA [(plan, prompt)], montage [(temps, image, texte, son)],
    hooks [str], facts [str], sources [str]. Le gras se note **comme ça**."""
    def _f():
        h('PROMPTS POUR LES ANIMATIONS IA', 1)
        p('En anglais (les générateurs vidéo comprennent mieux). Base commune à coller au début de chaque prompt :', size=10)
        p(PROMPT_BASE, italic=True, size=10)
        table([list(x) for x in prompts], ['Plan', 'Prompt (à ajouter après la base)'], [3.5, 14])
        p('**Conseil :** si un chiffre ressort mal à l\'image, génère l\'animation sans texte et ajoute le chiffre au montage, dans la police de la DA.', size=10)
        h('TABLEAU DE MONTAGE (récap)', 1)
        table([list(x) for x in montage], ['Temps', 'Image', 'Texte à l\'écran', 'Son'], [2.3, 4.2, 6.5, 4.5])
        h('3 HOOKS À TESTER (même vidéo, seul le début change)', 1)
        for x in hooks: bullet(x)
        h('VÉRIFICATION DES FAITS (pour répondre aux commentaires)', 1)
        for x in facts: bullet(x)
        bullet('**Conformité :** contenu éducatif, sans broker cité ni promesse de gain. Les montants de trade sont des exemples à la 2e personne.')
        h('SOURCES', 1)
        for x in sources: bullet(x)
    return _f


# Commentaires récurrents (mêmes consignes d'un épisode à l'autre)
def note_mot_cle(mot):
    return [
     '🎬 PLAN : FACE, serré.',
     '🎭 JEU : rupture. Tu te redresses, visage neutre et sérieux, regard fixe dans l\'objectif. Aucun geste.',
     '🗣️ VOIX : lente. 0,3 s de pause avant le nom du biais, puis tu articules chaque mot.',
     f'✂️ MONTAGE : carton plein écran « {mot} », fond DA (noir + points #F4C430), en très gros, entièrement dans la zone sûre du 9:16. Son : « boom » grave + petit glitch.',
    ]


def note_virage(mot_appuye):
    return [
     '🎬 PLAN : FACE, serré. Graphique bien visible derrière toi.',
     '🎭 JEU : 0,5 s de silence avant. Tu poses les deux mains à plat sur le bureau (on entend le petit bruit, c\'est voulu). Regard dur.',
     f'🗣️ VOIX : grave, lente, chaque mot détaché. Appuie « {mot_appuye} ».',
     '✂️ MONTAGE : punch-in brutal à 115 % + « whoosh » grave. C\'est le virage de la vidéo.',
    ]


def note_coupable(plan, jeu, voix, montage):
    return ['⚠️ LIGNE COUPABLE : si la vidéo dépasse 65 s au montage, c\'est elle qu\'on enlève en premier. Tourne-la quand même.',
            plan, jeu, voix, montage]


def note_cta(boucle_sur, partage):
    return [
     '🎬 PLAN : FACE, même prise.',
     '🎭 JEU : visage ouvert, sourcils levés. Sur « en commentaire », tu pointes du doigt vers le bas. Tu gardes le regard caméra 1 s en silence.',
     '🗣️ VOIX : vraie question, intonation qui monte. Pas de « abonne-toi ».',
     f'✂️ MONTAGE : fin sèche, pour que le reel boucle sur « {boucle_sur} ». Texte à l\'écran (pas à l\'oral) : « {partage} 👇 ».',
    ]
