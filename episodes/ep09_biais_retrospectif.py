"""Épisode 09 — Biais rétrospectif. Lancer : python3 episodes/ep09_biais_retrospectif.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

section("HOOK — 0:00 à 0:05")
line("« Je savais qu'ils allaient se séparer. »", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens un téléphone avec une photo de couple barrée (ou un cœur brisé dessiné) à environ 25 cm de l'objectif.",
 "🎭 JEU : air faussement sûr de toi, bras croisés, menton levé. Tu imites quelqu'un.",
 "🗣️ VOIX : ton de commère, voix légèrement imitée.",
 "✂️ MONTAGE : son « ding » de ragot au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « 💔 « JE LE SAVAIS » ».",
])
line("Ah ouais ? Et tu l'avais dit avant ?", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu redeviens toi, un sourcil levé, regard caméra.",
 "🗣️ VOIX : question piquante. 0,5 s de silence après.",
])
line("Non. Tu l'as su… après.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : petit sourire en coin. Tu poses le téléphone face contre la table sur « après ».",
 "🗣️ VOIX : 0,5 s de pause au niveau des « … ». Appuie « après ».",
 "✂️ MONTAGE : le zoom s'arrête net (punch-in à 120 %) + cloche grave résonnante.",
])

section("PARTIE 1 — LE QUOTIDIEN — 0:05 à 0:11")
line("Une fois qu'on connaît la fin, ton cerveau réécrit le début.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu mimes une gomme qui efface, puis un crayon qui réécrit.",
 "🗣️ VOIX : posée, mystérieuse. Appuie « réécrit ».",
])
line("✂️ Le match, le résultat d'une élection, la rupture : « c'était évident ».", note_coupable(
 "🎬 PLAN : GAUCHE, même prise.",
 "🎭 JEU : tu comptes sur tes doigts : match, élection, rupture. Haussement d'épaules sur « évident ».",
 "🗣️ VOIX : rythmée, ironique.",
 "✂️ MONTAGE : trois « pop » sur les trois exemples."))

section("PARTIE 2 — LE NOM + LA PREUVE — 0:11 à 0:28")
line("Ça s'appelle le BIAIS RÉTROSPECTIF.", note_mot_cle("RÉTROSPECTIF"))
line("En 1972, avant les voyages de Nixon en Chine et en URSS, des chercheurs demandent à des étudiants de prédire ce qui va se passer.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre la ligne.",
 "🎭 JEU : ton de conteur, tu écris sur une feuille.",
 "🗣️ VOIX : appuie « 1972 » et « prédire ».",
 "✂️ MONTAGE : animation IA n°1 (un avion présidentiel, un globe, un formulaire de prédictions avec des pourcentages). Son de stylo.",
])
line("Après les voyages, on leur demande de se souvenir de leurs prédictions.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : tu retournes la feuille, comme pour la cacher.",
 "🗣️ VOIX : appuie « se souvenir ».",
 "✂️ MONTAGE : animation IA n°2 (le formulaire se retourne ; un point d'interrogation). Whoosh.",
])
line("Résultat : leurs souvenirs avaient glissé vers ce qui s'était vraiment passé.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : main qui glisse lentement sur le bureau.",
 "🗣️ VOIX : lente. Appuie « glissé ».",
 "✂️ MONTAGE : animation IA n°2 suite (les pourcentages bougent d'eux-mêmes vers les bons résultats). Son de glissement.",
])
line("Ils croyaient sincèrement l'avoir vu venir.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : main sur le cœur sur « sincèrement ».",
 "🗣️ VOIX : appuie « sincèrement ».",
 "✂️ MONTAGE : texte « « JE L'AVAIS VU VENIR » 🤥 » en #F4C430. Mini-zoom de 105 %.",
])

section("PARTIE 3 — LE LIEN TRADING — 0:28 à 0:50")
line("En trading, ce biais te coûte cher.", note_virage("cher"))
line("Le marché chute. Tu regardes le graphique : « c'était évident que ça allait dumper ».", [
 "🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4 face à l'écran.",
 "🎭 JEU : tu pointes l'écran d'un air savant.",
 "🗣️ VOIX : ton de « je-sais-tout ». Appuie « évident ».",
 "✂️ MONTAGE : animation IA n°3 (une bougie rouge géante ; des flèches « évidentes » se dessinent après coup sur le graphique). Son de chute.",
])
line("Sauf que tu n'as pas vendu. Et tu ne l'avais écrit nulle part.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu te grattes la tête, gêné, regard qui fuit.",
 "🗣️ VOIX : plus basse. Appuie « nulle part ».",
])
line("Résultat : tu crois que tu sais lire le marché. Et tu prends plus de risques.", [
 "🎬 PLAN : DROITE, large.",
 "🎭 JEU : tu bombes le torse, puis tu montes le curseur de la taille de position.",
 "🗣️ VOIX : appuie « plus de risques ».",
 "✂️ MONTAGE : son d'alarme discret.",
])
line("La solution : écris ton scénario AVANT le trade. Le journal ne ment pas.", [
 "🎬 PLAN : FACE, très serré (visage).",
 "🎭 JEU : tu montres un carnet à côté de ton visage, regard droit dans l'objectif.",
 "🗣️ VOIX : lente, chaque mot pesé. Appuie « AVANT ».",
 "✂️ MONTAGE : texte « ÉCRIS AVANT ✍️ » en #F4C430. Bruit de marteau de juge.",
])

section("CONCLUSION + CTA — 0:50 à 0:58")
line("Alors… tu savais vraiment qu'ils allaient se séparer ?", [
 "🎬 PLAN : FACE, même cadrage qu'à la ligne 01 (c'est la boucle).",
 "🎭 JEU : tu reprends LE MÊME téléphone, à la même place qu'au hook. Sourire.",
 "🗣️ VOIX : complice, plus lente qu'au début.",
 "✂️ MONTAGE : « ding » de ragot (le même qu'au début).",
])
line("Ton dernier « je le savais », c'était quoi ? Dis-le en commentaire.", note_cta("Je savais qu'ils allaient se séparer", "Envoie ça au pote qui avait « tout vu venir »"))

build(
    title="SCRIPT REEL — BIAIS #9 : LE BIAIS RÉTROSPECTIF",
    subtitle="Série « Ton cerveau te ment » — épisode 9/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA",
    props=["Ton téléphone avec une photo de couple barrée ou un cœur brisé à l'écran. Le même du début à la fin : c'est lui qui fait la boucle.",
           "Une feuille et un stylo (lignes 07-08).",
           "Un carnet (ton journal de trading) pour la ligne 15.",
           "Écran derrière toi : un graphique avec une grosse chute, visible et un peu flou sur les 3 angles."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_BIAIS_09_RETROSPECTIF.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — Les prédictions (0:14)", "A presidential airplane flies over a globe toward \"CHINA\" and \"USSR\"; beside it, a form titled \"PREDICTIONS\" with several lines and percentages being filled in."),
         ("2 — Le souvenir qui glisse (0:19)", "The form flips over, a question mark appears; when it flips back, the percentages slide by themselves toward checkmarks labeled \"WHAT HAPPENED\"."),
         ("3 — Le dump évident (0:31)", "A giant red candle crashes down a chart; afterwards, arrows and the word \"OBVIOUS\" draw themselves on the chart, in a different color, as if added later."),
        ],
        montage=[
         ("0:00-0:05", "FACE + téléphone", "💔 « JE LE SAVAIS »", "Ding, cloche grave"),
         ("0:05-0:10", "GAUCHE", "Sous-titres", "Pops"),
         ("0:10-0:13", "Carton DA plein écran", "RÉTROSPECTIF", "Boom + glitch"),
         ("0:13-0:24", "IA n°1, n°2 (DROITE)", "(aucun sous-titre sur l'IA)", "Stylo, whoosh, glissement"),
         ("0:24-0:28", "FACE", "« JE L'AVAIS VU VENIR » 🤥", "—"),
         ("0:28-0:45", "FACE → IA n°3 (DROITE) → GAUCHE → DROITE", "Sous-titres", "Chute, alarme"),
         ("0:45-0:50", "FACE + carnet", "ÉCRIS AVANT ✍️", "Marteau de juge"),
         ("0:50-0:58", "FACE + téléphone (boucle)", "Envoie ça au pote qui…", "Ding, fin sèche"),
        ],
        hooks=["**A — La rupture (celle du script) :** « « Je savais qu'ils allaient se séparer. » Ah ouais ? Et tu l'avais dit avant ? »",
               "**B — L'expérience :** « Des étudiants ont réécrit leurs propres prédictions… sans même s'en rendre compte. »",
               "**C — Le trader :** « « C'était évident que ça allait dumper. » Alors pourquoi t'as pas vendu ? »"],
        facts=["**Fischhoff & Beyth (1975) :** avant les voyages de Nixon à Pékin et Moscou (1972), des étudiants israéliens ont estimé la probabilité de différents événements possibles. Après les voyages, on leur a demandé de se rappeler leurs estimations. Les souvenirs étaient décalés vers ce qui s'était réellement produit (probabilités rappelées plus hautes pour les événements arrivés). Le script n'avance aucun chiffre.",
               "**« Ils croyaient sincèrement l'avoir vu venir » :** interprétation du résultat (les participants ne savaient pas que leur mémoire avait glissé). Formulation volontairement qualitative.",
               "**« Tu crois que tu sais lire le marché et tu prends plus de risques » :** lien plausible avec l'excès de confiance (épisode 5), présenté comme un mécanisme, pas comme un résultat chiffré de l'étude."],
        sources=["Fischhoff, B. & Beyth, R. (1975). « I knew it would happen »: Remembered probabilities of once-future things. Organizational Behavior and Human Performance, 13(1), 1-16.",
                 "Fischhoff, B. (1975). Hindsight ≠ foresight: The effect of outcome knowledge on judgment under uncertainty. Journal of Experimental Psychology: Human Perception and Performance, 1(3), 288-299.",
                 "Roese, N. J. & Vohs, K. D. (2012). Hindsight bias. Perspectives on Psychological Science, 7(5), 411-426."]),
    first_last_note="Commence par 01, 02, 03 puis 16, 17 pour que le téléphone soit dans la même main et à la même position (la boucle). Les lignes 04-05 et 07-08-09 peuvent se jouer d'un trait (annonce « ligne sept-huit-neuf »).",
)
