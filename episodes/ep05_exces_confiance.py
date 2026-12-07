"""Épisode 05 — Excès de confiance. Lancer : python3 episodes/ep05_exces_confiance.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

section("HOOK — 0:00 à 0:05")
line("Lève la main si tu conduis mieux que la moyenne.", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens des clés de voiture qui pendent de ton index, à environ 25 cm de l'objectif.",
 "🎭 JEU : regard caméra, sourire en coin. Sur « Lève la main », tu lèves toi-même la main libre.",
 "🗣️ VOIX : rapide, complice. Appuie « mieux ».",
 "✂️ MONTAGE : bruit de clés au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « ✋ MIEUX QUE LA MOYENNE ? ».",
])
line("Ouais. Comme presque tout le monde.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu baisses la main lentement, petit rire.",
 "🗣️ VOIX : ironique. 0,3 s de pause après « Ouais ».",
])
line("Le problème, c'est que mathématiquement, on ne peut pas TOUS être au-dessus de la moyenne.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu poses les clés sur le bureau d'un geste sec sur « TOUS ». Regard sérieux.",
 "🗣️ VOIX : appuie fort sur « TOUS ».",
 "✂️ MONTAGE : le zoom s'arrête net sur « TOUS » (punch-in à 120 %) + cloche grave résonnante.",
])

section("PARTIE 1 — LE QUOTIDIEN — 0:05 à 0:12")
line("Les travaux « finis en un week-end » qui durent trois mois…", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu mimes un coup de marteau, puis tu regardes ta montre, dépité.",
 "🗣️ VOIX : ironique, traînante sur « trois mois ».",
 "✂️ MONTAGE : bruit de perceuse puis horloge accélérée.",
])
line("C'est le même cerveau qui gère ton compte de trading.", [
 "🎬 PLAN : GAUCHE, même prise.",
 "🎭 JEU : index tapoté sur la tempe, regard vers la caméra.",
 "🗣️ VOIX : chute sèche. Appuie « même ».",
])

section("PARTIE 2 — LE NOM + LA PREUVE — 0:12 à 0:27")
line("Ça s'appelle l'EXCÈS DE CONFIANCE.", note_mot_cle("EXCÈS DE CONFIANCE"))
line("Deux chercheurs ont analysé les comptes de plus de 66 000 foyers chez un courtier américain.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre la ligne.",
 "🎭 JEU : ton de conteur. Sur « 66 000 », tu écartes les mains.",
 "🗣️ VOIX : appuie « 66 000 ».",
 "✂️ MONTAGE : animation IA n°1 (milliers de petites icônes de comptes qui s'alignent). Ticks de compteur.",
])
line("Ceux qui tradaient le plus gagnaient 11,4 % par an. Le marché, lui, faisait 17,9 %.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : main basse sur « 11,4 », main haute sur « 17,9 ».",
 "🗣️ VOIX : appuie les deux chiffres, mini-pause entre les deux phrases.",
 "✂️ MONTAGE : animation IA n°2 (deux barres : « 11,4 % » courte, « 17,9 % » haute en #F4C430). « Clang » sur 17,9.",
])
line("Leur conclusion tient en une phrase : trader, c'est dangereux pour ta richesse.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : petit sourire amer, puis regard droit dans l'objectif sur « dangereux ».",
 "🗣️ VOIX : lente. Appuie fort sur « dangereux » : c'est la punchline du bloc.",
 "✂️ MONTAGE : mini-zoom de 105 %. Texte « TRADER = DANGEREUX POUR TA RICHESSE ».",
])

section("PARTIE 3 — LE LIEN TRADING — 0:27 à 0:50")
line("Et le scénario classique, tu le connais.", note_virage("classique"))
line("Trois trades gagnants d'affilée. Tu te sens invincible.", [
 "🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4 et tu regardes TON écran.",
 "🎭 JEU : petit poing serré de victoire à chaque trade gagnant (3 fois), puis tu te cales au fond de la chaise, satisfait.",
 "🗣️ VOIX : de plus en plus euphorique. Appuie « invincible ».",
 "✂️ MONTAGE : animation IA n°3 (3 coches vertes). « Ding » ×3.",
])
line("Alors tu doubles la taille de ta position.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : clic de souris appuyé, sourire sûr de toi.",
 "🗣️ VOIX : confiante, rapide.",
 "✂️ MONTAGE : animation IA n°3 suite (la position double de taille). Clic.",
])
line("Un seul trade perdant… et il efface les trois gains.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : regard figé, puis tu fermes les yeux une seconde.",
 "🗣️ VOIX : 0,5 s de silence au niveau des « … ». « efface » sec.",
 "✂️ MONTAGE : animation IA n°4 (une grosse barre rouge efface les trois coches). Alarme courte, puis 0,5 s de silence.",
])
line("Ta taille de position ne doit pas dépendre de ton humeur.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu secoues la tête lentement, main à plat qui fait « stop ».",
 "🗣️ VOIX : posée, ferme. Appuie « humeur ».",
])
line("La règle : même risque par trade. Que tu viennes de gagner… ou de perdre.", [
 "🎬 PLAN : FACE, très serré (visage).",
 "🎭 JEU : index levé à côté du visage, regard droit dans l'objectif.",
 "🗣️ VOIX : lente, chaque mot pesé. Appuie « même risque ».",
 "✂️ MONTAGE : texte « MÊME RISQUE PAR TRADE ». Bruit de marteau de juge.",
])

section("CONCLUSION + CTA — 0:50 à 0:58")
line("Alors, toujours sûr de conduire mieux que la moyenne ?", [
 "🎬 PLAN : FACE, même cadrage qu'à la ligne 01 (c'est la boucle).",
 "🎭 JEU : tu reprends LES MÊMES clés, qui pendent de ton index comme au hook. Sourcils levés.",
 "🗣️ VOIX : complice, plus lente qu'au début.",
 "✂️ MONTAGE : bruit de clés (le même qu'au début).",
])
line("Ton pire trade d'excès de confiance, c'était quoi ? Dis-le en commentaire.", note_cta("Lève la main si tu conduis mieux que la moyenne", "Envoie ça au pote qui double sa position après 3 trades gagnants"))

build(
    title="SCRIPT REEL — BIAIS #5 : L'EXCÈS DE CONFIANCE",
    subtitle="Série « Ton cerveau te ment » — épisode 5/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA",
    props=["1 trousseau de clés de voiture, le même du début à la fin : c'est lui qui fait la boucle.",
           "Écran derrière toi : un graphique en bougies (capture TradingView), visible et un peu flou sur les 3 angles."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_BIAIS_05_EXCES_CONFIANCE.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — 66 000 comptes (0:14)", "Thousands of tiny golden account icons fill the screen and line up into a grid; a counter in the corner ticks up to \"66,465\"."),
         ("2 — 11,4 % vs 17,9 % (0:19)", "Two vertical bars grow side by side: a short grey bar labeled \"11.4%\" and a tall golden bar labeled \"17.9%\"."),
         ("3 — 3 gains puis x2 (0:30)", "Three green check marks appear one after another, then a position block doubles in size with a pulse."),
         ("4 — L'effacement (0:38)", "A single huge red bar sweeps across and wipes out the three green check marks; the screen shakes once."),
        ],
        montage=[
         ("0:00-0:05", "FACE + clés", "✋ MIEUX QUE LA MOYENNE ?", "Clés, cloche grave"),
         ("0:05-0:10", "GAUCHE", "Sous-titres", "Perceuse, horloge"),
         ("0:10-0:12", "Carton DA plein écran", "EXCÈS DE CONFIANCE", "Boom + glitch"),
         ("0:12-0:22", "IA n°1, n°2 (DROITE)", "(aucun sous-titre sur l'IA)", "Ticks, clang"),
         ("0:22-0:27", "FACE", "TRADER = DANGEREUX POUR TA RICHESSE", "—"),
         ("0:27-0:42", "FACE → IA n°3 (DROITE) → IA n°4", "Sous-titres", "Whoosh, ding ×3, clic, alarme"),
         ("0:42-0:50", "GAUCHE → FACE", "MÊME RISQUE PAR TRADE", "Marteau de juge"),
         ("0:50-0:58", "FACE + clés (boucle)", "Envoie ça au pote qui…", "Clés, fin sèche"),
        ],
        hooks=["**A — La conduite (celle du script) :** « Lève la main si tu conduis mieux que la moyenne. »",
               "**B — Le chiffre :** « Les particuliers qui tradent le plus gagnent moins que ceux qui ne font rien. Et c'est mesuré. »",
               "**C — Le trader :** « Trois trades gagnants d'affilée. C'est exactement là que tu es le plus en danger. »"],
        facts=["**66 000 foyers / 11,4 % vs 17,9 % :** Barber & Odean (2000), « Trading Is Hazardous to Your Wealth », Journal of Finance, 55(2). 66 465 foyers chez un courtier à prix réduit américain, 1991-1996. Le quintile qui tradait le plus a obtenu 11,4 % par an net de frais, contre 17,9 % pour l'indice de marché. Le foyer moyen faisait 16,4 % net. La phrase « trading is hazardous to your wealth » vient des auteurs, qui attribuent le surtrading à l'excès de confiance. ⚠️ Données des années 1990 (frais plus élevés qu'aujourd'hui), et la version working paper donne des chiffres légèrement différents.",
               "**Les conducteurs :** Svenson (1981) a trouvé qu'une large majorité d'étudiants se jugeaient meilleurs conducteurs que la médiane (le chiffre de 93 % pour l'échantillon américain est souvent cité, mais je ne l'ai pas revérifié dans l'article). C'est pour ça que le script dit seulement « presque tout le monde ».",
               "**« On ne peut pas tous être au-dessus de la moyenne » :** à strictement parler, c'est vrai pour la médiane (la moitié est forcément en dessous). Pour une moyenne, c'est vrai dans les distributions habituelles. Si quelqu'un pinaille : « au-dessus de la médiane », c'est impossible pour plus de 50 %.",
               "**Scénario 3 gains puis x2 :** exemple illustratif, pas une statistique."],
        sources=["Barber, B. M. & Odean, T. (2000). Trading Is Hazardous to Your Wealth: The Common Stock Investment Performance of Individual Investors. Journal of Finance, 55(2), 773-806.",
                 "Barber, B. M. & Odean, T. (2001). Boys Will Be Boys: Gender, Overconfidence, and Common Stock Investment. Quarterly Journal of Economics, 116(1).",
                 "Svenson, O. (1981). Are we all less risky and more skillful than our fellow drivers? Acta Psychologica, 47(2)."]),
    first_last_note="Commence par 01, 02, 03 puis 16, 17 pour que les clés soient dans la même main et à la même position (la boucle). Les lignes 04-05, 07-08 et 11-12 peuvent se jouer d'un trait (annonce « ligne quatre-cinq »).",
)
