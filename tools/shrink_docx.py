"""Réduit un .docx généré (~47 Ko -> ~21 Ko) avant l'envoi sur Google Drive par le connecteur
(le contenu passe en base64 dans l'appel : plus il est petit, plus l'envoi est fiable).
Retire la miniature, stylesWithEffects et les styles inutilisés. Rendu et commentaires inchangés.
Usage : python3 tools/shrink_docx.py scripts/X.docx /tmp/.../X_small.docx  (puis base64 -w0)"""
import re, sys, zipfile
from lxml import etree

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src)
files = {n: zin.read(n) for n in zin.namelist()}
files.pop('word/stylesWithEffects.xml', None)
files.pop('docProps/thumbnail.jpeg', None)
for n, pat in [('word/_rels/document.xml.rels', rb'<Relationship [^>]*stylesWithEffects[^>]*/>'),
               ('_rels/.rels', rb'<Relationship [^>]*thumbnail[^>]*/>'),
               ('[Content_Types].xml', rb'<Override [^>]*stylesWithEffects[^>]*/>'),
               ('[Content_Types].xml', rb'<Default Extension="jpeg"[^>]*/>')]:
    files[n] = re.sub(pat, b'', files[n])
used = set()
for n in ('word/document.xml', 'word/comments.xml', 'word/numbering.xml'):
    if n in files:
        used |= set(re.findall(r'w:(?:pStyle|rStyle|tblStyle) w:val="([^"]+)"', files[n].decode()))
root = etree.fromstring(files['word/styles.xml'])
styles = {s.get(W + 'styleId'): s for s in root.findall(W + 'style')}
used |= {k for k, s in styles.items() if s.get(W + 'default') == '1'}
changed = True
while changed:
    changed = False
    for sid in list(used):
        s = styles.get(sid)
        for tag in ('basedOn', 'link', 'next'):
            e = s.find(W + tag) if s is not None else None
            if e is not None and e.get(W + 'val') not in used:
                used.add(e.get(W + 'val')); changed = True
for sid, s in styles.items():
    if sid not in used:
        root.remove(s)
ls = root.find(W + 'latentStyles')
if ls is not None:
    root.remove(ls)
files['word/styles.xml'] = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for n, b in files.items():
        z.writestr(n, b)
print(dst)
