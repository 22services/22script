"""Épisode 01 — Biais des coûts irrécupérables. Lancer : python3 episodes/ep01_couts_irrecuperables.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *

ROOT = os.path.join(os.path.dirname(__file__), '..')

# ================= HOOK
section('HOOK — 0:00 à 0:04')
line('T\'as déjà fini un film nul…', [
 '🎬 PLAN : FACE, plan serré épaules. Le ticket est entre ton index et ton majeur, à environ 20 cm de l\'objectif (il est flou, ton visage est net derrière).',
 '🎭 JEU : regard dans l\'objectif, un sourcil levé, demi-sourire complice. Tu parles dès la 1re image, sans « salut » ni respiration visible.',
 '🗣️ VOIX : ton léger, comme si tu taquinais un pote. Débit rapide.',
 '✂️ MONTAGE : bruit de pop-corn ou de projecteur au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut, 2 s : « TU FAIS ÇA ? 🍿 ».',
])
line('…juste parce que t\'avais payé ta place ?', [
 '🎬 PLAN : FACE, même plan, on continue la prise.',
 '🎭 JEU : agite le ticket 2 fois, petite moue « avoue ».',
 '🗣️ VOIX : appuie « payé ». Intonation qui monte à la fin (vraie question).',
])
line('Ce réflexe-là, c\'est exactement lui qui vide les comptes de trading.', [
 '🎬 PLAN : FACE, même plan.',
 '🎭 JEU : sur « Ce réflexe-là », tu baisses le ticket hors champ d\'un geste sec et tu te penches d\'environ 10 cm vers l\'objectif. Plus de sourire : regard sérieux.',
 '🗣️ VOIX : plus grave et plus lent que les lignes 01-02. Appuie « vide ».',
 '✂️ MONTAGE : le zoom progressif s\'arrête net sur « vide les comptes » (punch-in à 120 %). Son : caisse enregistreuse qui « descend », ou cloche grave avec un effet résonnant / tunnel.',
])

# ================= PARTIE 1
section('PARTIE 1 — LE QUOTIDIEN — 0:04 à 0:11')
line('Le film est nul au bout de vingt minutes.', [
 '🎬 PLAN : FACE (sous IA). L\'image sera l\'animation IA n°1, la salle de ciné.',
 '🎭 JEU : visage blasé, tu soupires avant de parler.',
 '🗣️ VOIX : traînante, ennuyée. Appuie « nul ».',
 '✂️ MONTAGE : animation IA n°1 (ticket « 12 € » qui se consume). Son : bâillement + tic-tac d\'horloge accéléré. Pas de sous-titres sur l\'animation.',
])
line('Mais tu restes.', [
 '🎬 PLAN : GAUCHE, serré.',
 '🎭 JEU : tu croises les bras et tu t\'affaisses dans ta chaise, regard vers un écran imaginaire hors champ (droit devant toi, pas la caméra).',
 '🗣️ VOIX : courte, résignée. Petite pause de 0,3 s après.',
])
line('T\'as payé douze euros.', [
 '🎬 PLAN : GAUCHE, même prise.',
 '🎭 JEU : tu tournes juste la tête vers la caméra, haussement d\'épaules : « bah ouais, logique ».',
 '🗣️ VOIX : ironique, sur le ton de l\'évidence. Appuie « douze ».',
])
line('✂️ Au buffet à volonté, t\'as plus faim… mais tu te ressers, « pour rentabiliser ».', [
 '⚠️ LIGNE COUPABLE : si la vidéo dépasse 65 s au montage, c\'est elle qu\'on enlève en premier. Tourne-la quand même.',
 '🎬 PLAN : FACE, avec l\'animation IA n°2 (assiette qui se remplit) sur « Au buffet… t\'as plus faim ».',
 '🎭 JEU : main sur le ventre sur « t\'as plus faim », puis des guillemets avec les doigts sur « pour rentabiliser ».',
 '🗣️ VOIX : pause de 0,3 s au niveau des « … ». « Pour rentabiliser » d\'une voix un peu snob, comme si tu citais quelqu\'un.',
 '✂️ MONTAGE : « ding » sur « rentabiliser ».',
])

# ================= PARTIE 2
section('PARTIE 2 — LE NOM + LA PREUVE — 0:11 à 0:26')
line('Ça s\'appelle le biais des coûts IRRÉCUPÉRABLES.', [
 '🎬 PLAN : FACE, serré.',
 '🎭 JEU : rupture. Tu te redresses, visage neutre et sérieux, regard fixe dans l\'objectif. Aucun geste : l\'immobilité donne du poids.',
 '🗣️ VOIX : plus lente, plus posée. Petit temps de 0,3 s avant « IRRÉCUPÉRABLES », puis tu articules chaque syllabe.',
 '✂️ MONTAGE : carton plein écran sur « IRRÉCUPÉRABLES », même traitement que « MARGE » : fond DA (noir + points #F4C430), mot en très gros, entièrement dans la zone sûre du 9:16. Son : « boom » grave + petit glitch, pile sur le mot.',
])
line('En 1985, des chercheurs ont vendu des abonnements de théâtre à des prix différents.', [
 '🎬 PLAN : DROITE, large (sous IA). On voit le bureau et l\'écran. L\'animation IA n°3 couvre surtout cette ligne.',
 '🎭 JEU : ton de conteur. Sur « prix différents », tes deux mains écartées dessinent deux groupes, l\'un à gauche, l\'autre à droite.',
 '🗣️ VOIX : rythme d\'histoire, un peu plus calme. Appuie « 1985 ».',
 '✂️ MONTAGE : animation IA n°3 (billets 15 $ vs 8 $). Son : léger brouhaha de salle de théâtre.',
])
line('Ceux qui avaient payé plein pot sont venus plus souvent.', [
 '🎬 PLAN : DROITE, même prise.',
 '🎭 JEU : la main du groupe « plein pot » monte d\'un cran, comme un graphique qui grimpe.',
 '🗣️ VOIX : appuie « plus souvent ».',
])
line('Pas parce que les pièces étaient meilleures : parce qu\'ils avaient payé plus.', [
 '🎬 PLAN : GAUCHE, serré.',
 '🎭 JEU : tu te penches vers la caméra comme si tu révélais un secret. Index levé sur « payé plus », petit sourire en coin.',
 '🗣️ VOIX : à mi-voix, complice. Pause de 0,3 s au niveau des « : ». Appuie fort sur « PAYÉ PLUS » : c\'est la punchline du bloc.',
 '✂️ MONTAGE : « payé plus » en sous-titre jaune #F4C430, avec un mini-zoom de 105 %.',
])
line('Et à l\'échelle d\'un pays ? Le Concorde.', [
 '🎬 PLAN : FACE.',
 '🎭 JEU : sourcils levés sur « d\'un pays ? », 0,5 s de silence en regardant l\'objectif, puis « Le Concorde » avec un petit hochement de tête.',
 '🗣️ VOIX : la question monte, « Le Concorde » retombe, sec.',
 '✂️ MONTAGE : l\'animation IA n°4 démarre exactement sur « Concorde ». Son : réacteur qui monte en puissance.',
])
line('Budget multiplié par sept, jamais rentable…', [
 '🎬 PLAN : FACE (sous IA). L\'image est l\'animation Concorde + compteur.',
 '🎭 JEU : sur « sept », tu montres le chiffre avec la main (5 + 2 doigts) : on peut garder ce geste en fin d\'animation.',
 '🗣️ VOIX : appuie « SEPT », puis « jamais rentable » plus bas, en lâchant les épaules.',
 '✂️ MONTAGE : ticks de compteur « 170 M£ → 1 154 M£ », puis « ×7 » qui claque en #F4C430 avec un « clang » métallique.',
])
line('…mais on a continué, parce qu\'on avait « déjà trop investi ».', [
 '🎬 PLAN : FACE, retour sur toi.',
 '🎭 JEU : petit rire nerveux ou roulement d\'yeux, guillemets avec les doigts sur « déjà trop investi ».',
 '🗣️ VOIX : ironique, ralentis sur « déjà trop investi » (c\'est la phrase que le spectateur va se répéter en trading).',
])

# ================= PARTIE 3
section('PARTIE 3 — LE LIEN TRADING — 0:26 à 0:48')
line('En trading, c\'est pire.', [
 '🎬 PLAN : FACE, serré. Graphique rouge bien visible derrière toi.',
 '🎭 JEU : 0,5 s de silence avant. Tu poses les deux mains à plat sur le bureau (on entend un petit bruit, c\'est voulu). Regard dur, plus de sourire.',
 '🗣️ VOIX : grave, lente, chaque mot détaché.',
 '✂️ MONTAGE : punch-in brutal à 115 % + « whoosh » grave. C\'est le virage de la vidéo.',
])
line('Ton trade part à moins cinquante euros. Puis moins cent cinquante. Puis moins trois cents.', [
 '🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4 et tu regardes TON écran de trading, pas la caméra.',
 '🎭 JEU : à chaque palier, ton visage se crispe un peu plus : froncement → mâchoire serrée → main qui passe sur la bouche.',
 '🗣️ VOIX : accélère et monte légèrement d\'un palier à l\'autre (tension). Mini-pause entre chaque montant.',
 '✂️ MONTAGE : animation IA n°5 (bougies rouges + P&L). Un tick de compteur à chaque montant. On peut garder 1 s de ta grimace à la fin.',
])
line('Et ton cerveau te dit : « J\'ai trop perdu pour couper maintenant. »', [
 '🎬 PLAN : FACE.',
 '🎭 JEU : index tapoté sur la tempe sur « ton cerveau ». Pendant la citation, tu changes de tête : regard un peu fuyant, moue de mauvaise foi, comme un gamin qui se justifie.',
 '🗣️ VOIX : la citation avec une autre voix, plus aiguë et plus rapide, presque chuchotée : c\'est la petite voix intérieure.',
 '✂️ MONTAGE : léger effet sur la citation (réverb ou filtre « téléphone ») + mise en avant : « J\'AI TROP PERDU POUR COUPER ».',
])
line('Alors tu recules ton stop.', [
 '🎬 PLAN : GAUCHE, serré (sous IA). L\'animation IA n°6 démarre ici.',
 '🎭 JEU : main droite qui « attrape » quelque chose devant toi et le tire lentement vers le bas, comme si tu déplaçais une ligne à la souris.',
 '🗣️ VOIX : neutre, factuelle, presque désolée.',
])
line('Tu moyennes à la baisse.', [
 '🎬 PLAN : GAUCHE, même prise.',
 '🎭 JEU : tu empiles tes poings l\'un sur l\'autre, de haut en bas (on ajoute, on ajoute).',
 '🗣️ VOIX : même ton, un poil plus vite.',
])
line('Et moins trois cents devient moins mille.', [
 '🎬 PLAN : FACE, serré.',
 '🎭 JEU : regard droit dans l\'objectif, figé. Pas de geste, tu laisses le chiffre faire mal.',
 '🗣️ VOIX : sèche. Appuie « MILLE », puis silence.',
 '✂️ MONTAGE : « –1 000 € » en rouge, l\'écran tremble une fois, alarme courte / bruit d\'erreur MetaTrader, puis 0,5 s de silence total.',
])
line('Mais le marché se fiche de ton prix d\'entrée.', [
 '🎬 PLAN : DROITE, large.',
 '🎭 JEU : tu te recules au fond de ta chaise, corps détendu. Contraste voulu avec la panique d\'avant.',
 '🗣️ VOIX : calme, posée, presque douce.',
])
line('Il ne sait même pas que t\'existes.', [
 '🎬 PLAN : DROITE, même prise.',
 '🎭 JEU : petit sourire, haussement d\'épaules, paumes ouvertes vers le haut.',
 '🗣️ VOIX : légère, un peu amusée.',
])
line('Une seule question :', [
 '🎬 PLAN : FACE, très serré (visage).',
 '🎭 JEU : tu reviens vers l\'objectif, index levé à côté de ton visage.',
 '🗣️ VOIX : lente. Pause de 0,3 s après « question ».',
 '✂️ MONTAGE : coupe sèche, sans transition.',
])
line('si t\'avais pas cette position, tu l\'ouvrirais maintenant ?', [
 '🎬 PLAN : FACE, très serré, même prise.',
 '🎭 JEU : regard planté dans l\'objectif, sans cligner des yeux. Tu baisses l\'index.',
 '🗣️ VOIX : lente, chaque mot pesé. Appuie « maintenant ».',
 '✂️ MONTAGE : texte en gros : « TU L\'OUVRIRAIS MAINTENANT ? »',
])
line('Non ? … Tu coupes.', [
 '🎬 PLAN : FACE, même prise.',
 '🎭 JEU : sur « Non ? », tu secoues doucement la tête. Tiens 0,5 s de silence (compte « un » dans ta tête). Sur « Tu coupes », geste de ciseaux avec l\'index et le majeur, juste devant l\'objectif.',
 '🗣️ VOIX : « Non ? » doux, « Tu coupes. » net et définitif, voix qui descend.',
 '✂️ MONTAGE : bruit de ciseaux pile sur le geste. Texte : « NON → TU COUPES ✂️ » en #F4C430.',
])

# ================= CONCLUSION
section('CONCLUSION + CTA — 0:48 à 0:58')
line('Ton stop, c\'est ton ticket de ciné :', [
 '🎬 PLAN : FACE, même cadrage qu\'à la ligne 01 (c\'est la boucle).',
 '🎭 JEU : tu ressors LE MÊME ticket, dans la même main et à la même position qu\'au hook. Petit sourire : « tu te souviens ? ».',
 '🗣️ VOIX : chaleureuse, posée.',
 '✂️ MONTAGE : petit « whoosh » doux au moment où le ticket entre dans le cadre.',
])
line('tu le paies avant d\'entrer dans la salle. Pas après.', [
 '🎬 PLAN : FACE, même prise.',
 '🎭 JEU : sur « Pas après », tu poses le ticket à plat sur le bureau d\'un geste net (on entend le « tac »).',
 '🗣️ VOIX : appuie « AVANT ». Petit temps. « Pas après. » sec, deux mots détachés.',
 '✂️ MONTAGE : mettre un accent sur « AVANT » (sous-titre jaune + mini-zoom).',
])
line('Dis-moi en commentaire : c\'est quoi le pire trade que t\'as refusé de couper ?', [
 '🎬 PLAN : FACE.',
 '🎭 JEU : visage ouvert et curieux, sourcils levés. Sur « en commentaire », tu pointes du doigt vers le bas de l\'écran. Après la question, tu gardes le regard caméra 1 s en silence, sans dire « abonne-toi ».',
 '🗣️ VOIX : vraie curiosité, comme si tu demandais à un pote. L\'intonation monte à la fin.',
 '✂️ MONTAGE : fin sèche, sans écran de fin ni logo, pour que le reel boucle sur le hook. Texte à l\'écran (pas à l\'oral) : « Envoie ça au pote qui moyenne toujours à la baisse 👇 ».',
])


def annexe():
    # ---------------- PROMPTS
    h('PROMPTS POUR LES ANIMATIONS IA', 1)
    p('En anglais (les générateurs vidéo comprennent mieux). Base commune à coller au début de chaque prompt :', size=10)
    p('« Vertical 9:16, pure black background with a subtle grid of glowing golden dots (#F4C430), clean flat 2.5D motion-design style, high contrast, sharp and readable, no blur, no extra text except the one specified, smooth camera push-in, 4 seconds. »', italic=True, size=10)
    prompts = [
     ('1 — Ciné (0:04)', 'A lone bored viewer slumped in an empty dark cinema seat, the screen glows dull grey, a paper ticket labeled "12 €" floats above his head and slowly burns into golden ash.'),
     ('2 — Buffet (0:08)', 'A plate on a black table refills itself with food again and again while a hand weakly pushes it away, golden dots pulse in the background.'),
     ('3 — Théâtre 1985 (0:15)', 'Split screen: left a line of people holding golden tickets "$15", right a line holding grey tickets "$8"; an attendance counter above each side, the "$15" counter climbs faster. Small label "1985".'),
     ('4 — Concorde (0:21)', 'A white supersonic Concorde-style airliner silhouette takes off to the right, a cost counter climbs from "£170M" to "£1,154M", then a big golden "×7" slams onto the screen.'),
     ('5 — Trade qui chute (0:27)', 'A dark trading chart with red candlesticks falling step by step, a red P&L number ticking "-50 €", "-150 €", "-300 €", a small golden "ENTRY" line stays fixed above the price.'),
     ('6 — Stop reculé (0:35)', 'A hand grabs the red stop-loss line and drags it lower, new buy markers stack up as price keeps falling, the P&L hits "-1 000 €" in big red, the screen shakes once.'),
    ]
    table([[a, b] for a, b in prompts], ['Plan', 'Prompt (à ajouter après la base)'], [3.5, 14])
    p('**Conseil :** génère 3-4 variantes par plan et garde la plus lisible. Si un chiffre ressort mal (les IA vidéo ratent souvent le texte), génère l\'animation sans texte et ajoute le chiffre au montage (CapCut / Premiere) dans la police de la DA : ce sera plus net.', size=10)

    # ---------------- TABLEAU RECAP
    h('TABLEAU DE MONTAGE (récap)', 1)
    rows = [
     ['0:00-0:04', 'FACE gros plan + ticket', 'TU FAIS ÇA ? 🍿', 'Pop-corn, caisse descendante'],
     ['0:04-0:11', 'IA n°1 + n°2', '(aucun sous-titre sur l\'IA)', 'Bâillement, tic-tac, ding'],
     ['0:11-0:13', 'Carton DA plein écran', 'IRRÉCUPÉRABLES', 'Boom + glitch'],
     ['0:13-0:21', 'IA n°3 → GAUCHE', 'Sous-titres', 'Applaudissements discrets'],
     ['0:21-0:26', 'IA n°4', '×7', 'Réacteur, compteur, clang'],
     ['0:26-0:33', 'IA n°5 → FACE', 'Sous-titres', 'Ticks de compteur'],
     ['0:33-0:39', 'IA n°6', '–1 000 €', 'Alarme puis silence'],
     ['0:39-0:48', 'DROITE → FACE', 'TU L\'OUVRIRAIS MAINTENANT ? / NON → TU COUPES', 'Ciseaux'],
     ['0:48-0:58', 'FACE + ticket (boucle)', 'Envoie ça au pote qui…', 'Fin sèche'],
    ]
    table(rows, ['Temps', 'Image', 'Texte à l\'écran', 'Son'], [2.3, 4.2, 6.5, 4.5])

    # ---------------- HOOKS A/B
    h('3 HOOKS À TESTER (même vidéo, seul le début change)', 1)
    bullet('**A — Relatable (celui du script) :** « T\'as déjà fini un film nul juste parce que t\'avais payé ta place ? Ce réflexe, c\'est lui qui vide les comptes de trading. »')
    bullet('**B — Choc historique :** « La France et l\'Angleterre ont englouti plus d\'un milliard dans un avion jamais rentable… pour la même raison que toi tu perds en trading. » (ouvrir directement sur l\'animation Concorde)')
    bullet('**C — Question directe trading :** « Si ton trade est à –300 €, tu coupes ou tu attends qu\'il revienne ? Réfléchis bien, parce que ton cerveau te ment. »')
    p('Sur Instagram, la fonction « Trial reels » permet de montrer une version à des non-abonnés avant de la publier pour tout le monde : idéal pour départager A/B/C. Sur TikTok et YouTube Shorts, publie la version gagnante.', size=10)

    # ---------------- POURQUOI
    h('POURQUOI CE BIAIS EN PREMIER', 1)
    bullet('**Exemple du quotidien universel** (ciné, buffet, abonnement salle de sport, relation qui ne marche plus) : tout le monde s\'y reconnaît, y compris quelqu\'un qui ne trade pas. Ça élargit l\'audience au-delà des traders.')
    bullet('**Le lien trading est direct et douloureux** : garder un trade perdant, reculer son stop, moyenner à la baisse. C\'est l\'erreur que presque tout débutant a déjà faite, donc ça génère des commentaires (« je l\'ai fait sur… »).')
    bullet('**Une preuve scientifique + une histoire spectaculaire** (étude de 1985 + Concorde) : ça donne de la crédibilité au compte dès le premier épisode.')
    bullet('**Ce qui fait la portée :** selon Adam Mosseri (patron d\'Instagram), les trois signaux qui comptent le plus sont le temps de visionnage, les likes rapportés à la portée et les **envois en message privé** rapportés à la portée, ces derniers pesant un peu plus pour toucher des non-abonnés. D\'où : hook en moins de 2 s, boucle ticket début/fin (revisionnage) et texte « envoie ça au pote qui… » (partages).')

    # ---------------- FACT CHECK
    h('VÉRIFICATION DES FAITS (pour répondre aux commentaires)', 1)
    bullet('**Étude du théâtre :** Arkes & Blumer (1985), « The Psychology of Sunk Cost », Organizational Behavior and Human Decision Processes. Abonnements au théâtre de l\'Ohio University (saison 1982-83) vendus à 15 $, 13 $ ou 8 $, attribués au hasard. Le groupe plein tarif est venu à environ 4,1 pièces contre environ 3,3 pour les groupes avec réduction, sur les 6 premiers mois. ⚠️ L\'effet disparaît sur la deuxième moitié de la saison, et l\'échantillon est petit (60 personnes). C\'est pour ça que le script dit « sont venus plus souvent » et pas « deux fois plus ».')
    bullet('**Concorde :** au Parlement britannique (Hansard), le coût de développement était estimé à 150-170 M£ à la signature (1962) et à 1 154 M£ en 1976 (Royaume-Uni et France cumulés), soit environ ×7. ⚠️ Le chiffre de 1976 est en prix courants : environ un tiers de la hausse vient de l\'inflation. « Budget multiplié par 7 » est exact, mais si quelqu\'un pinaille, la réponse est « en prix courants ». Le terme « Concorde fallacy » vient de Dawkins & Carlisle (Nature, 1976).')
    bullet('**Lien trading (pour un futur épisode ou une réponse en commentaire) :** Odean (1998, Journal of Finance), sur 10 000 comptes de courtage : les particuliers vendent plus volontiers leurs positions gagnantes que leurs positions perdantes (environ 14,8 % des gains réalisés contre 9,8 % des pertes, soit environ 1,5 fois plus). C\'est l\'« effet de disposition », cousin direct de ce biais. Bon sujet pour l\'épisode « aversion à la perte ».')
    bullet('**Les chiffres du trade (–50 → –1 000 €) sont un exemple illustratif**, pas une statistique : c\'est formulé à la 2e personne (« ton trade »), donc aucune promesse ni aucun chiffre trompeur.')
    bullet('**Conformité :** en France, la loi « influenceurs » du 9 juin 2023 encadre fortement la promotion de produits financiers. Tant que tu restes sur de l\'éducation (sans lien affilié vers un broker, sans promesse de gains), tu es tranquille. Avant toute promo de broker ou de prop firm, vérifie le cadre de l\'AMF.')

    # ---------------- SERIE
    h('LA SÉRIE : 20 BIAIS (exemple du quotidien → lien trading)', 1)
    serie = [
     ['1', 'Coûts irrécupérables', 'Finir un film nul payé', 'Garder un trade perdant, moyenner à la baisse'],
     ['2', 'Aversion à la perte', 'Pile ou face : +100 € / –100 €, tu refuses', 'Couper ses gains trop tôt, laisser courir ses pertes'],
     ['3', 'Biais de confirmation', 'Ne lire que les avis qui confirment ton achat', 'Ne voir que les signaux qui valident ton biais long'],
     ['4', 'Erreur du parieur', '« 5 rouges d\'affilée, le noir va tomber »', '« Ça a trop monté, ça doit baisser » → short à contre-tendance'],
     ['5', 'Excès de confiance', 'La majorité se croit meilleur conducteur que la moyenne', 'Augmenter la taille de position après 3 trades gagnants'],
     ['6', 'Ancrage', 'Le prix barré qui rend le soldé « pas cher »', 'Attendre que le prix revienne à ton entrée / à l\'ATH'],
     ['7', 'Effet de troupeau / FOMO', 'La file devant un resto = il doit être bon', 'Acheter la bougie verte après le tweet viral'],
     ['8', 'Biais de récence', 'Peur de l\'avion juste après un crash médiatisé', 'Changer de stratégie après 2 pertes'],
     ['9', 'Biais rétrospectif', '« Je savais qu\'ils allaient rompre »', '« C\'était évident que ça allait dumper » → fausse confiance'],
     ['10', 'Illusion de contrôle', 'Souffler sur les dés', 'Surtrader en croyant « sentir » le marché'],
     ['11', 'Effet de disposition', 'Revendre vite ce qui a pris de la valeur', 'Encaisser +20 €, laisser filer –200 €'],
     ['12', 'Compte mental / argent du casino', 'Dépenser un bonus plus facilement que ton salaire', 'Risquer plus « avec les gains » du mois'],
     ['13', 'Biais du survivant', 'Les dropouts milliardaires', 'Les captures de gains sur les réseaux, jamais les comptes cramés'],
     ['14', 'Effet de dotation', 'Ta voiture vaut « plus » parce que c\'est la tienne', 'Tomber amoureux de « sa » crypto'],
     ['15', 'Biais de statu quo', 'Garder le même forfait mobile cher', 'Ne jamais revoir un setup qui ne marche plus'],
     ['16', 'Biais de disponibilité', 'Surestimer les requins vs les cocotiers', 'Juger un setup sur le dernier trade mémorable'],
     ['17', 'Biais d\'autocomplaisance', 'Réussite = mon talent, échec = la faute du prof', 'Gain = skill, perte = « manipulation des market makers »'],
     ['18', 'Biais du résultat', 'Conduire bourré et rentrer sans accident ≠ bonne décision', 'Un trade sans stop qui finit gagnant ≠ bon trade'],
     ['19', 'Main chaude', '« Il a marqué 3 fois, passe-lui la balle »', 'Surexposition pendant une série gagnante'],
     ['20', 'Biais d\'optimisme', '« Le divorce, ça arrive aux autres »', '« Le margin call, ça n\'arrive qu\'aux autres »'],
    ]
    table(serie, ['#', 'Biais', 'Exemple du quotidien (hook)', 'Lien trading (chute)'], [0.8, 3.6, 6.2, 6.9])
    p('⚠️ Effet Dunning-Kruger volontairement exclu : son interprétation populaire est très contestée par les chercheurs, ce qui pose un risque de crédibilité dans les commentaires. Pour l\'épisode 5, l\'exemple des conducteurs vient de Svenson (1981) : 93 % des étudiants américains interrogés se jugeaient meilleurs conducteurs que la médiane (à revérifier au moment d\'écrire ce script).', size=9.5, italic=True)

    # ---------------- SOURCES
    h('SOURCES', 1)
    for s in [
     'Arkes, H. & Blumer, C. (1985). The Psychology of Sunk Cost. Organizational Behavior and Human Decision Processes, 35(1). PDF : cognition.aau.at/bg/BA/Arkes & Blumer 1985.pdf',
     'Arkes, H. & Ayton, P. (1999). The Sunk Cost and Concorde Effects: Are Humans Less Rational Than Lower Animals? Psychological Bulletin, 125(5).',
     'Hansard (UK Parliament) : HC Deb 29 May 1970 vol 801 c642W ; HC Deb 30 March 1976 vol 908 c428W (coûts de développement du Concorde).',
     'San José State University, Thayer Watkins : « The Economic History of the Concorde » (répartition inflation / erreurs d\'estimation / tâches supplémentaires).',
     'Odean, T. (1998). Are Investors Reluctant to Realize Their Losses? Journal of Finance, 53(5), 1775-1798.',
     'Instagram (about.instagram.com) : « Instagram Ranking Explained » ; Social Media Today, 2025 : signaux de classement selon Adam Mosseri.',
    ]:
        bullet(s)


build(
    title='SCRIPT REEL — BIAIS #1 : LES COÛTS IRRÉCUPÉRABLES',
    subtitle='Série « Ton cerveau te ment » — épisode 1/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA',
    props=['1 vrai ticket de ciné (ou un ticket imprimé « 12 € »). Le même du début à la fin, c\'est lui qui fait la boucle.',
           'Écran derrière toi : un graphique en bougies ROUGE qui descend (capture TradingView en plein écran), visible et un peu flou sur les 3 angles.'],
    out=os.path.join(ROOT, 'scripts', 'SCRIPT_REEL_BIAIS_01_COUTS_IRRECUPERABLES.docx'),
    annex=annexe,
    first_last_note='Commence par 01, 02, 03 puis 26, 27, 28 pour avoir le ticket dans la même main et la même position (la boucle). Les lignes 05-06, 09-10 et 21-22 peuvent se jouer d\'un trait (annonce « ligne cinq-six »).',
)
