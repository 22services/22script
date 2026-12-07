"""Épisode 08 — Biais de récence. Lancer : python3 episodes/ep08_biais_recence.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

section("HOOK — 0:00 à 0:05")
line("Hier, un avion s'est écrasé. Demain, tu prends l'avion.", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens une carte d'embarquement (imprimée ou dessinée) à environ 25 cm de l'objectif.",
 "🎭 JEU : regard caméra, sérieux. Sur « demain », tu lèves la carte d'embarquement.",
 "🗣️ VOIX : grave, rapide. Appuie « Hier » puis « Demain ».",
 "✂️ MONTAGE : bruit de réacteur au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « ✈️ HIER : CRASH ».",
])
line("T'as plus peur qu'il y a une semaine ?", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : sourcils levés, la carte qui tremble un peu dans ta main.",
 "🗣️ VOIX : question directe. 0,5 s de silence après.",
])
line("Pourtant, le risque n'a quasiment pas bougé.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu poses la carte à plat devant toi. Petit haussement d'épaules sur « pas bougé ».",
 "🗣️ VOIX : calme, factuelle. Appuie « pas bougé ».",
 "✂️ MONTAGE : le zoom s'arrête net (punch-in à 120 %) + cloche grave résonnante.",
])

section("PARTIE 1 — LE QUOTIDIEN — 0:05 à 0:12")
line("Ce qui vient de se passer pèse plus lourd dans ta tête que tout le reste.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tes deux mains en balance ; celle de « vient de se passer » descend fort.",
 "🗣️ VOIX : posée. Appuie « plus lourd ».",
])
line("✂️ Un été pluvieux, et tout le monde jure que le climat se refroidit.", note_coupable(
 "🎬 PLAN : GAUCHE, même prise.",
 "🎭 JEU : tu regardes par la fenêtre imaginaire, l'air convaincu, puis tu reviens à la caméra en souriant.",
 "🗣️ VOIX : amusée.",
 "✂️ MONTAGE : bruit de pluie léger."))

section("PARTIE 2 — LE NOM + LA PREUVE — 0:12 à 0:30")
line("Ça s'appelle le BIAIS DE RÉCENCE.", note_mot_cle("RÉCENCE"))
line("Un chercheur, Shlomo Benartzi, a regardé des milliers de salariés américains et leur épargne retraite.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre la ligne.",
 "🎭 JEU : ton de conteur, tu ouvres un dossier sur le bureau.",
 "🗣️ VOIX : appuie « épargne retraite ».",
 "✂️ MONTAGE : animation IA n°1 (deux entreprises : courbe qui monte sur 10 ans / courbe qui descend). Whoosh.",
])
line("Quand l'action de leur boîte avait été la pire des dix dernières années, ils en mettaient environ 10 %.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : main à plat, basse, sur « la pire ».",
 "🗣️ VOIX : appuie « la pire » et « 10 % ».",
 "✂️ MONTAGE : animation IA n°2 (une petite pile « 10 % » à côté de la courbe rouge). Son « tic ».",
])
line("Quand elle avait été la meilleure : environ 40 %.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : main qui monte haut sur « la meilleure ».",
 "🗣️ VOIX : appuie « la meilleure » et « 40 % ».",
 "✂️ MONTAGE : animation IA n°2 suite (une grosse pile « 40 % » à côté de la courbe verte). Son « clang ».",
])
line("Et ça ne prédisait rien de la suite. Ils misaient sur le rétroviseur.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : tu fais un geste de rétroviseur par-dessus ton épaule sur « rétroviseur ».",
 "🗣️ VOIX : lente. 0,3 s de pause après « suite ». Appuie « rétroviseur ».",
 "✂️ MONTAGE : texte « 🪞 RÉTROVISEUR » en #F4C430. Mini-zoom de 105 %.",
])

section("PARTIE 3 — LE LIEN TRADING — 0:30 à 0:50")
line("En trading, c'est encore pire.", note_virage("pire"))
line("Ta stratégie gagne pendant trois mois. Puis tu prends deux pertes d'affilée.", [
 "🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4 face à l'écran.",
 "🎭 JEU : sourire tranquille, puis grimace sur « deux pertes ».",
 "🗣️ VOIX : détendue au début, puis plus sèche.",
 "✂️ MONTAGE : animation IA n°3 (une courbe de capital qui monte longtemps, puis deux petites marches rouges). Deux « tic » d'erreur.",
])
line("Et là, tu changes tout. Nouvelle stratégie, nouvel indicateur.", [
 "🎬 PLAN : DROITE, même prise.",
 "🎭 JEU : tu cliques frénétiquement, comme si tu effaçais tout.",
 "🗣️ VOIX : rapide, agacée.",
 "✂️ MONTAGE : sons de clics rapides et bruit de papier froissé.",
])
line("Deux trades, c'est du bruit. Pas une preuve.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu montres deux doigts, puis tu les balaies d'un revers de main.",
 "🗣️ VOIX : appuie « bruit » et « preuve ».",
])
line("Juge une stratégie sur cent trades minimum. Pas sur les deux derniers.", [
 "🎬 PLAN : FACE, très serré (visage).",
 "🎭 JEU : index levé à côté du visage, regard droit dans l'objectif.",
 "🗣️ VOIX : lente, chaque mot pesé. Appuie « cent ».",
 "✂️ MONTAGE : texte « 100 TRADES > 2 TRADES » en #F4C430. Bruit de marteau de juge.",
])

section("CONCLUSION + CTA — 0:50 à 0:58")
line("Alors… tu le prends, cet avion ?", [
 "🎬 PLAN : FACE, même cadrage qu'à la ligne 01 (c'est la boucle).",
 "🎭 JEU : tu reprends LA MÊME carte d'embarquement, à la même place qu'au hook. Sourire.",
 "🗣️ VOIX : complice, plus lente qu'au début.",
 "✂️ MONTAGE : bruit de réacteur (le même qu'au début).",
])
line("Sur combien de trades tu juges ta stratégie ? Réponds en commentaire.", note_cta("Hier, un avion s'est écrasé", "Envoie ça au pote qui change de stratégie toutes les semaines"))

build(
    title="SCRIPT REEL — BIAIS #8 : LE BIAIS DE RÉCENCE",
    subtitle="Série « Ton cerveau te ment » — épisode 8/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA",
    props=["Une carte d'embarquement (imprimée ou dessinée). La même du début à la fin : c'est elle qui fait la boucle.",
           "Un dossier ou une chemise cartonnée sur le bureau (ligne 07).",
           "Écran derrière toi : une courbe de capital (equity curve) qui monte, visible et un peu floue sur les 3 angles."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_BIAIS_08_RECENCE.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — Les deux entreprises (0:15)", "Two company logos side by side: under the first a stock line rising steadily over \"10 YEARS\", under the second a stock line falling over \"10 YEARS\"."),
         ("2 — Les piles (0:19)", "Next to the falling red line, a small stack of coins labeled \"10%\" appears; next to the rising green line, a tall stack labeled \"40%\" grows."),
         ("3 — Les deux pertes (0:32)", "An equity curve climbs smoothly for a long time, then two small red steps down appear; a cursor hovers over a big \"DELETE STRATEGY\" button."),
        ],
        montage=[
         ("0:00-0:05", "FACE + carte d'embarquement", "✈️ HIER : CRASH", "Réacteur, cloche grave"),
         ("0:05-0:11", "GAUCHE", "Sous-titres", "Pluie légère"),
         ("0:11-0:14", "Carton DA plein écran", "RÉCENCE", "Boom + glitch"),
         ("0:14-0:25", "IA n°1, n°2 (DROITE)", "(aucun sous-titre sur l'IA)", "Whoosh, tic, clang"),
         ("0:25-0:30", "FACE", "🪞 RÉTROVISEUR", "—"),
         ("0:30-0:42", "FACE → IA n°3 (DROITE) → DROITE → GAUCHE", "Sous-titres", "Erreurs, clics, papier froissé"),
         ("0:42-0:50", "FACE", "100 TRADES > 2 TRADES", "Marteau de juge"),
         ("0:50-0:58", "FACE + carte (boucle)", "Envoie ça au pote qui…", "Réacteur, fin sèche"),
        ],
        hooks=["**A — L'avion (celle du script) :** « Hier, un avion s'est écrasé. Demain, tu prends l'avion. T'as plus peur qu'il y a une semaine ? »",
               "**B — L'étude :** « Des milliers de salariés ont misé leur retraite… en regardant dans le rétroviseur. »",
               "**C — Le trader :** « Deux pertes d'affilée et tu changes de stratégie ? C'est ton cerveau qui te ment. »"],
        facts=["**Benartzi (2001), Journal of Finance :** sur des plans d'épargne retraite américains (401(k)), les salariés des entreprises dont l'action avait le moins performé sur les 10 années précédentes plaçaient en moyenne 10,37 % de leur épargne dans l'action de leur employeur ; ceux des entreprises les plus performantes, 39,70 %. Ces allocations ne prédisaient pas les rendements futurs. Arrondis à l'oral : « environ 10 % » et « environ 40 % ».",
               "**« Des milliers de salariés » :** l'étude porte sur des plans d'entreprise (unité = l'entreprise, des milliers de participants au total). Formulation prudente et non chiffrée exprès.",
               "**Avion :** « le risque n'a quasiment pas bougé » est vrai au sens où un accident isolé ne change pas la fréquence de fond (très faible) des accidents commerciaux. Pas de chiffre donné à l'oral exprès.",
               "**« Cent trades minimum » :** c'est une règle pratique de prudence, pas un seuil statistique universel. Le nombre nécessaire dépend du taux de réussite et de la variance de la stratégie.",
               "**Nom du biais :** en psychologie, « effet de récence » désigne au sens strict la mémoire des derniers éléments d'une liste. En finance, on parle de biais de récence (ou d'extrapolation) pour la surpondération des événements récents. Benartzi parle d'« extrapolation » des performances passées."],
        sources=["Benartzi, S. (2001). Excessive Extrapolation and the Allocation of 401(k) Accounts to Company Stock. Journal of Finance, 56(5), 1747-1764.",
                 "Tversky, A. & Kahneman, D. (1973). Availability: A heuristic for judging frequency and probability. Cognitive Psychology, 5(2)."]),
    first_last_note="Commence par 01, 02, 03 puis 16, 17 pour que la carte d'embarquement soit dans la même main et à la même position (la boucle). Les lignes 04-05, 07-08-09 et 12-13 peuvent se jouer d'un trait (annonce « ligne sept-huit-neuf »).",
)
