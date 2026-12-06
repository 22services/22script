"""Épisode 03 — Biais de confirmation. Lancer : python3 episodes/ep03_biais_confirmation.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *

ROOT = os.path.join(os.path.dirname(__file__), '..')

section('HOOK — 0:00 à 0:08')
line('Je pense à une règle. 2, 4, 6 la respecte.', [
 '🎬 PLAN : FACE, plan serré épaules. Tu tiens un post-it jaune où est écrit en gros « 2 – 4 – 6 », à environ 25 cm de l\'objectif.',
 '🎭 JEU : regard caméra, sourire malicieux de quelqu\'un qui pose une devinette. Tu tapotes le post-it sur « 2, 4, 6 ».',
 '🗣️ VOIX : rapide, joueuse. Tu détaches « 2… 4… 6 ».',
 '✂️ MONTAGE : son de stylo qui écrit au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 04. Texte en haut : « TROUVE LA RÈGLE 🧠 ».',
])
line('Propose-moi une suite pour la trouver.', [
 '🎬 PLAN : FACE, même prise.',
 '🎭 JEU : tu pointes l\'objectif du doigt (« toi »), sourcils levés.',
 '🗣️ VOIX : défi. 0,5 s de silence après (le spectateur réfléchit).',
 '✂️ MONTAGE : tic-tac de 0,5 s pendant le silence.',
])
line('Tu dis 8, 10, 12 ? Ça marche. 20, 22, 24 ? Ça marche aussi.', [
 '🎬 PLAN : FACE, même prise.',
 '🎭 JEU : petit hochement de tête approbateur à chaque « Ça marche », comme un prof qui valide.',
 '🗣️ VOIX : enjouée, rythme rapide. Appuie « marche » les deux fois.',
 '✂️ MONTAGE : « ✅ 8-10-12 » puis « ✅ 20-22-24 » qui apparaissent avec un « ding » chacun.',
])
line('Donc la règle, c\'est « plus 2 » ? … Non. La règle, c\'était juste : des nombres qui montent.', [
 '🎬 PLAN : FACE, même prise.',
 '🎭 JEU : sur « Non », tu secoues la tête lentement et tu retournes le post-it face cachée. Sur « des nombres qui montent », ta main dessine un escalier qui monte.',
 '🗣️ VOIX : 0,5 s de silence au niveau des « … ». « Non. » sec. La fin plus lente, presque amusée.',
 '✂️ MONTAGE : le zoom s\'arrête net sur « Non » (punch-in à 120 %) + buzzer d\'erreur. Texte : « RÈGLE = DES NOMBRES QUI MONTENT ».',
])

section('PARTIE 1 — LE QUOTIDIEN — 0:08 à 0:16')
line('Dans la vie, c\'est pareil. Tu crois qu\'un pote t\'en veut ?', [
 '🎬 PLAN : GAUCHE, serré.',
 '🎭 JEU : tu regardes ton téléphone posé sur le bureau, l\'air soupçonneux, en plissant les yeux.',
 '🗣️ VOIX : intrigante, plus basse.',
])
line('Tu remarques chaque message sans réponse… et tu oublies tous ceux où il t\'a répondu.', [
 '🎬 PLAN : GAUCHE, même prise.',
 '🎭 JEU : sur « chaque message sans réponse », tu fais défiler l\'écran du téléphone du pouce. Sur « tu oublies », tu reposes le téléphone écran contre le bureau.',
 '🗣️ VOIX : 0,3 s de pause au niveau des « … ». Appuie « oublies ».',
 '✂️ MONTAGE : son de notification iPhone sur « message ».',
])
line('✂️ Et sur Google, tu tapes « pourquoi c\'est nul », jamais « pourquoi c\'est bien ».', [
 '⚠️ LIGNE COUPABLE : si la vidéo dépasse 65 s au montage, c\'est elle qu\'on enlève en premier. Tourne-la quand même.',
 '🎬 PLAN : FACE.',
 '🎭 JEU : tu mimes de taper sur un clavier dans le vide, puis petit sourire coupable.',
 '🗣️ VOIX : complice, comme un aveu partagé.',
 '✂️ MONTAGE : barre de recherche incrustée avec la phrase qui s\'écrit (bords arrondis). Bruit de clavier.',
])

section('PARTIE 2 — LE NOM + LA PREUVE — 0:16 à 0:30')
line('Ça s\'appelle le BIAIS DE CONFIRMATION.', [
 '🎬 PLAN : FACE, serré.',
 '🎭 JEU : rupture. Tu te redresses, visage neutre et sérieux, regard fixe dans l\'objectif. Aucun geste.',
 '🗣️ VOIX : lente. 0,3 s de pause avant « BIAIS », puis tu articules.',
 '✂️ MONTAGE : carton plein écran « BIAIS DE CONFIRMATION », fond DA (noir + points #F4C430), en très gros, entièrement dans la zone sûre du 9:16. Son : « boom » grave + petit glitch.',
])
line('Ce test, c\'est le psychologue Peter Wason qui l\'a inventé en 1960.', [
 '🎬 PLAN : DROITE, large (sous IA). L\'animation IA n°1 couvre la ligne.',
 '🎭 JEU : ton de conteur. Tu désignes le post-it (retourné sur le bureau) d\'un mouvement de tête.',
 '🗣️ VOIX : appuie « 1960 ».',
 '✂️ MONTAGE : animation IA n°1 (labo de psychologie années 60 + cartes « 2 4 6 »). Son de vieux projecteur.',
])
line('Résultat : seulement une personne sur cinq a trouvé la règle du premier coup.', [
 '🎬 PLAN : DROITE, même prise (sous IA).',
 '🎭 JEU : tu lèves un doigt sur « une personne », puis la main ouverte (5 doigts) sur « sur cinq ».',
 '🗣️ VOIX : appuie « une sur cinq ».',
 '✂️ MONTAGE : animation IA n°2 (5 silhouettes, 1 seule s\'allume en #F4C430). Texte « 1 SUR 5 ».',
])
line('Les autres testaient seulement des suites qui confirmaient leur idée. Jamais une suite qui pouvait la détruire.', [
 '🎬 PLAN : FACE, serré.',
 '🎭 JEU : sur « confirmaient », hochement de tête « oui, oui ». Sur « détruire », tu froisses le vide avec ton poing.',
 '🗣️ VOIX : posée. 0,3 s de pause avant « Jamais ». Appuie fort sur « DÉTRUIRE » : c\'est la punchline du bloc.',
 '✂️ MONTAGE : mini-zoom de 105 % sur « détruire » + bruit de papier froissé.',
])

section('PARTIE 3 — LE LIEN TRADING — 0:30 à 0:50')
line('En trading, c\'est le biais le plus sournois.', [
 '🎬 PLAN : FACE, serré. Graphique bien visible derrière toi.',
 '🎭 JEU : 0,5 s de silence avant. Tu poses les deux mains à plat sur le bureau (on entend le petit bruit, c\'est voulu). Regard dur.',
 '🗣️ VOIX : grave, lente. Appuie « sournois ».',
 '✂️ MONTAGE : punch-in brutal à 115 % + « whoosh » grave. C\'est le virage de la vidéo.',
])
line('Tu es acheteur sur le Nasdaq ?', [
 '🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4 et tu regardes TON écran, pas la caméra.',
 '🎭 JEU : tu cliques sur « acheter » avec assurance, petit sourire sûr de toi.',
 '🗣️ VOIX : question rapide.',
 '✂️ MONTAGE : animation IA n°3 (position longue ouverte, flèche verte). Clic de souris.',
])
line('D\'un coup, tu ne vois plus que les tweets haussiers, les analystes optimistes et les bougies vertes.', [
 '🎬 PLAN : DROITE, même prise (sous IA).',
 '🎭 JEU : tu fais défiler ton téléphone en hochant la tête, de plus en plus satisfait.',
 '🗣️ VOIX : de plus en plus enthousiaste à chaque élément de la liste.',
 '✂️ MONTAGE : animation IA n°3 suite (bulles vertes qui s\'empilent, les bulles rouges deviennent floues). Son de « like » à chaque élément.',
])
line('Le signal qui dit que t\'as tort ? Tu l\'appelles du « bruit ».', [
 '🎬 PLAN : GAUCHE, serré.',
 '🎭 JEU : revers de la main qui chasse une mouche invisible. Guillemets avec les doigts sur « bruit ».',
 '🗣️ VOIX : nonchalante, mauvaise foi assumée.',
 '✂️ MONTAGE : son de mouche qui passe, puis petit « swipe ».',
])
line('Et tu restes en position… jusqu\'au stop.', [
 '🎬 PLAN : FACE (sous IA).',
 '🎭 JEU : regard qui se fige, puis tu fermes les yeux une seconde.',
 '🗣️ VOIX : 0,5 s de silence au niveau des « … ». « jusqu\'au stop » sec.',
 '✂️ MONTAGE : animation IA n°4 (le prix casse vers le bas et touche la ligne STOP en rouge). Alarme courte, puis 0,5 s de silence total.',
])
line('La parade : avant chaque trade, écris ce qui prouverait que t\'as tort.', [
 '🎬 PLAN : FACE, très serré (visage).',
 '🎭 JEU : index levé à côté du visage, regard droit dans l\'objectif.',
 '🗣️ VOIX : lente, chaque mot pesé. Appuie « tort ».',
 '✂️ MONTAGE : texte « ÉCRIS CE QUI PROUVERAIT QUE T\'AS TORT ».',
])
line('Si ça arrive, tu sors. Sans débat.', [
 '🎬 PLAN : FACE, même prise.',
 '🎭 JEU : sur « Sans débat », geste tranchant de la main à plat.',
 '🗣️ VOIX : « Sans débat. » net et définitif, voix qui descend.',
 '✂️ MONTAGE : bruit de marteau de juge.',
])

section('CONCLUSION + CTA — 0:50 à 0:58')
line('Alors… 2, 4, 6.', [
 '🎬 PLAN : FACE, même cadrage qu\'à la ligne 01 (c\'est la boucle).',
 '🎭 JEU : tu retournes LE MÊME post-it, à la même place qu\'au hook. Sourcils levés.',
 '🗣️ VOIX : complice, plus lente qu\'au début.',
 '✂️ MONTAGE : son de stylo (le même qu\'au début).',
])
line('T\'avais trouvé la règle ? Sois honnête, dis-le en commentaire.', [
 '🎬 PLAN : FACE, même prise.',
 '🎭 JEU : sourire franc sur « Sois honnête ». Sur « en commentaire », tu pointes du doigt vers le bas. Tu gardes le regard caméra 1 s en silence.',
 '🗣️ VOIX : vraie question, intonation qui monte. Pas de « abonne-toi ».',
 '✂️ MONTAGE : fin sèche, pour que le reel boucle sur « Je pense à une règle ». Texte à l\'écran (pas à l\'oral) : « Envoie ça au pote qui ne lit que les tweets haussiers 👇 ».',
])


def annexe():
    h('PROMPTS POUR LES ANIMATIONS IA', 1)
    p('En anglais (les générateurs vidéo comprennent mieux). Base commune à coller au début de chaque prompt :', size=10)
    p('« Vertical 9:16, pure black background with a subtle grid of glowing golden dots (#F4C430), clean flat 2.5D motion-design style, high contrast, sharp and readable, no blur, no extra text except the one specified, smooth camera push-in, 4 seconds. »', italic=True, size=10)
    table([
     ['1 — Wason 1960 (0:18)', 'A retro 1960s psychology lab with a desk and three white cards showing "2", "4", "6"; a label "1960" fades in at the top.'],
     ['2 — 1 sur 5 (0:22)', 'Five simple human silhouettes in a row, only one lights up in bright gold, the four others stay dark grey. Text "1 / 5".'],
     ['3 — Bulle de confirmation (0:32)', 'A trader icon inside a transparent bubble: green upward arrows and green chat bubbles pile up inside, while red bubbles outside become blurred and bounce off the bubble.'],
     ['4 — Le stop (0:43)', 'A candlestick chart rising, then one big red candle breaks sharply down and hits a red horizontal line labeled "STOP"; the line flashes once.'],
    ], ['Plan', 'Prompt (à ajouter après la base)'], [3.5, 14])
    p('**Conseil :** si un chiffre ressort mal à l\'image, génère l\'animation sans texte et ajoute le chiffre au montage, dans la police de la DA.', size=10)

    h('TABLEAU DE MONTAGE (récap)', 1)
    table([
     ['0:00-0:08', 'FACE + post-it', 'TROUVE LA RÈGLE · ✅ 8-10-12 · ✅ 20-22-24 · RÈGLE = NOMBRES QUI MONTENT', 'Stylo, tic-tac, ding ×2, buzzer'],
     ['0:08-0:16', 'GAUCHE → FACE', 'Sous-titres · barre Google', 'Notification, clavier'],
     ['0:16-0:18', 'Carton DA plein écran', 'BIAIS DE CONFIRMATION', 'Boom + glitch'],
     ['0:18-0:25', 'IA n°1, n°2 (DROITE)', '(aucun sous-titre sur l\'IA)', 'Projecteur'],
     ['0:25-0:30', 'FACE', 'Sous-titres', 'Papier froissé'],
     ['0:30-0:41', 'FACE → IA n°3 (DROITE) → GAUCHE', 'Sous-titres', 'Whoosh, clic, likes, mouche'],
     ['0:41-0:44', 'IA n°4', 'STOP', 'Alarme puis silence'],
     ['0:44-0:50', 'FACE', 'ÉCRIS CE QUI PROUVERAIT QUE T\'AS TORT', 'Marteau de juge'],
     ['0:50-0:58', 'FACE + post-it (boucle)', 'Envoie ça au pote qui…', 'Stylo, fin sèche'],
    ], ['Temps', 'Image', 'Texte à l\'écran', 'Son'], [2.3, 4.2, 6.5, 4.5])

    h('3 HOOKS À TESTER (même vidéo, seul le début change)', 1)
    bullet('**A — La devinette (celle du script) :** « Je pense à une règle. 2, 4, 6 la respecte. Propose-moi une suite pour la trouver. »')
    bullet('**B — Le trader :** « Dès que tu ouvres un trade, ton cerveau devient ton pire analyste. Voilà pourquoi. »')
    bullet('**C — Le test :** « 4 personnes sur 5 ratent ce test du premier coup. Toi aussi, sûrement. » (puis enchaîner sur 2-4-6)')

    h('VÉRIFICATION DES FAITS (pour répondre aux commentaires)', 1)
    bullet('**Le test 2-4-6 :** Wason, P. C. (1960), « On the failure to eliminate hypotheses in a conceptual task », Quarterly Journal of Experimental Psychology, 12, 129-140. La règle était « trois nombres en ordre croissant ». Environ 21 % des participants l\'ont trouvée à leur première annonce, d\'où « une personne sur cinq ». Les réplications donnent des taux de réussite tout aussi bas, autour de 20 %. ⚠️ Je n\'ai pas pu vérifier dans l\'article original le nombre exact de participants (souvent cité : 29).')
    bullet('**Nuance sur l\'interprétation :** Klayman & Ha (1987) ont montré que tester des exemples qui confirment son idée est souvent une bonne stratégie. Elle échoue surtout quand la vraie règle est plus large que l\'hypothèse, comme dans le 2-4-6. Le script dit donc « ils testaient seulement des suites qui confirmaient leur idée », ce qui est la description exacte du comportement observé.')
    bullet('**Pour aller plus loin (pas dans le script) :** Lord, Ross & Lepper (1979) montrent que partisans et opposants de la peine de mort jugent plus convaincante l\'étude qui va dans leur sens. ⚠️ L\'effet de « polarisation » qu\'ils décrivent est mal répliqué depuis (Guess & Coppock, 2020) : c\'est pour ça que ce n\'est pas la preuve choisie.')
    bullet('**L\'exemple Nasdaq :** situation illustrative à la 2e personne, pas une statistique.')
    bullet('**Conformité :** contenu éducatif, sans broker cité ni promesse de gain.')

    h('SOURCES', 1)
    for s in [
     'Wason, P. C. (1960). On the failure to eliminate hypotheses in a conceptual task. Quarterly Journal of Experimental Psychology, 12(3), 129-140.',
     'Klayman, J. & Ha, Y.-W. (1987). Confirmation, disconfirmation, and information in hypothesis testing. Psychological Review, 94(2), 211-228.',
     'Nickerson, R. S. (1998). Confirmation Bias: A Ubiquitous Phenomenon in Many Guises. Review of General Psychology, 2(2), 175-220.',
     'Lord, C. G., Ross, L. & Lepper, M. R. (1979). Biased assimilation and attitude polarization. Journal of Personality and Social Psychology, 37(11), 2098-2109.',
     'Guess, A. & Coppock, A. (2020). Does Counter-Attitudinal Information Cause Backlash? British Journal of Political Science, 50(4).',
    ]:
        bullet(s)


build(
    title='SCRIPT REEL — BIAIS #3 : LE BIAIS DE CONFIRMATION',
    subtitle='Série « Ton cerveau te ment » — épisode 3/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA',
    props=['1 post-it jaune avec « 2 – 4 – 6 » écrit en gros au feutre noir, le même du début à la fin : c\'est lui qui fait la boucle.',
           'Ton téléphone posé sur le bureau (lignes 05, 06 et 14).',
           'Écran derrière toi : un graphique en bougies avec une position acheteuse ouverte (capture TradingView), visible et un peu flou sur les 3 angles.'],
    out=os.path.join(ROOT, 'scripts', 'SCRIPT_REEL_BIAIS_03_BIAIS_CONFIRMATION.docx'),
    annex=annexe,
    first_last_note='Commence par 01 à 04 puis 19, 20 pour que le post-it soit dans la même main et à la même position (la boucle). Les lignes 05-06, 09-10 et 13-14 peuvent se jouer d\'un trait (annonce « ligne cinq-six »).',
)
