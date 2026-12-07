"""Épisode 15 — Biais de statu quo. Lancer : python3 episodes/ep15_statu_quo.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

section("HOOK — 0:00 à 0:05")
line("Ton forfait téléphone, ça fait combien de temps que tu ne l'as pas changé ?", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens une vieille facture de téléphone (ou une feuille marquée « FORFAIT 2019 — 39,99 €/mois ») à environ 25 cm de l'objectif.",
 "🎭 JEU : regard caméra. Tu agites la facture sur « forfait ».",
 "🗣️ VOIX : rapide, ton de reproche amusé.",
 "✂️ MONTAGE : vieille sonnerie de téléphone au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « 📱 FORFAIT 2019 ? ».",
])
line("Tu sais qu'il existe moins cher. Pour plus de data.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu tapotes la facture du doigt, sourcils levés.",
 "🗣️ VOIX : appuie « moins cher » et « plus ».",
])
line("Et pourtant… tu ne bouges pas.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu poses la facture, bras croisés, immobile 1 s.",
 "🗣️ VOIX : 0,5 s de pause au niveau des « … ». Appuie « bouges ».",
 "✂️ MONTAGE : le zoom s'arrête net (punch-in à 120 %) + cloche grave résonnante.",
])

section("PARTIE 1 — LE QUOTIDIEN — 0:05 à 0:11")
line("Changer, c'est un effort. Ne rien faire, ça a l'air gratuit.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu soupires et t'affales légèrement dans ta chaise sur « ça a l'air gratuit ».",
 "🗣️ VOIX : posée. Appuie « l'air ».",
])
line("✂️ Même banque depuis tes 18 ans, même abonnement salle de sport où tu ne vas plus.", note_coupable(
 "🎬 PLAN : GAUCHE, même prise.",
 "🎭 JEU : tu comptes sur tes doigts, l'air coupable.",
 "🗣️ VOIX : amusée.",
 "✂️ MONTAGE : deux « ding » de prélèvement bancaire."))

section("PARTIE 2 — LE NOM + LA PREUVE — 0:11 à 0:28")
line("Ça s'appelle le BIAIS DE STATU QUO.", note_mot_cle("STATU QUO"))
line("Aux États-Unis, une grande entreprise change une seule chose dans son épargne retraite.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre la ligne.",
 "🎭 JEU : ton de conteur, tu montres « un » avec l'index sur « une seule chose ».",
 "🗣️ VOIX : appuie « une seule chose ».",
 "✂️ MONTAGE : animation IA n°1 (un immeuble de bureaux, un formulaire avec une case « INSCRIT »). Son de tampon.",
])
line("Avant, il fallait cocher une case pour s'inscrire. Après, les nouveaux sont inscrits d'office. Ils peuvent toujours sortir.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : tu coches une case imaginaire, puis tu montres une case déjà cochée.",
 "🗣️ VOIX : rythmée. Appuie « d'office ».",
 "✂️ MONTAGE : animation IA n°2 (case vide → case déjà cochée par défaut). Son de clic.",
])
line("Résultat : la participation des nouveaux salariés bondit d'environ 50 points.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : main qui monte d'un coup sur « bondit ».",
 "🗣️ VOIX : appuie « 50 points ».",
 "✂️ MONTAGE : texte « +48 POINTS » en #F4C430 + « clang ». Mini-zoom de 105 %.",
])
line("Mêmes gens, même argent. Juste une case déjà cochée.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : mains ouvertes, haussement de sourcils sur « déjà cochée ».",
 "🗣️ VOIX : lente. Appuie « déjà cochée ».",
])

section("PARTIE 3 — LE LIEN TRADING — 0:28 à 0:50")
line("En trading, le statu quo, c'est la stratégie qui ne marche plus… mais que tu gardes.", note_virage("que tu gardes"))
line("Ton setup marchait il y a deux ans. Le marché a changé. Toi, non.", [
 "🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4 face à l'écran.",
 "🎭 JEU : tu regardes l'écran, immobile, pendant que tu dis « Le marché a changé ».",
 "🗣️ VOIX : appuie « Toi, non ».",
 "✂️ MONTAGE : animation IA n°3 (une courbe de capital qui monte, puis devient plate, puis descend, avec un calendrier qui défile). Tic-tac.",
])
line("Et chaque mois, tu te dis : « je verrai plus tard ».", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : geste de la main qui repousse quelque chose à plus tard.",
 "🗣️ VOIX : traînante, désinvolte.",
])
line("Ne rien changer, c'est aussi une décision. Et elle a un coût.", [
 "🎬 PLAN : FACE, très serré (visage).",
 "🎭 JEU : regard droit dans l'objectif, index levé.",
 "🗣️ VOIX : lente. Appuie « aussi une décision ».",
])
line("Mets une date dans ton agenda : chaque mois, tu revois ta stratégie avec tes chiffres.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu montres ton téléphone avec un rappel d'agenda.",
 "🗣️ VOIX : claire, chaque mot pesé. Appuie « chaque mois ».",
 "✂️ MONTAGE : texte « 1 FOIS / MOIS : TU REVOIS TOUT 📅 » en #F4C430. Bruit de marteau de juge.",
])

section("CONCLUSION + CTA — 0:50 à 0:58")
line("Alors… ce forfait, tu le changes quand ?", [
 "🎬 PLAN : FACE, même cadrage qu'à la ligne 01 (c'est la boucle).",
 "🎭 JEU : tu reprends LA MÊME facture, à la même place qu'au hook. Sourire.",
 "🗣️ VOIX : complice, plus lente qu'au début.",
 "✂️ MONTAGE : vieille sonnerie de téléphone (la même qu'au début).",
])
line("C'est quoi le truc que tu repousses depuis des mois ? Dis-le en commentaire.", note_cta("Ton forfait téléphone", "Envoie ça au pote qui garde le même forfait depuis 2019"))

build(
    title="SCRIPT REEL — BIAIS #15 : LE BIAIS DE STATU QUO",
    subtitle="Série « Ton cerveau te ment » — épisode 15/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA",
    props=["Une vieille facture de téléphone ou une feuille « FORFAIT 2019 — 39,99 €/mois ». La même du début à la fin : c'est elle qui fait la boucle.",
           "Ton téléphone avec un rappel d'agenda « Revue stratégie » à l'écran (ligne 15).",
           "Écran derrière toi : une courbe de capital qui devient plate, visible et un peu floue sur les 3 angles."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_BIAIS_15_STATU_QUO.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — L'entreprise (0:13)", "A simple office building outline; in front of it, a retirement savings form with a single checkbox labeled \"ENROLLED\"."),
         ("2 — La case cochée (0:17)", "An empty checkbox that people must tick themselves, then the same form where the checkbox is already ticked by default; a bar chart labeled \"PARTICIPATION\" jumps up."),
         ("3 — Le setup qui s'use (0:33)", "An equity curve rises, then flattens, then slowly declines, while a calendar flips months in the corner."),
        ],
        montage=[
         ("0:00-0:05", "FACE + facture", "📱 FORFAIT 2019 ?", "Vieille sonnerie, cloche grave"),
         ("0:05-0:11", "GAUCHE", "Sous-titres", "Ding de prélèvement"),
         ("0:11-0:13", "Carton DA plein écran", "STATU QUO", "Boom + glitch"),
         ("0:13-0:21", "IA n°1, n°2 (DROITE)", "(aucun sous-titre sur l'IA)", "Tampon, clic"),
         ("0:21-0:28", "FACE", "+48 POINTS", "Clang"),
         ("0:28-0:43", "FACE → IA n°3 (DROITE) → GAUCHE → FACE", "Sous-titres", "Tic-tac"),
         ("0:43-0:50", "FACE + téléphone", "1 FOIS / MOIS : TU REVOIS TOUT 📅", "Marteau de juge"),
         ("0:50-0:58", "FACE + facture (boucle)", "Envoie ça au pote qui…", "Vieille sonnerie, fin sèche"),
        ],
        hooks=["**A — Le forfait (celle du script) :** « Ton forfait téléphone, ça fait combien de temps que tu ne l'as pas changé ? »",
               "**B — L'étude :** « Une case déjà cochée a fait bondir l'épargne de milliers de salariés. »",
               "**C — Le trader :** « Ta stratégie ne marche plus depuis six mois. Et tu la gardes. Pourquoi ? »"],
        facts=["**Nom :** Samuelson & Zeckhauser (1988) ont nommé et documenté le biais de statu quo (préférence pour l'option actuelle ou par défaut).",
               "**Madrian & Shea (2001), Quarterly Journal of Economics :** une grande entreprise américaine passe, le 1er avril 1998, à l'inscription automatique à son plan 401(k), sans rien changer d'autre aux conditions économiques. La participation est nettement plus élevée chez les salariés embauchés sous inscription automatique ; beaucoup gardent aussi le taux de cotisation et le placement par défaut. Le résumé ne donne pas de chiffre ; l'effet est cité comme une hausse d'environ 48 points de participation (Choi et al.). À l'oral : « environ 50 points » ; à l'écran : « +48 POINTS ».",
               "**Limite :** une seule entreprise ; l'inscription automatique augmente la participation mais peut aussi « figer » les salariés sur un taux de cotisation par défaut bas (effet noté par les auteurs).",
               "**Forfait « 2019 — 39,99 € » :** exemple illustratif."],
        sources=["Samuelson, W. & Zeckhauser, R. (1988). Status quo bias in decision making. Journal of Risk and Uncertainty, 1(1), 7-59.",
                 "Madrian, B. C. & Shea, D. F. (2001). The power of suggestion: Inertia in 401(k) participation and savings behavior. Quarterly Journal of Economics, 116(4), 1149-1187 (NBER w7682).",
                 "Choi, J. J., Laibson, D., Madrian, B. C. & Metrick, A. (2004). For better or for worse: Default effects and 401(k) savings behavior. In D. Wise (Ed.), Perspectives on the Economics of Aging, NBER."]),
    first_last_note="Commence par 01, 02, 03 puis 16, 17 pour que la facture soit dans la même main et à la même position (la boucle). Les lignes 04-05, 07-08, 09-10 et 14-15 peuvent se jouer d'un trait.",
)
