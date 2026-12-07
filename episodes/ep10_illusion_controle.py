"""Épisode 10 — Illusion de contrôle. Lancer : python3 episodes/ep10_illusion_controle.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

section("HOOK — 0:00 à 0:05")
line("Pourquoi tu souffles sur les dés avant de les lancer ?", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens deux dés dans ton poing fermé, à environ 25 cm de l'objectif.",
 "🎭 JEU : tu souffles vraiment sur ton poing sur « souffles », regard caméra par-dessus.",
 "🗣️ VOIX : rapide, ton de défi.",
 "✂️ MONTAGE : bruit de dés qu'on secoue au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « 🎲 TU SOUFFLES ? ».",
])
line("Tu sais très bien que ça ne change rien.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : sourcils levés, petit sourire.",
 "🗣️ VOIX : complice. 0,3 s de silence après.",
])
line("Et pourtant… tu le fais quand même.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu lances les dés sur le bureau sur « quand même ».",
 "🗣️ VOIX : 0,5 s de pause au niveau des « … ». Appuie « quand même ».",
 "✂️ MONTAGE : son des dés qui roulent, le zoom s'arrête net (punch-in à 120 %) + cloche grave résonnante.",
])

section("PARTIE 1 — LE QUOTIDIEN — 0:05 à 0:12")
line("Ton cerveau déteste le hasard. Alors il s'invente du contrôle.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu serres le poing sur « contrôle ».",
 "🗣️ VOIX : posée. Appuie « déteste » et « contrôle ».",
])
line("✂️ Appuyer dix fois sur le bouton de l'ascenseur. Choisir « ses » numéros au loto.", note_coupable(
 "🎬 PLAN : GAUCHE, même prise.",
 "🎭 JEU : tu tapotes frénétiquement un bouton imaginaire, puis tu coches une grille imaginaire.",
 "🗣️ VOIX : amusée, rythmée.",
 "✂️ MONTAGE : bips d'ascenseur rapides."))

section("PARTIE 2 — LE NOM + LA PREUVE — 0:12 à 0:30")
line("Ça s'appelle l'ILLUSION DE CONTRÔLE.", note_mot_cle("ILLUSION DE CONTRÔLE"))
line("En 1975, la psychologue Ellen Langer vend des tickets de loterie à des employés de bureau.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre la ligne.",
 "🎭 JEU : ton de conteur, tu tends un ticket imaginaire.",
 "🗣️ VOIX : appuie « 1975 ».",
 "✂️ MONTAGE : animation IA n°1 (un éventail de tickets de loterie). Son de papier.",
])
line("Certains choisissent leur ticket. Les autres en reçoivent un au hasard.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : une main qui « choisit », l'autre qui « reçoit ».",
 "🗣️ VOIX : appuie « choisissent » puis « au hasard ».",
 "✂️ MONTAGE : animation IA n°2 (une main choisit un ticket, une autre main reçoit un ticket). Whoosh.",
])
line("Ensuite, elle propose de leur racheter. Ceux qui avaient choisi demandent beaucoup plus cher.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : tu serres le ticket imaginaire contre toi sur « beaucoup plus cher ».",
 "🗣️ VOIX : appuie « beaucoup plus cher ».",
 "✂️ MONTAGE : animation IA n°2 suite (une étiquette de prix qui gonfle au-dessus du ticket choisi). Son « cha-ching ».",
])
line("Même chance de gagner. Mais l'impression de la maîtriser.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : mains à plat sur le bureau sur « même chance », puis index sur la tempe sur « impression ».",
 "🗣️ VOIX : lente. Appuie « impression ».",
 "✂️ MONTAGE : texte « MÊME CHANCE 🎟️ = 🎟️ » en #F4C430. Mini-zoom de 105 %.",
])
line("✂️ Une grosse étude de 2021 n'a pas retrouvé cet effet du choix. Mais les dés, eux, on souffle toujours dessus.", note_coupable(
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : honnête, main ouverte sur « pas retrouvé ». Clin d'œil sur « on souffle toujours ».",
 "🗣️ VOIX : franche, plus rapide.",
 "✂️ MONTAGE : petit texte « réplication 2021 » en bas, discret."))

section("PARTIE 3 — LE LIEN TRADING — 0:30 à 0:50")
line("En trading, l'illusion de contrôle a un nom : l'overtrading.", note_virage("overtrading"))
line("Plus tu cliques, plus tu as l'impression de maîtriser.", [
 "🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4 face à l'écran.",
 "🎭 JEU : tu cliques de plus en plus vite, concentré.",
 "🗣️ VOIX : de plus en plus rapide. Appuie « maîtriser ».",
 "✂️ MONTAGE : animation IA n°3 (une souris qui clique en rafale, des ordres qui s'empilent, un compteur de frais qui grimpe). Clics rapides.",
])
line("Tu « sens » le marché. Tu déplaces ton stop. Tu rentres, tu sors.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : yeux fermés sur « sens », puis gestes rapides de la main sur chaque action.",
 "🗣️ VOIX : rythmée, trois temps.",
])
line("Sauf que le marché se fiche de ton intuition. Et chaque clic te coûte des frais.", [
 "🎬 PLAN : FACE, très serré (visage).",
 "🎭 JEU : regard droit dans l'objectif, tu hausses les épaules sur « se fiche ».",
 "🗣️ VOIX : lente. Appuie « frais ».",
 "✂️ MONTAGE : texte « + DE CLICS ≠ + DE CONTRÔLE » en #F4C430. Bruit de marteau de juge.",
])

section("CONCLUSION + CTA — 0:50 à 0:58")
line("Alors… tu souffles encore sur les dés ?", [
 "🎬 PLAN : FACE, même cadrage qu'à la ligne 01 (c'est la boucle).",
 "🎭 JEU : tu reprends LES MÊMES dés dans ton poing, à la même place qu'au hook. Tu souffles dessus en souriant.",
 "🗣️ VOIX : complice, plus lente qu'au début.",
 "✂️ MONTAGE : bruit de dés qu'on secoue (le même qu'au début).",
])
line("C'est quoi ton rituel porte-bonheur ? Dis-le en commentaire.", note_cta("Pourquoi tu souffles sur les dés", "Envoie ça au pote qui overtrade"))

build(
    title="SCRIPT REEL — BIAIS #10 : L'ILLUSION DE CONTRÔLE",
    subtitle="Série « Ton cerveau te ment » — épisode 10/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA",
    props=["Deux dés. Les mêmes du début à la fin : ce sont eux qui font la boucle.",
           "Écran derrière toi : une plateforme avec beaucoup d'ordres ouverts, visible et un peu floue sur les 3 angles."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_BIAIS_10_ILLUSION_CONTROLE.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — Les tickets (0:15)", "A fan of lottery tickets spreads out in the center; a year \"1975\" appears briefly at the top."),
         ("2 — Choisir ou recevoir (0:19)", "On the left a hand carefully picks one ticket from the fan; on the right a hand simply receives a ticket. A price tag above the chosen ticket inflates like a balloon."),
         ("3 — L'overtrading (0:34)", "A computer mouse clicks frantically, buy and sell orders pile up on a chart, and a counter labeled \"FEES\" keeps rising in yellow."),
        ],
        montage=[
         ("0:00-0:05", "FACE + dés", "🎲 TU SOUFFLES ?", "Dés, cloche grave"),
         ("0:05-0:11", "GAUCHE", "Sous-titres", "Bips d'ascenseur"),
         ("0:11-0:14", "Carton DA plein écran", "ILLUSION DE CONTRÔLE", "Boom + glitch"),
         ("0:14-0:24", "IA n°1, n°2 (DROITE)", "(aucun sous-titre sur l'IA)", "Papier, whoosh, cha-ching"),
         ("0:24-0:31", "FACE", "MÊME CHANCE 🎟️ = 🎟️ · réplication 2021", "—"),
         ("0:31-0:43", "FACE → IA n°3 (DROITE) → GAUCHE", "Sous-titres", "Clics rapides"),
         ("0:43-0:50", "FACE", "+ DE CLICS ≠ + DE CONTRÔLE", "Marteau de juge"),
         ("0:50-0:58", "FACE + dés (boucle)", "Envoie ça au pote qui…", "Dés, fin sèche"),
        ],
        hooks=["**A — Les dés (celle du script) :** « Pourquoi tu souffles sur les dés avant de les lancer ? »",
               "**B — Le ticket :** « Même ticket, même chance de gagner. Mais si tu l'as choisi, tu le revends beaucoup plus cher. »",
               "**C — Le trader :** « Plus tu cliques, plus tu crois maîtriser le marché. C'est l'inverse. »"],
        facts=["**Langer (1975), expérience de la loterie :** des employés de bureau recevaient un ticket (tiré au hasard ou choisi par eux). Au moment où on proposait de le leur racheter, ceux qui l'avaient choisi demandaient en moyenne un prix nettement plus élevé. Les montants souvent cités (environ 8,67 $ contre 1,96 $) n'ont pas pu être vérifiés sur la source primaire : à l'oral, uniquement « beaucoup plus cher ». ⚠️ Petit échantillon.",
               "**Réplication (ligne coupable) :** Klusowski, Small & Simmons (2021, Psychological Science) ont mené 17 expériences préenregistrées (10 825 participants) et n'ont pas retrouvé l'effet du choix sur la confiance ou la valeur attribuée. Le script le dit honnêtement. Si la ligne est coupée, garder la mention « réplication 2021 » dans l'annexe et formuler la ligne 10 comme le résultat de Langer, pas comme une loi générale.",
               "**Les dés :** Henslin (1967), étude ethnographique de joueurs de craps : ils lancent doucement pour un petit nombre, fort pour un grand nombre. Observation qualitative, utilisée ici comme exemple du quotidien.",
               "**Overtrading et frais :** Barber & Odean (2000) montrent que les foyers qui tradent le plus ont la plus mauvaise performance nette, en partie à cause des coûts de transaction (voir épisode 5)."],
        sources=["Langer, E. J. (1975). The illusion of control. Journal of Personality and Social Psychology, 32(2), 311-328.",
                 "Klusowski, J., Small, D. A. & Simmons, J. P. (2021). Does choice cause an illusion of control? Psychological Science, 32(2), 159-172.",
                 "Henslin, J. M. (1967). Craps and magic. American Journal of Sociology, 73(3), 316-330.",
                 "Barber, B. M. & Odean, T. (2000). Trading is hazardous to your wealth. Journal of Finance, 55(2), 773-806."]),
    first_last_note="Commence par 01, 02, 03 puis 16, 17 pour que les dés soient dans la même main et à la même position (la boucle). Les lignes 04-05, 07-08-09 et 10-11 peuvent se jouer d'un trait.",
)
