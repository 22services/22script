"""Épisode 04 — Erreur du parieur. Lancer : python3 episodes/ep04_erreur_parieur.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

section("HOOK — 0:00 à 0:05")
line("Roulette. Le noir est sorti 5 fois de suite.", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens un jeton de casino noir entre deux doigts, à environ 25 cm de l'objectif.",
 "🎭 JEU : regard caméra, sourire de joueur. Tu fais tourner le jeton entre tes doigts sur « 5 fois ».",
 "🗣️ VOIX : rapide, ambiance casino. Appuie « 5 fois ».",
 "✂️ MONTAGE : bruit de bille de roulette qui tourne au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « ⚫⚫⚫⚫⚫ ».",
])
line("Tu mets tout sur le rouge ?", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu poses le jeton sur le bureau d'un coup sec, comme une mise, sourcils levés.",
 "🗣️ VOIX : question qui monte. 0,5 s de silence après.",
 "✂️ MONTAGE : bruit de jeton posé sur le tapis. Texte : « ROUGE ? 🔴 ».",
])
line("Si oui, tu viens de tomber dans le piège qui a ruiné des joueurs à Monte-Carlo.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : sur « piège », tu fermes le poing. Regard sérieux à partir de « ruiné ».",
 "🗣️ VOIX : plus grave sur la fin. Appuie « ruiné ».",
 "✂️ MONTAGE : le zoom s'arrête net sur « Monte-Carlo » (punch-in à 120 %) + cloche grave résonnante.",
])

section("PARTIE 1 — LE QUOTIDIEN — 0:05 à 0:13")
line("Une pièce tombe 4 fois sur pile. Ton cerveau te souffle : « là, c'est face, obligé ».", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu lances une pièce et tu la rattrapes. Sur la citation, index sur la tempe, petite voix intérieure.",
 "🗣️ VOIX : la citation plus aiguë, sûre d'elle. Appuie « obligé ».",
 "✂️ MONTAGE : son de pièce. Texte « PILE PILE PILE PILE → ? ».",
])
line("Sauf que la pièce n'a pas de mémoire. C'est toujours 50/50.", [
 "🎬 PLAN : GAUCHE, même prise.",
 "🎭 JEU : tu tapotes la pièce contre ta tempe puis tu hausses les épaules (« elle se souvient de rien »).",
 "🗣️ VOIX : posée, évidente. Appuie « mémoire ».",
])

section("PARTIE 2 — LE NOM + LA PREUVE — 0:13 à 0:28")
line("Ça s'appelle l'ERREUR DU PARIEUR.", note_mot_cle("ERREUR DU PARIEUR"))
line("18 août 1913, casino de Monte-Carlo : le noir sort 26 fois d'affilée.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre la ligne.",
 "🎭 JEU : ton de conteur. Sur « 26 fois », tu écartes les mains lentement.",
 "🗣️ VOIX : appuie « 1913 » et « 26 fois ».",
 "✂️ MONTAGE : animation IA n°1 (roulette années 1910, compteur de noirs qui monte jusqu'à 26). Bruit de bille à chaque tick.",
])
line("À chaque tour, les joueurs misent encore plus sur le rouge. Ils y laissent des millions.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : tu empiles des jetons imaginaires, de plus en plus haut, puis tu fais « pfft » avec la main.",
 "🗣️ VOIX : accélère, monte en tension, puis retombe sur « des millions ».",
 "✂️ MONTAGE : animation IA n°2 (piles de jetons rouges qui grossissent puis disparaissent). Bruit de jetons, puis souffle.",
])
line("Pourtant à chaque tour, le noir avait exactement la même chance de sortir.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : index levé. Regard planté dans l'objectif.",
 "🗣️ VOIX : lente. Appuie fort sur « exactement la même » : c'est la punchline du bloc.",
 "✂️ MONTAGE : mini-zoom de 105 %. Texte « CHAQUE TOUR = INDÉPENDANT ».",
])

section("PARTIE 3 — LE LIEN TRADING — 0:28 à 0:50")
line("En trading, ça donne : « ça a trop monté, ça va forcément baisser ».", note_virage("forcément"))
line("Alors tu vends à découvert contre la tendance.", [
 "🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4 et tu regardes TON écran.",
 "🎭 JEU : tu cliques sur « vendre » avec un petit sourire sûr de toi.",
 "🗣️ VOIX : rapide, confiante.",
 "✂️ MONTAGE : animation IA n°3 (graphique qui monte, flèche « SHORT » rouge posée au sommet). Clic de souris.",
])
line("Et le marché continue de monter. Encore. Et encore.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : ton sourire disparaît, tu te penches vers l'écran, mâchoire serrée.",
 "🗣️ VOIX : de plus en plus tendue. Mini-pause entre « Encore » et « Et encore ».",
 "✂️ MONTAGE : animation IA n°3 suite (les bougies vertes continuent, P&L rouge qui se creuse). Ticks de compteur.",
])
line("Le marché ne te doit rien. Une série ne crée pas de « retour à l'équilibre » obligatoire.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu secoues la tête lentement. Guillemets avec les doigts sur « retour à l'équilibre ».",
 "🗣️ VOIX : posée, un peu dure. Appuie « rien ».",
])
line("Ta question doit être : « qu'est-ce que le prix fait MAINTENANT ? »", [
 "🎬 PLAN : FACE, très serré (visage).",
 "🎭 JEU : index levé à côté du visage, regard droit dans l'objectif, sans cligner des yeux.",
 "🗣️ VOIX : lente, chaque mot pesé. Appuie fort sur « MAINTENANT ».",
 "✂️ MONTAGE : texte « QU'EST-CE QUE LE PRIX FAIT MAINTENANT ? ».",
])
line("Pas : « qu'est-ce qu'il devrait faire après tout ça ».", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : revers de la main qui balaie l'idée sur le côté.",
 "🗣️ VOIX : plus légère, presque moqueuse sur « devrait ».",
 "✂️ MONTAGE : petit « swipe ».",
])

section("CONCLUSION + CTA — 0:50 à 0:58")
line("Alors… le noir est sorti 5 fois.", [
 "🎬 PLAN : FACE, même cadrage qu'à la ligne 01 (c'est la boucle).",
 "🎭 JEU : tu reprends LE MÊME jeton noir, à la même place qu'au hook. Sourcils levés.",
 "🗣️ VOIX : complice, plus lente qu'au début.",
 "✂️ MONTAGE : bruit de bille de roulette (le même qu'au début).",
])
line("Maintenant, tu mises sur quoi ? Dis-le en commentaire.", note_cta("Roulette. Le noir est sorti 5 fois de suite", "Envoie ça au pote qui short tout ce qui monte"))

build(
    title="SCRIPT REEL — BIAIS #4 : L'ERREUR DU PARIEUR",
    subtitle="Série « Ton cerveau te ment » — épisode 4/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA",
    props=["1 jeton de casino noir (ou un jeton imprimé), le même du début à la fin : c'est lui qui fait la boucle.",
           "1 pièce de monnaie (lignes 04-05).",
           "Écran derrière toi : un graphique en forte hausse (capture TradingView), visible et un peu flou sur les 3 angles."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_BIAIS_04_ERREUR_PARIEUR.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — Monte-Carlo 1913 (0:15)", "A vintage 1910s casino roulette wheel spinning, the ball lands on black again and again; a counter in the corner ticks up from 1 to \"26\"."),
         ("2 — Les mises (0:20)", "Stacks of red casino chips grow taller and taller on a red betting area, then suddenly vanish, leaving an empty table."),
         ("3 — Le short (0:30)", "A candlestick chart in a strong uptrend; a red \"SHORT\" arrow is placed near a top, then green candles keep rising far above it and a red P&L number deepens."),
        ],
        montage=[
         ("0:00-0:05", "FACE + jeton", "⚫⚫⚫⚫⚫ · ROUGE ?", "Bille, jeton, cloche grave"),
         ("0:05-0:11", "GAUCHE", "PILE PILE PILE PILE → ?", "Pièce"),
         ("0:11-0:13", "Carton DA plein écran", "ERREUR DU PARIEUR", "Boom + glitch"),
         ("0:13-0:23", "IA n°1, n°2 (DROITE)", "(aucun sous-titre sur l'IA)", "Bille, jetons, souffle"),
         ("0:23-0:28", "FACE", "CHAQUE TOUR = INDÉPENDANT", "—"),
         ("0:28-0:40", "FACE → IA n°3 (DROITE) → GAUCHE", "Sous-titres", "Whoosh, clic, ticks"),
         ("0:40-0:50", "FACE", "QU'EST-CE QUE LE PRIX FAIT MAINTENANT ?", "Swipe"),
         ("0:50-0:58", "FACE + jeton (boucle)", "Envoie ça au pote qui…", "Bille, fin sèche"),
        ],
        hooks=["**A — La roulette (celle du script) :** « Roulette. Le noir est sorti 5 fois de suite. Tu mets tout sur le rouge ? »",
               "**B — L'histoire :** « En 1913, à Monte-Carlo, des joueurs ont perdu des millions à cause d'une seule erreur de raisonnement. »",
               "**C — Le trader :** « Ça a trop monté, ça va forcément baisser » : cette phrase a vidé plus de comptes que n'importe quel krach. »"],
        facts=["**Monte-Carlo, 18 août 1913 :** le noir est sorti 26 fois de suite, et les joueurs ont misé de plus en plus sur le rouge. Les récits parlent de « millions » perdus (en francs de l'époque), sans chiffre fiable. ⚠️ Les sources ne s'accordent pas sur la probabilité (« 1 sur 67 millions » dans certains articles). Le calcul (18/37)^26 donne environ 1 chance sur 137 millions, c'est pourquoi le script ne cite aucune probabilité.",
               "**Erreur du parieur / « Monte Carlo fallacy » :** croire qu'un événement aléatoire indépendant devient plus probable parce qu'il ne s'est pas produit récemment. À la roulette, chaque tour est indépendant.",
               "**Nuance trading :** contrairement à une roulette, les rendements de marché ne sont pas parfaitement indépendants (il existe des effets de momentum et de retour à la moyenne étudiés en finance). Le script ne dit pas que « le marché est une roulette ». Il dit qu'une longue série ne crée pas de retour obligatoire, et qu'il faut juger sur ce que fait le prix maintenant."],
        sources=["Tversky, A. & Kahneman, D. (1974). Judgment under Uncertainty: Heuristics and Biases. Science, 185(4157).",
                 "The Conversation : « Wizard of odds or even Steven? The science of gambling fallacies ».",
                 "Gizmodo : « The Night the Gambler's Fallacy Lost People Millions ».",
                 "IFLScience : « At the Monte Carlo Casino on August 18, 1913… »."]),
    first_last_note="Commence par 01, 02, 03 puis 16, 17 pour que le jeton soit dans la même main et à la même position (la boucle). Les lignes 04-05, 07-08 et 11-12 peuvent se jouer d'un trait (annonce « ligne quatre-cinq »).",
)
