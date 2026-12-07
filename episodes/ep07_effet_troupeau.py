"""Épisode 07 — Effet de troupeau / FOMO. Lancer : python3 episodes/ep07_effet_troupeau.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

section("HOOK — 0:00 à 0:05")
line("Deux restos côte à côte. L'un est plein, l'autre est vide.", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens deux cartes (ou deux post-its) : l'une avec plein de petits bonshommes dessinés, l'autre vide, à environ 25 cm de l'objectif.",
 "🎭 JEU : regard caméra. Tu lèves la carte « plein » sur « plein », la carte « vide » sur « vide ».",
 "🗣️ VOIX : rapide, ton de devinette.",
 "✂️ MONTAGE : brouhaha de restaurant au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « 🍽️ PLEIN vs VIDE ».",
])
line("Tu vas où ?", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu avances légèrement les deux cartes vers l'objectif, sourcils levés.",
 "🗣️ VOIX : question courte. 0,5 s de silence après.",
])
line("Au plein, évidemment. Sans même lire le menu.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu laisses tomber la carte « vide » hors champ. Petit sourire en coin sur « Sans même lire le menu ».",
 "🗣️ VOIX : ironique. Appuie « Sans même ».",
 "✂️ MONTAGE : le zoom s'arrête net sur « menu » (punch-in à 120 %) + cloche grave résonnante.",
])

section("PARTIE 1 — LE QUOTIDIEN — 0:05 à 0:11")
line("Ton cerveau a une règle simple : si tout le monde le fait, ça doit être bien.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : index sur la tempe. Sur « tout le monde », geste circulaire de la main.",
 "🗣️ VOIX : posée, explicative. Appuie « tout le monde ».",
])
line("✂️ C'est pour ça que les files d'attente attirent… encore plus de monde.", note_coupable(
 "🎬 PLAN : GAUCHE, même prise.",
 "🎭 JEU : tu mimes une file qui s'allonge avec la main.",
 "🗣️ VOIX : amusée. 0,3 s de pause au niveau des « … ».",
 "✂️ MONTAGE : petit « pop » à chaque personne qui s'ajoute (incrustation simple)."))

section("PARTIE 2 — LE NOM + LA PREUVE — 0:11 à 0:28")
line("Ça s'appelle l'EFFET DE TROUPEAU. Et sur les marchés, on l'appelle le FOMO.", note_mot_cle("EFFET DE TROUPEAU · FOMO"))
line("En 1951, le psychologue Solomon Asch montre trois lignes à des étudiants. Il faut dire laquelle a la même longueur qu'une ligne modèle.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre la ligne.",
 "🎭 JEU : ton de conteur. Tu dessines trois lignes verticales dans l'air.",
 "🗣️ VOIX : appuie « 1951 ». Débit un peu plus rapide sur la consigne.",
 "✂️ MONTAGE : animation IA n°1 (une ligne modèle + trois lignes A, B, C). Son de craie.",
])
line("C'est facile. Sauf que les autres participants sont des complices… qui donnent tous la même mauvaise réponse.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : sourire complice sur « complices ».",
 "🗣️ VOIX : 0,3 s de pause au niveau des « … ». Appuie « mauvaise ».",
 "✂️ MONTAGE : animation IA n°2 (rangée de silhouettes qui lèvent toutes la mauvaise réponse en même temps). Buzzer discret.",
])
line("Résultat : environ trois personnes sur quatre ont suivi le groupe au moins une fois. Contre ce qu'elles voyaient de leurs propres yeux.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : tu montres 3 doigts sur « trois sur quatre », puis tu pointes tes yeux sur « propres yeux ».",
 "🗣️ VOIX : lente. Appuie fort sur « leurs propres yeux » : c'est la punchline du bloc.",
 "✂️ MONTAGE : texte « 3 SUR 4 » en #F4C430 + « clang ». Mini-zoom de 105 %.",
])

section("PARTIE 3 — LE LIEN TRADING — 0:28 à 0:50")
line("En trading, le troupeau, c'est ton fil d'actu.", note_virage("fil d'actu"))
line("Une crypto fait +40 % en une journée. Tout le monde en parle.", [
 "🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4, tu fais défiler ton téléphone.",
 "🎭 JEU : les yeux qui s'écarquillent au fur et à mesure que tu scrolles.",
 "🗣️ VOIX : de plus en plus excitée. Appuie « +40 % ».",
 "✂️ MONTAGE : animation IA n°3 (bougie verte géante, notifications et fusées qui s'empilent). Notifications en rafale.",
])
line("Tu achètes… tout en haut.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : clic de souris précipité, puis tu te figes.",
 "🗣️ VOIX : 0,5 s de silence au niveau des « … ». « tout en haut » sec.",
 "✂️ MONTAGE : animation IA n°3 suite (un point « ACHAT » apparaît au sommet, puis le prix chute). Alarme courte.",
])
line("Quand ton fil d'actu en parle, ceux qui sont entrés tôt… cherchent souvent quelqu'un à qui vendre.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu te penches vers la caméra comme si tu révélais un secret.",
 "🗣️ VOIX : à mi-voix, complice. 0,3 s de pause au niveau des « … ». Appuie « à qui vendre ».",
])
line("La règle : si tu découvres une opportunité par la foule, ce n'est plus une opportunité. C'est un signal d'alerte.", [
 "🎬 PLAN : FACE, très serré (visage).",
 "🎭 JEU : index levé à côté du visage, regard droit dans l'objectif.",
 "🗣️ VOIX : lente, chaque mot pesé. Appuie « signal d'alerte ».",
 "✂️ MONTAGE : texte « TU L'APPRENDS PAR LA FOULE = ALERTE ⚠️ ». Bruit de marteau de juge.",
])

section("CONCLUSION + CTA — 0:50 à 0:58")
line("Alors… le resto plein ou le resto vide ?", [
 "🎬 PLAN : FACE, même cadrage qu'à la ligne 01 (c'est la boucle).",
 "🎭 JEU : tu reprends LES MÊMES deux cartes, à la même place qu'au hook. Sourcils levés.",
 "🗣️ VOIX : complice, plus lente qu'au début.",
 "✂️ MONTAGE : brouhaha de restaurant (le même qu'au début).",
])
line("Ton pire achat FOMO, c'était quoi ? Dis-le en commentaire.", note_cta("Deux restos côte à côte", "Envoie ça au pote qui achète tout ce qui buzze"))

build(
    title="SCRIPT REEL — BIAIS #7 : L'EFFET DE TROUPEAU (FOMO)",
    subtitle="Série « Ton cerveau te ment » — épisode 7/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA",
    props=["2 cartes ou post-its : l'un avec plein de petits bonshommes dessinés (« resto plein »), l'autre vide. Les mêmes du début à la fin : ce sont eux qui font la boucle.",
           "Ton téléphone (lignes 11-12).",
           "Écran derrière toi : un graphique avec une énorme bougie verte (capture TradingView), visible et un peu flou sur les 3 angles."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_BIAIS_07_EFFET_TROUPEAU_FOMO.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — Les lignes d'Asch (0:14)", "On the left a single reference line; on the right three lines labeled \"A\", \"B\", \"C\" of clearly different lengths, line B matches the reference."),
         ("2 — Le groupe (0:19)", "A row of seven simple silhouettes all raise a card \"A\" at the same time; one silhouette at the end hesitates, then raises \"A\" too."),
         ("3 — Le FOMO (0:31)", "A giant green candle shoots up while phone notifications and small rocket icons pile up around it; a \"BUY\" dot appears at the very top, then the price falls sharply."),
        ],
        montage=[
         ("0:00-0:05", "FACE + 2 cartes", "🍽️ PLEIN vs VIDE", "Brouhaha, cloche grave"),
         ("0:05-0:10", "GAUCHE", "Sous-titres", "Pop"),
         ("0:10-0:13", "Carton DA plein écran", "EFFET DE TROUPEAU · FOMO", "Boom + glitch"),
         ("0:13-0:22", "IA n°1, n°2 (DROITE)", "(aucun sous-titre sur l'IA)", "Craie, buzzer"),
         ("0:22-0:28", "FACE", "3 SUR 4", "Clang"),
         ("0:28-0:40", "FACE → IA n°3 (DROITE) → GAUCHE", "Sous-titres", "Whoosh, notifications, alarme"),
         ("0:40-0:50", "FACE", "TU L'APPRENDS PAR LA FOULE = ALERTE", "Marteau de juge"),
         ("0:50-0:58", "FACE + cartes (boucle)", "Envoie ça au pote qui…", "Brouhaha, fin sèche"),
        ],
        hooks=["**A — Les restos (celle du script) :** « Deux restos côte à côte. L'un est plein, l'autre est vide. Tu vas où ? »",
               "**B — L'expérience :** « Trois personnes sur quatre ont nié ce qu'elles voyaient de leurs propres yeux. Juste pour faire comme le groupe. »",
               "**C — Le trader :** « Quand ta crypto est dans toutes les stories, il est souvent déjà trop tard. »"],
        facts=["**Asch (1951) :** des étudiants (50 dans l'expérience principale) devaient comparer des longueurs de lignes, entourés de complices qui donnaient la même mauvaise réponse lors de 12 essais « critiques ». Environ 75 % (74 à 76 % selon les sources) ont suivi le groupe au moins une fois. Environ un quart n'a jamais cédé. En moyenne, environ un tiers des réponses (32 à 37 % selon les sources) suivaient le groupe. ⚠️ Une réplication britannique de 1980 (Perrin & Spencer) a trouvé beaucoup moins de conformité : l'effet dépend du contexte et de l'époque.",
               "**FOMO :** « Fear Of Missing Out ». Ce n'est pas un terme scientifique d'origine : le script l'utilise comme le nom courant de l'effet de troupeau sur les marchés.",
               "**« Ceux qui sont entrés tôt cherchent souvent à qui vendre » :** affirmation générale prudente (« souvent »), pas une statistique. La crypto à +40 % est un exemple illustratif."],
        sources=["Asch, S. E. (1951). Effects of group pressure upon the modification and distortion of judgments. In H. Guetzkow (Ed.), Groups, leadership and men.",
                 "Asch, S. E. (1956). Studies of independence and conformity. Psychological Monographs, 70(9).",
                 "Perrin, S. & Spencer, C. (1980). The Asch effect: a child of its time? Bulletin of the British Psychological Society, 32."]),
    first_last_note="Commence par 01, 02, 03 puis 15, 16 pour que les cartes soient dans les mêmes mains et à la même position (la boucle). Les lignes 04-05, 07-08 et 11-12 peuvent se jouer d'un trait (annonce « ligne quatre-cinq »).",
)
