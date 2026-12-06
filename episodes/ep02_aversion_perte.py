"""Épisode 02 — Aversion à la perte. Lancer : python3 episodes/ep02_aversion_perte.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *

ROOT = os.path.join(os.path.dirname(__file__), '..')

# ================= HOOK
section('HOOK — 0:00 à 0:05')
line('Pile, tu gagnes 150 €. Face, tu perds 100 €.', [
 '🎬 PLAN : FACE, plan serré épaules. Une pièce de 2 € posée sur ton pouce, prête à être lancée, à environ 25 cm de l\'objectif.',
 '🎭 JEU : regard caméra, petit sourire de défi. Sur « Pile », tu montres la pièce. Sur « Face », tu la retournes entre tes doigts.',
 '🗣️ VOIX : rapide, ton de joueur qui propose un deal. Appuie « 150 » puis « 100 ».',
 '✂️ MONTAGE : son de pièce qui tinte au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « +150 € / –100 € ».',
])
line('Tu joues ?', [
 '🎬 PLAN : FACE, même prise.',
 '🎭 JEU : tu lances la pièce en l\'air et tu la rattrapes dans ton poing fermé, sans regarder le résultat. Regard planté dans l\'objectif.',
 '🗣️ VOIX : courte, sur un ton qui monte. 0,5 s de silence après (laisse le spectateur répondre dans sa tête).',
 '✂️ MONTAGE : « ding » sur le lancer, puis silence. Texte : « TU JOUES ? ».',
])
line('Mathématiquement, tu devrais dire oui. Pourtant, la plupart des gens refusent.', [
 '🎬 PLAN : FACE, même prise.',
 '🎭 JEU : sur « Mathématiquement », tu tapotes ta tempe. Sur « refusent », tu fais non de la tête et tu ranges la pièce dans ton poing (tu la gardes pour la fin, c\'est la boucle).',
 '🗣️ VOIX : posée. Appuie « oui », puis plus grave sur « refusent ».',
 '✂️ MONTAGE : le zoom s\'arrête net sur « refusent » (punch-in à 120 %) + cloche grave résonnante.',
])

# ================= PARTIE 1
section('PARTIE 1 — LE QUOTIDIEN — 0:05 à 0:13')
line('Perdre un billet de 20 €, ça te gâche la journée.', [
 '🎬 PLAN : GAUCHE, serré.',
 '🎭 JEU : tu fouilles ta poche de pantalon, puis visage dépité. Tu souffles par le nez.',
 '🗣️ VOIX : agacée, comme si ça venait de t\'arriver. Appuie « gâche ».',
 '✂️ MONTAGE : bruit de « womp womp » discret.',
])
line('En trouver un ? T\'as oublié le soir même.', [
 '🎬 PLAN : GAUCHE, même prise.',
 '🎭 JEU : sur « En trouver un ? », petit sourire rapide. Sur « T\'as oublié », geste de la main qui balaie l\'air derrière ton épaule (« pfff, rien »).',
 '🗣️ VOIX : léger, presque indifférent. 0,3 s de pause après « En trouver un ? ».',
])
line('✂️ Une amende de 50 € t\'énerve bien plus qu\'une prime de 50 € te fait plaisir.', [
 '⚠️ LIGNE COUPABLE : si la vidéo dépasse 65 s au montage, c\'est elle qu\'on enlève en premier. Tourne-la quand même.',
 '🎬 PLAN : FACE.',
 '🎭 JEU : sur « amende », tu serres le poing (énervé). Sur « prime », tu hausses les épaules avec un petit sourire mou.',
 '🗣️ VOIX : contraste net entre les deux moitiés de la phrase : la première énervée, la seconde molle.',
 '✂️ MONTAGE : son de sirène de police très courte sur « amende », petit « ding » faible sur « prime ».',
])

# ================= PARTIE 2
section('PARTIE 2 — LE NOM + LA PREUVE — 0:13 à 0:27')
line('Ça s\'appelle l\'AVERSION À LA PERTE.', [
 '🎬 PLAN : FACE, serré.',
 '🎭 JEU : rupture. Tu te redresses, visage neutre et sérieux, regard fixe dans l\'objectif. Aucun geste.',
 '🗣️ VOIX : lente. 0,3 s de pause avant « l\'AVERSION », puis tu articules les mots un par un.',
 '✂️ MONTAGE : carton plein écran sur « AVERSION À LA PERTE », fond DA (noir + points #F4C430), en très gros, entièrement dans la zone sûre du 9:16. Son : « boom » grave + petit glitch.',
])
line('Découverte par Kahneman et Tversky en 1979. Kahneman a eu le prix Nobel en grande partie pour ça.', [
 '🎬 PLAN : DROITE, large (sous IA). L\'animation IA n°1 couvre la ligne.',
 '🎭 JEU : ton de conteur, un peu impressionné. Sur « prix Nobel », tu lèves les sourcils et tu hoches la tête.',
 '🗣️ VOIX : appuie « 1979 » et « Nobel ».',
 '✂️ MONTAGE : animation IA n°1 (article de 1979 + médaille Nobel). Son : tampon « stamp » sur « Nobel ».',
])
line('Et en 2024, des chercheurs ont compilé plus de 600 mesures de ce biais.', [
 '🎬 PLAN : DROITE, même prise (sous IA).',
 '🎭 JEU : sur « plus de 600 », tes deux mains s\'écartent comme pour montrer une pile énorme.',
 '🗣️ VOIX : ton qui monte, suspense. Appuie « 600 ».',
 '✂️ MONTAGE : animation IA n°2 (600 points dorés qui convergent). Ticks de compteur rapides.',
])
line('Résultat : une perte fait environ DEUX FOIS plus mal qu\'un gain du même montant fait plaisir.', [
 '🎬 PLAN : FACE, serré.',
 '🎭 JEU : tu lèves deux doigts devant l\'objectif sur « DEUX FOIS ». Regard sérieux.',
 '🗣️ VOIX : 0,3 s de pause après « Résultat : ». Appuie fort sur « DEUX FOIS » : c\'est la punchline du bloc.',
 '✂️ MONTAGE : « ×2 » qui claque en #F4C430 + « clang » métallique. Mini-zoom de 105 %.',
])

# ================= PARTIE 3
section('PARTIE 3 — LE LIEN TRADING — 0:27 à 0:50')
line('En trading, ça crée l\'erreur la plus classique.', [
 '🎬 PLAN : FACE, serré. Graphique bien visible derrière toi.',
 '🎭 JEU : 0,5 s de silence avant. Tu poses les deux mains à plat sur le bureau (on entend le petit bruit, c\'est voulu). Regard dur.',
 '🗣️ VOIX : grave, lente, chaque mot détaché.',
 '✂️ MONTAGE : punch-in brutal à 115 % + « whoosh » grave. C\'est le virage de la vidéo.',
])
line('Ton trade est à plus cinquante euros ? Tu encaisses vite, avant que ça reparte.', [
 '🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4 et tu regardes TON écran, pas la caméra.',
 '🎭 JEU : sur « Tu encaisses vite », clic de souris rapide et nerveux, puis soupir de soulagement.',
 '🗣️ VOIX : rapide, stressée, puis soulagée.',
 '✂️ MONTAGE : animation IA n°3, partie verte (petite barre verte « +50 € » encaissée). Son de caisse enregistreuse court.',
])
line('Il est à moins cinquante ? Tu le gardes… en attendant qu\'il revienne.', [
 '🎬 PLAN : DROITE, même prise (sous IA).',
 '🎭 JEU : tu croises les doigts devant l\'écran, regard suppliant vers le graphique.',
 '🗣️ VOIX : lente, pleine d\'espoir. 0,5 s de pause au niveau des « … ».',
 '✂️ MONTAGE : animation IA n°3, partie rouge (barre rouge qui grossit). Bruit de tic-tac.',
])
line('Résultat : des petits gains… et des grosses pertes.', [
 '🎬 PLAN : FACE.',
 '🎭 JEU : main gauche avec un petit écart entre le pouce et l\'index (« petits gains »), puis main droite grande ouverte (« grosses pertes »).',
 '🗣️ VOIX : sèche. Appuie « grosses ».',
])
line('Tu peux avoir raison 7 fois sur 10… et perdre de l\'argent quand même.', [
 '🎬 PLAN : FACE, même prise (sous IA).',
 '🎭 JEU : tu montres 7 doigts sur « 7 fois sur 10 », puis tu baisses les mains d\'un coup.',
 '🗣️ VOIX : appuie « 7 ». 0,5 s de silence au niveau des « … », puis « perdre de l\'argent quand même » plus bas.',
 '✂️ MONTAGE : animation IA n°4 (7 ✅ à +50 € = +350 €, 3 ❌ à –150 € = –450 €, total –100 € en rouge). Petit « ding » à chaque coche, alarme sur le total.',
])
line('Une étude sur 10 000 comptes d\'investisseurs l\'a montré : on vend ses gagnants environ une fois et demie plus volontiers que ses perdants.', [
 '🎬 PLAN : GAUCHE, serré.',
 '🎭 JEU : tu te penches vers la caméra comme si tu révélais un secret. Index levé sur « une fois et demie ».',
 '🗣️ VOIX : complice, à mi-voix. Appuie « 10 000 » et « une fois et demie ».',
 '✂️ MONTAGE : texte « 10 000 COMPTES » puis « ×1,5 » en #F4C430.',
])
line('La solution : stop et objectif posés AVANT d\'entrer.', [
 '🎬 PLAN : FACE, très serré (visage).',
 '🎭 JEU : index levé à côté du visage, regard droit dans l\'objectif, sans cligner des yeux.',
 '🗣️ VOIX : lente, chaque mot pesé. Appuie fort sur « AVANT ».',
 '✂️ MONTAGE : coupe sèche. Texte : « STOP + OBJECTIF → AVANT D\'ENTRER ».',
])
line('Et pendant le trade, ton cerveau n\'a plus le droit de voter.', [
 '🎬 PLAN : FACE, même prise.',
 '🎭 JEU : petit sourire en coin, puis tu croises les bras (« c\'est fermé »).',
 '🗣️ VOIX : posée, un peu amusée. Appuie « voter ».',
 '✂️ MONTAGE : bruit de marteau de juge sur « voter ».',
])

# ================= CONCLUSION
section('CONCLUSION + CTA — 0:50 à 0:58')
line('Alors… pile, plus 150. Face, moins 100.', [
 '🎬 PLAN : FACE, même cadrage qu\'à la ligne 01 (c\'est la boucle).',
 '🎭 JEU : tu rouvres ton poing : la MÊME pièce, sur le pouce, à la même place qu\'au hook. Sourcils levés.',
 '🗣️ VOIX : complice, plus lent qu\'au début.',
 '✂️ MONTAGE : son de pièce qui tinte (le même qu\'au début).',
])
line('Maintenant, tu joues ? Dis-moi en commentaire.', [
 '🎬 PLAN : FACE, même prise.',
 '🎭 JEU : tu lances la pièce. Elle sort du cadre par le haut et tu ne la rattrapes PAS à l\'image. Sur « en commentaire », tu pointes du doigt vers le bas. Tu gardes le regard caméra 1 s en silence.',
 '🗣️ VOIX : vraie question, intonation qui monte. Pas de « abonne-toi ».',
 '✂️ MONTAGE : fin sèche pendant que la pièce est en l\'air : le reel boucle sur « Pile, tu gagnes 150 € ». Texte à l\'écran (pas à l\'oral) : « Envoie ça au pote qui coupe ses gains trop tôt 👇 ».',
])


def annexe():
    h('PROMPTS POUR LES ANIMATIONS IA', 1)
    p('En anglais (les générateurs vidéo comprennent mieux). Base commune à coller au début de chaque prompt :', size=10)
    p('« Vertical 9:16, pure black background with a subtle grid of glowing golden dots (#F4C430), clean flat 2.5D motion-design style, high contrast, sharp and readable, no blur, no extra text except the one specified, smooth camera push-in, 4 seconds. »', italic=True, size=10)
    table([
     ['1 — 1979 + Nobel (0:15)', 'An old academic paper titled "Prospect Theory" with the year "1979" slides in, then a golden medal stamps onto it. Two silhouettes of researchers appear briefly in the background.'],
     ['2 — Méta-analyse (0:20)', 'About 600 small golden dots scattered across the screen slowly converge into one bright point, a counter in the corner ticks up to "600+".'],
     ['3 — Gains vs pertes (0:28)', 'A trading P&L view: a tiny green bar "+50 €" gets cut and cashed out with a coin sound, while next to it a red bar keeps growing downward, untouched, labeled "-50 €" then "-150 €".'],
     ['4 — 7 sur 10 (0:37)', 'A vertical tally: seven green check marks each labeled "+50 €", three red crosses each labeled "-150 €", then a final big red total "-100 €" slams at the bottom.'],
     ['5 — Balance (optionnel, B-roll 0:23)', 'An old-fashioned balance scale: a small red weight "-100 €" outweighs a bigger green weight "+100 €", the scale tilts sharply toward the red side.'],
    ], ['Plan', 'Prompt (à ajouter après la base)'], [3.5, 14])
    p('**Conseil :** si un chiffre ressort mal à l\'image, génère l\'animation sans texte et ajoute le chiffre au montage, dans la police de la DA.', size=10)

    h('TABLEAU DE MONTAGE (récap)', 1)
    table([
     ['0:00-0:05', 'FACE + pièce', '+150 € / –100 € · TU JOUES ?', 'Tintement, ding, cloche grave'],
     ['0:05-0:13', 'GAUCHE → FACE', 'Sous-titres', 'Womp womp, sirène, ding faible'],
     ['0:13-0:15', 'Carton DA plein écran', 'AVERSION À LA PERTE', 'Boom + glitch'],
     ['0:15-0:22', 'IA n°1, n°2 (DROITE)', '(aucun sous-titre sur l\'IA)', 'Tampon, ticks'],
     ['0:22-0:27', 'FACE', '×2', 'Clang'],
     ['0:27-0:37', 'FACE → IA n°3 (DROITE) → FACE', 'Sous-titres', 'Whoosh, caisse, tic-tac'],
     ['0:37-0:41', 'IA n°4', '7 ✅ / 3 ❌ = –100 €', 'Ding ×7, alarme'],
     ['0:41-0:50', 'GAUCHE → FACE', '10 000 COMPTES · ×1,5 · STOP + OBJECTIF → AVANT', 'Marteau de juge'],
     ['0:50-0:58', 'FACE + pièce (boucle)', 'Envoie ça au pote qui…', 'Tintement, fin sèche'],
    ], ['Temps', 'Image', 'Texte à l\'écran', 'Son'], [2.3, 4.2, 6.5, 4.5])

    h('3 HOOKS À TESTER (même vidéo, seul le début change)', 1)
    bullet('**A — Le pari (celui du script) :** « Pile, tu gagnes 150 €. Face, tu perds 100 €. Tu joues ? »')
    bullet('**B — Le paradoxe trading :** « Tu peux gagner 7 trades sur 10… et quand même perdre de l\'argent. Voilà pourquoi. » (ouvrir directement sur l\'animation n°4)')
    bullet('**C — Le chiffre choc :** « Perdre 20 € te fait deux fois plus mal que d\'en gagner 20. Et c\'est mesuré scientifiquement. »')

    h('VÉRIFICATION DES FAITS (pour répondre aux commentaires)', 1)
    bullet('**Le pari +150 / –100 :** c\'est l\'exemple de Kahneman dans « Système 1 / Système 2 » (Thinking, Fast and Slow, 2011). L\'espérance est de +25 € par lancer, et pourtant la plupart des gens refusent. Selon Kahneman, il faut en général proposer environ 200 € de gain pour accepter de risquer 100 €. ⚠️ Pour un pari à enjeux égaux (+100 / –100), les études sont partagées : c\'est pour ça que le script utilise +150 et pas +100.')
    bullet('**Kahneman & Tversky (1979)**, « Prospect Theory », Econometrica. Kahneman a reçu le prix Nobel d\'économie en 2002 pour ses travaux sur la décision en situation d\'incertitude, dont la théorie des perspectives est le cœur (Tversky était décédé en 1996, et le Nobel n\'est pas attribué à titre posthume). D\'où la formulation « en grande partie pour ça ».')
    bullet('**« Environ deux fois » :** Brown, Imai, Vieider & Camerer (2024), Journal of Economic Literature. Leur méta-analyse porte sur 607 estimations issues de 150 articles. Coefficient moyen d\'aversion à la perte : 1,955, intervalle à 95 % de 1,82 à 2,10. ⚠️ C\'est une moyenne : l\'effet est plus faible sur de petits montants, et certains chercheurs (Gal & Rucker, 2018) contestent sa généralité. Le script dit donc « environ ».')
    bullet('**Étude des 10 000 comptes :** Odean (1998), « Are Investors Reluctant to Realize Their Losses? », Journal of Finance. Comptes d\'un courtier américain, période 1987-1993. Part des gains réalisés : 14,8 %, contre 9,8 % pour les pertes, soit environ 1,5 fois. ⚠️ Ces deux taux viennent d\'un résumé secondaire et le ratio est calculé à partir d\'eux : à revérifier dans la table I de l\'article avant de les citer précisément en commentaire. En décembre, l\'effet s\'inverse à cause des ventes à visée fiscale. Odean parle d\'« effet de disposition », la conséquence directe de l\'aversion à la perte en bourse.')
    bullet('**« 7 fois sur 10 et perdre quand même » :** exemple chiffré, pas une statistique. 7 × (+50 €) = +350 € ; 3 × (–150 €) = –450 € ; total = –100 €.')
    bullet('**Conformité :** contenu éducatif, sans broker cité ni promesse de gain.')

    h('SOURCES', 1)
    for s in [
     'Kahneman, D. & Tversky, A. (1979). Prospect Theory: An Analysis of Decision under Risk. Econometrica, 47(2), 263-291.',
     'Kahneman, D. (2011). Thinking, Fast and Slow (en français : Système 1 / Système 2), chapitre 26.',
     'Brown, A., Imai, T., Vieider, F. & Camerer, C. (2024). Meta-analysis of Empirical Estimates of Loss Aversion. Journal of Economic Literature, 62(2), 485-516. doi:10.1257/jel.20221698',
     'Gal, D. & Rucker, D. (2018). The Loss of Loss Aversion. Journal of Consumer Psychology, 28(3).',
     'Odean, T. (1998). Are Investors Reluctant to Realize Their Losses? Journal of Finance, 53(5), 1775-1798.',
     'Nobel Prize (nobelprize.org) : Daniel Kahneman, prix de la Banque de Suède en sciences économiques, 2002.',
    ]:
        bullet(s)


build(
    title='SCRIPT REEL — BIAIS #2 : L\'AVERSION À LA PERTE',
    subtitle='Série « Ton cerveau te ment » — épisode 2/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA',
    props=['1 pièce de 2 €, la même du début à la fin : c\'est elle qui fait la boucle (lancer au hook, relancer à la fin).',
           'Écran derrière toi : un graphique avec une position ouverte en rouge (capture TradingView), visible et un peu flou sur les 3 angles.',
           'Pour les lignes en DROITE : une souris à portée de main (le clic de la ligne 12 doit s\'entendre).'],
    out=os.path.join(ROOT, 'scripts', 'SCRIPT_REEL_BIAIS_02_AVERSION_PERTE.docx'),
    annex=annexe,
    first_last_note='Commence par 01, 02, 03 puis 19, 20 pour que la pièce soit dans la même main et à la même position (la boucle). Les lignes 04-05, 08-09 et 12-13 peuvent se jouer d\'un trait (annonce « ligne quatre-cinq »).',
)
