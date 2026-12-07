"""Épisode 11 — Effet de disposition. Lancer : python3 episodes/ep11_effet_disposition.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

section("HOOK — 0:00 à 0:05")
line("T'as deux actions. Une à plus 20 %. L'autre à moins 20 %.", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens deux post-its : un vert « +20 % » dans la main droite, un rouge « −20 % » dans la main gauche, à environ 25 cm de l'objectif.",
 "🎭 JEU : regard caméra. Tu lèves le vert sur « plus 20 », le rouge sur « moins 20 ».",
 "🗣️ VOIX : rapide, ton de quiz.",
 "✂️ MONTAGE : son de quiz télé au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « 🟩 +20 % vs 🟥 −20 % ».",
])
line("Tu as besoin de cash. Tu en vends une. Laquelle ?", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu balances les deux post-its comme une balance, sourcils levés.",
 "🗣️ VOIX : appuie « Laquelle ». 0,5 s de silence après.",
 "✂️ MONTAGE : tic-tac de chrono pendant le silence.",
])
line("La verte, hein ? Comme presque tout le monde.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu lâches le post-it vert hors champ, sourire entendu. Tu gardes le rouge bien en main.",
 "🗣️ VOIX : complice. Appuie « presque tout le monde ».",
 "✂️ MONTAGE : le zoom s'arrête net (punch-in à 120 %) + cloche grave résonnante.",
])

section("PARTIE 1 — LE QUOTIDIEN — 0:05 à 0:11")
line("Vendre la verte, c'est encaisser une victoire. Vendre la rouge, c'est avouer une erreur.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : poing levé discret sur « victoire », grimace sur « avouer une erreur ».",
 "🗣️ VOIX : posée. Appuie « victoire » puis « erreur ».",
])
line("✂️ Comme garder un pull jamais porté, juste pour ne pas admettre que c'était un mauvais achat.", note_coupable(
 "🎬 PLAN : GAUCHE, même prise.",
 "🎭 JEU : tu fais semblant de plier un pull, l'air gêné.",
 "🗣️ VOIX : amusée.",
 "✂️ MONTAGE : petit « pop »."))

section("PARTIE 2 — LE NOM + LA PREUVE — 0:11 à 0:28")
line("Ça s'appelle l'EFFET DE DISPOSITION.", note_mot_cle("EFFET DE DISPOSITION"))
line("Le chercheur Terrance Odean a épluché les comptes de dix mille investisseurs particuliers.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre la ligne.",
 "🎭 JEU : ton de conteur, tu fais défiler une liasse de feuilles imaginaires.",
 "🗣️ VOIX : appuie « dix mille ».",
 "✂️ MONTAGE : animation IA n°1 (une grille de 10 000 petits comptes qui s'allument). Son de papier qui défile.",
])
line("Ils vendaient beaucoup plus volontiers leurs gagnants que leurs perdants.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : une main qui pousse vers la sortie (gagnants), l'autre qui serre (perdants).",
 "🗣️ VOIX : appuie « gagnants » et « perdants ».",
 "✂️ MONTAGE : animation IA n°2 (les cases vertes sortent du portefeuille, les rouges restent coincées). Whoosh.",
])
line("Et la suite ne leur donnait pas raison. Ils gardaient les mauvais chevaux.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : tu secoues la tête lentement sur « pas raison ».",
 "🗣️ VOIX : lente. Appuie « mauvais chevaux ».",
 "✂️ MONTAGE : texte « VENDRE 🟩 · GARDER 🟥 » en #F4C430. Mini-zoom de 105 %.",
])

section("PARTIE 3 — LE LIEN TRADING — 0:28 à 0:50")
line("En trading, ça donne la pire combinaison possible.", note_virage("pire"))
line("Tu coupes tes gains à plus 2 %, par peur qu'ils disparaissent.", [
 "🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4 face à l'écran.",
 "🎭 JEU : clic rapide, soulagement exagéré.",
 "🗣️ VOIX : rapide. Appuie « peur ».",
 "✂️ MONTAGE : animation IA n°3 (une petite barre verte coupée très tôt aux ciseaux). Son de ciseaux.",
])
line("Et tu laisses filer tes pertes jusqu'à moins 10 %, en espérant que ça revienne.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : mains jointes comme une prière sur « en espérant ».",
 "🗣️ VOIX : plus lente, suppliante.",
 "✂️ MONTAGE : animation IA n°3 suite (une barre rouge qui s'allonge, s'allonge…). Son grave qui descend.",
])
line("Petits gains, grosses pertes. Même avec plus de trades gagnants, tu peux perdre de l'argent.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : petit écart entre le pouce et l'index pour « petits gains », bras grands ouverts pour « grosses pertes ».",
 "🗣️ VOIX : appuie « perdre de l'argent ».",
])
line("Fixe ton stop et ton objectif AVANT d'entrer. Et respecte-les.", [
 "🎬 PLAN : FACE, très serré (visage).",
 "🎭 JEU : index levé à côté du visage, regard droit dans l'objectif.",
 "🗣️ VOIX : lente, chaque mot pesé. Appuie « AVANT ».",
 "✂️ MONTAGE : texte « STOP + OBJECTIF AVANT D'ENTRER » en #F4C430. Bruit de marteau de juge.",
])

section("CONCLUSION + CTA — 0:50 à 0:58")
line("Alors… tu vends laquelle, maintenant ?", [
 "🎬 PLAN : FACE, même cadrage qu'à la ligne 01 (c'est la boucle).",
 "🎭 JEU : tu ressors LES MÊMES deux post-its, à la même place qu'au hook. Tu tends le rouge vers la caméra.",
 "🗣️ VOIX : complice, plus lente qu'au début.",
 "✂️ MONTAGE : son de quiz télé (le même qu'au début).",
])
line("Ton plus long « ça va remonter », c'était sur quoi ? Dis-le en commentaire.", note_cta("T'as deux actions", "Envoie ça au pote qui coupe ses gains trop tôt"))

build(
    title="SCRIPT REEL — BIAIS #11 : L'EFFET DE DISPOSITION",
    subtitle="Série « Ton cerveau te ment » — épisode 11/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA",
    props=["2 post-its : un vert « +20 % » et un rouge « −20 % ». Les mêmes du début à la fin : ce sont eux qui font la boucle.",
           "Écran derrière toi : un portefeuille avec des lignes vertes et rouges, visible et un peu flou sur les 3 angles."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_BIAIS_11_EFFET_DISPOSITION.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — Les 10 000 comptes (0:14)", "A huge grid of tiny account icons lights up one by one; a counter in the corner rises to \"10,000\"."),
         ("2 — Vendre les gagnants (0:18)", "Inside a portfolio box, green squares slide out through an \"SELL\" door while red squares stay stuck inside, chained to the floor."),
         ("3 — Petits gains, grosses pertes (0:31)", "A short green bar is cut very early by scissors; next to it, a red bar keeps stretching down and down while a hand holds a sign \"IT WILL COME BACK\"."),
        ],
        montage=[
         ("0:00-0:05", "FACE + 2 post-its", "🟩 +20 % vs 🟥 −20 %", "Quiz télé, tic-tac, cloche grave"),
         ("0:05-0:11", "GAUCHE", "Sous-titres", "Pop"),
         ("0:11-0:14", "Carton DA plein écran", "EFFET DE DISPOSITION", "Boom + glitch"),
         ("0:14-0:22", "IA n°1, n°2 (DROITE)", "(aucun sous-titre sur l'IA)", "Papier, whoosh"),
         ("0:22-0:28", "FACE", "VENDRE 🟩 · GARDER 🟥", "—"),
         ("0:28-0:44", "FACE → IA n°3 (DROITE) → GAUCHE", "Sous-titres", "Ciseaux, son grave"),
         ("0:44-0:50", "FACE", "STOP + OBJECTIF AVANT D'ENTRER", "Marteau de juge"),
         ("0:50-0:58", "FACE + post-its (boucle)", "Envoie ça au pote qui…", "Quiz télé, fin sèche"),
        ],
        hooks=["**A — Le quiz (celle du script) :** « T'as deux actions. Une à plus 20 %. L'autre à moins 20 %. Tu en vends une. Laquelle ? »",
               "**B — L'étude :** « Dix mille investisseurs analysés. Presque tous font la même erreur quand ils vendent. »",
               "**C — Le trader :** « Tu peux gagner plus souvent que tu perds… et quand même perdre de l'argent. »"],
        facts=["**Nom :** l'effet de disposition a été nommé par Shefrin & Statman (1985) : tendance à vendre trop tôt les gagnants et à garder trop longtemps les perdants.",
               "**Odean (1998), Journal of Finance :** données de 10 000 comptes d'une grande société de courtage à prix réduit (États-Unis). Les investisseurs réalisent leurs gains beaucoup plus volontiers que leurs pertes (sauf en décembre, pour des raisons fiscales). Le résumé indique que ce comportement n'est pas justifié par la performance ultérieure du portefeuille. Le chiffre parfois cité (environ 3,4 % d'écart sur un an entre gagnants vendus et perdants gardés) n'a pas été vérifié sur l'article : pas de chiffre à l'oral. « Ils gardaient les mauvais chevaux » est la traduction imagée de ce résultat.",
               "**Différence avec l'épisode 2 (aversion à la perte) :** l'aversion à la perte explique pourquoi une perte fait plus mal ; l'effet de disposition est le comportement de vente qui en découle (vendre les gagnants, garder les perdants).",
               "**« Même avec plus de trades gagnants, tu peux perdre de l'argent » :** arithmétique simple. Exemple : 6 gains de +2 % et 4 pertes de −10 % = +12 % − 40 % = −28 % (exemple illustratif, sans effet de composition)."],
        sources=["Shefrin, H. & Statman, M. (1985). The disposition to sell winners too early and ride losers too long. Journal of Finance, 40(3), 777-790.",
                 "Odean, T. (1998). Are investors reluctant to realize their losses? Journal of Finance, 53(5), 1775-1798.",
                 "Résumé en ligne : faculty.haas.berkeley.edu/odean/papers/disposition/disposition.html"]),
    first_last_note="Commence par 01, 02, 03 puis 15, 16 pour que les post-its soient dans les mêmes mains et à la même position (la boucle). Les lignes 04-05, 07-08 et 11-12 peuvent se jouer d'un trait.",
)
