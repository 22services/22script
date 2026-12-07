"""Épisode 06 — Ancrage. Lancer : python3 episodes/ep06_ancrage.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

section("HOOK — 0:00 à 0:05")
line("Ce t-shirt coûte 30 €. Tu le prends ?", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens une étiquette de prix « 30 € » entre deux doigts, à environ 25 cm de l'objectif.",
 "🎭 JEU : regard caméra, moue hésitante, comme un client devant un rayon.",
 "🗣️ VOIX : neutre, question simple. 0,3 s de silence après.",
 "✂️ MONTAGE : bip de caisse au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « 30 € ».",
])
line("Et maintenant : « 80 €, soldé à 30 € ».", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu retournes l'étiquette : au dos, « 80 € » barré et « 30 € ». Grand sourire « bonne affaire ».",
 "🗣️ VOIX : enthousiaste, ton de pub. Appuie « 80 ».",
 "✂️ MONTAGE : « 80 € » barré qui apparaît + « ding ».",
])
line("Même t-shirt. Même prix. Mais d'un coup, ça a l'air d'une affaire.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : sourire qui disparaît. Tu poses l'étiquette sur le bureau. Regard sérieux sur « affaire ».",
 "🗣️ VOIX : posée, chaque phrase détachée.",
 "✂️ MONTAGE : le zoom s'arrête net sur « affaire » (punch-in à 120 %) + cloche grave résonnante.",
])

section("PARTIE 1 — LE QUOTIDIEN — 0:05 à 0:11")
line("Ton cerveau ne juge pas un prix tout seul. Il le compare au premier chiffre qu'il a vu.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : index sur la tempe, puis tu dessines un « 1 » dans l'air sur « premier chiffre ».",
 "🗣️ VOIX : explicative, calme. Appuie « premier ».",
])

section("PARTIE 2 — LE NOM + LA PREUVE — 0:11 à 0:28")
line("Ça s'appelle le BIAIS D'ANCRAGE.", note_mot_cle("BIAIS D'ANCRAGE"))
line("Kahneman et Tversky font tourner une roue de la fortune truquée : elle s'arrête sur 10, ou sur 65.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre la ligne.",
 "🎭 JEU : tu fais tourner une roue imaginaire avec la main.",
 "🗣️ VOIX : ton de conteur. Appuie « truquée », « 10 » et « 65 ».",
 "✂️ MONTAGE : animation IA n°1 (roue de la fortune qui s'arrête sur 10, puis sur 65). Cliquetis de roue.",
])
line("Puis ils demandent : quel pourcentage des pays de l'ONU sont africains ?", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : tu lèves les sourcils, ton de quiz.",
 "🗣️ VOIX : question claire, lente.",
 "✂️ MONTAGE : animation IA n°2 (carte du monde, l'Afrique s'allume). Texte « % DE PAYS AFRICAINS À L'ONU ? ».",
])
line("Ceux qui avaient vu 10 répondent environ 25 %. Ceux qui avaient vu 65 : environ 45 %.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : main basse sur « 25 % », main haute sur « 45 % ».",
 "🗣️ VOIX : appuie les deux chiffres, mini-pause entre les deux.",
 "✂️ MONTAGE : « 10 → 25 % » puis « 65 → 45 % » en #F4C430, avec un « clang » chacun.",
])
line("Un chiffre totalement au hasard… a fait bouger leur réponse de 20 points.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : regard planté dans l'objectif, tête légèrement penchée (« t'imagines ? »).",
 "🗣️ VOIX : 0,5 s de pause au niveau des « … ». Appuie fort sur « au hasard » : c'est la punchline du bloc.",
 "✂️ MONTAGE : mini-zoom de 105 %.",
])

section("PARTIE 3 — LE LIEN TRADING — 0:28 à 0:50")
line("En trading, ton ancre, c'est ton prix d'entrée.", note_virage("prix d'entrée"))
line("Tu as acheté à 100. Le prix tombe à 80.", [
 "🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4 et tu regardes TON écran.",
 "🎭 JEU : tu suis la baisse du doigt sur l'écran, mâchoire serrée.",
 "🗣️ VOIX : factuelle. Appuie « 100 » puis « 80 ».",
 "✂️ MONTAGE : animation IA n°3 (ligne « ENTRÉE 100 » en pointillés dorés, le prix chute à 80). Ticks.",
])
line("Et tu te dis : « j'attends juste qu'il revienne à 100 ».", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : tu croises les bras, regard fixe sur l'écran, têtu.",
 "🗣️ VOIX : la citation en petite voix intérieure, un peu têtue.",
 "✂️ MONTAGE : animation IA n°3 suite (le prix stagne loin sous la ligne pointillée). Tic-tac.",
])
line("Mais 100, c'est TON chiffre. Le marché ne le connaît pas.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu te pointes du doigt sur « TON », puis paume ouverte vers l'écran sur « Le marché ».",
 "🗣️ VOIX : ferme. Appuie fort sur « TON ».",
])
line("Pareil pour le « plus haut historique » qu'on attend de revoir.", [
 "🎬 PLAN : GAUCHE, même prise.",
 "🎭 JEU : main qui monte haut au-dessus de ta tête sur « plus haut historique ».",
 "🗣️ VOIX : un peu ironique.",
])
line("La seule question : à ce prix-là, aujourd'hui, tu achèterais ?", [
 "🎬 PLAN : FACE, très serré (visage).",
 "🎭 JEU : index levé à côté du visage, regard droit dans l'objectif, sans cligner des yeux.",
 "🗣️ VOIX : lente, chaque mot pesé. Appuie « aujourd'hui ».",
 "✂️ MONTAGE : texte « À CE PRIX, AUJOURD'HUI, TU ACHÈTERAIS ? ».",
])
line("Non ? Alors ton prix d'entrée ne compte plus.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu secoues doucement la tête sur « Non ? », puis geste tranchant de la main à plat.",
 "🗣️ VOIX : « ne compte plus » net et définitif, voix qui descend.",
 "✂️ MONTAGE : bruit de marteau de juge.",
])

section("CONCLUSION + CTA — 0:50 à 0:58")
line("Alors… ce t-shirt à 30 €. Bonne affaire ?", [
 "🎬 PLAN : FACE, même cadrage qu'à la ligne 01 (c'est la boucle).",
 "🎭 JEU : tu reprends LA MÊME étiquette, à la même place qu'au hook. Sourcils levés.",
 "🗣️ VOIX : complice, plus lente qu'au début.",
 "✂️ MONTAGE : bip de caisse (le même qu'au début).",
])
line("Ton ancre à toi, c'est quel prix ? Dis-le en commentaire.", note_cta("Ce t-shirt coûte 30 €", "Envoie ça au pote qui attend que sa crypto revienne à son prix d'achat"))

build(
    title="SCRIPT REEL — BIAIS #6 : LE BIAIS D'ANCRAGE",
    subtitle="Série « Ton cerveau te ment » — épisode 6/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA",
    props=["1 étiquette de prix en carton : « 30 € » d'un côté, « 80 € » barré + « 30 € » de l'autre. La même du début à la fin : c'est elle qui fait la boucle.",
           "Écran derrière toi : un graphique en baisse avec une ligne horizontale « prix d'entrée » au-dessus (capture TradingView), visible et un peu flou sur les 3 angles."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_BIAIS_06_ANCRAGE.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — La roue (0:13)", "A colorful wheel of fortune spins and stops on \"10\"; then it spins again and stops on \"65\". A small label \"RIGGED\" blinks."),
         ("2 — L'ONU (0:17)", "A flat world map; the African continent lights up in gold; a question mark pulses above it."),
         ("3 — L'ancre (0:30)", "A golden dotted horizontal line labeled \"ENTRY 100\" stays fixed while the price line falls to \"80\" and stays flat far below it; a small anchor icon hangs from the dotted line."),
        ],
        montage=[
         ("0:00-0:05", "FACE + étiquette", "30 € · 80 € barré", "Bip de caisse, ding, cloche grave"),
         ("0:05-0:09", "GAUCHE", "Sous-titres", "—"),
         ("0:09-0:11", "Carton DA plein écran", "BIAIS D'ANCRAGE", "Boom + glitch"),
         ("0:11-0:19", "IA n°1, n°2 (DROITE)", "(aucun sous-titre sur l'IA)", "Roue"),
         ("0:19-0:28", "FACE", "10 → 25 % · 65 → 45 %", "Clang ×2"),
         ("0:28-0:42", "FACE → IA n°3 (DROITE) → GAUCHE", "Sous-titres", "Whoosh, ticks, tic-tac"),
         ("0:42-0:50", "FACE", "À CE PRIX, AUJOURD'HUI, TU ACHÈTERAIS ?", "Marteau de juge"),
         ("0:50-0:58", "FACE + étiquette (boucle)", "Envoie ça au pote qui…", "Bip, fin sèche"),
        ],
        hooks=["**A — L'étiquette (celle du script) :** « Ce t-shirt coûte 30 €. Tu le prends ? »",
               "**B — La roue :** « Une roue de la fortune truquée a suffi à changer la réponse des gens de 20 points. »",
               "**C — Le trader :** « Tu attends que ton trade revienne à ton prix d'entrée ? Le marché ne sait même pas qu'il existe. »"],
        facts=["**La roue truquée :** Tversky & Kahneman (1974), « Judgment under Uncertainty: Heuristics and Biases », Science, 185. La roue s'arrêtait sur 10 ou 65. Estimations du pourcentage de pays africains à l'ONU : environ 25 % après 10, environ 45 % après 65 (les sources parlent de médianes, certaines de moyennes : le script dit « environ »). La roue n'apportait aucune information : c'est pour ça que c'est un biais.",
               "**« 20 points » :** différence entre 45 % et 25 %.",
               "**Le prix d'entrée :** exemple illustratif (100 → 80), pas une statistique. Le lien entre ancrage et prix d'achat en bourse est documenté dans la littérature sur l'effet de disposition (Shefrin & Statman, 1985)."],
        sources=["Tversky, A. & Kahneman, D. (1974). Judgment under Uncertainty: Heuristics and Biases. Science, 185(4157), 1124-1131.",
                 "Kahneman, D. (2011). Thinking, Fast and Slow (Système 1 / Système 2), chapitre 11 « Anchors ».",
                 "Shefrin, H. & Statman, M. (1985). The Disposition to Sell Winners Too Early and Ride Losers Too Long. Journal of Finance, 40(3)."]),
    first_last_note="Commence par 01, 02, 03 puis 17, 18 pour que l'étiquette soit dans la même main et à la même position (la boucle). Les lignes 06-07, 11-12 et 13-14 peuvent se jouer d'un trait (annonce « ligne six-sept »).",
)
