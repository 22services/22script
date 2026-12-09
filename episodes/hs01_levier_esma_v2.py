"""Hors-série 01 — Levier ESMA ×30 vs ×400 (V2, refaite d'après les commentaires d'Elyfe sur la V1).
Lancer : python3 episodes/hs01_levier_esma_v2.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

ERREUR = "le son d'erreur « fonds insuffisants » d'une plateforme de trading (type MetaTrader : bruitage d'erreur générique ou réenregistré, pas d'extrait de marque)"

section("HOOK — 0:00 à 0:06")
line("Et si je te disais qu'en Europe, tu peux préparer un trade avec seulement 10 € de risque…", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens un post-it « 500 € » (ton capital) à environ 25 cm de l'objectif.",
 "🎭 JEU : regard caméra dès la 1re image, pas de « salut ». Tu lèves le post-it sur « 10 € », sourcils légèrement levés.",
 "🗣️ VOIX : posée, confidentielle. Appuie « seulement 10 € ». Les « … » = pas de pause : tu enchaînes avec la ligne 02.",
 "✂️ MONTAGE : pas d'image d'intro (la 1re image de la V1 est supprimée) : on ouvre direct sur ton visage. Zoom progressif lent sur les lignes 01-02 (100 % → 112 %). Sous-titres lisibles (voir DA).",
])
line("… et ne même pas pouvoir l'ouvrir ?", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu colles le post-it sur le bureau d'un coup sec sur « ouvrir ». Visage figé 1 s, regard caméra.",
 "🗣️ VOIX : appuie « même pas ». Intonation de question. 1 s de silence après.",
 "✂️ MONTAGE : le zoom S'ARRÊTE NET sur « ouvrir » (punch-in à 120 %) + " + ERREUR + ", traité avec un effet résonnant / tunnel (réverbération longue). Texte à l'écran : « ❌ ORDRE REFUSÉ ».",
])

section("PARTIE 1 — LE PROBLÈME — 0:06 à 0:17")
line("En Europe, les brokers CFD régulés limitent le levier des particuliers à ×30.", [
 "🎬 PLAN : DROITE, large (coin droit du bureau, écran visible).",
 "🎭 JEU : tu montres « 3 » puis « 0 » avec les doigts sur « ×30 ». Ton factuel.",
 "🗣️ VOIX : claire. Appuie « ×30 ».",
 "✂️ MONTAGE : image 1 incrustée (capture de l'article ESMA / AMF) avec bords arrondis, sur le fond DA ; filtre « papier journal » léger si ça rend bien, sinon normal. Zoom lent sur le logo ESMA. Whoosh à l'apparition.",
])
line("Hors de ce cadre, certains brokers proposent ×400, voire plus.", [
 "🎬 PLAN : DROITE, même prise.",
 "🎭 JEU : main qui s'ouvre vers l'extérieur sur « hors de ce cadre », sourcil levé sur « voire plus ».",
 "🗣️ VOIX : appuie « ×400 ».",
 "✂️ MONTAGE : image 2 (page d'un broker offshore) : logo et nom du broker FLOUTÉS ou supprimés (conformité). L'image ne rentre pas entière : panoramique de gauche à droite, du titre vers l'image. Bords arrondis.",
])
line("Et ça change une seule chose : la MARGE.", [
 "🎬 PLAN : DROITE, même prise.",
 "🎭 JEU : tu te tournes vers l'objectif sur « une seule chose », index levé. Silence 0,3 s avant « MARGE ».",
 "🗣️ VOIX : appuie fort « MARGE ».",
 "✂️ MONTAGE : carton plein écran « MARGE » sur le fond DA (noir + points #F4C430), très gros, ENTIÈREMENT dans la zone sûre du 9:16, avec un bruit d'impact (boom grave).",
])

section("PARTIE 2 — L'EXEMPLE CONCRET — 0:17 à 0:42")
line("Imagine : tu as 500 € sur ton compte.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre toute la partie 2 (lignes 06 à 11). Tu dis le texte face à l'écran ; ton image ne sera pas visible.",
 "🎭 JEU : même énergie que si on te voyait (ça s'entend dans la voix).",
 "🗣️ VOIX : ton de conteur, posé. Appuie « 500 € ».",
 "✂️ MONTAGE : animation IA n°1 (un compte « 500 € » apparaît). Pas de sous-titres sur l'IA. Bruit de pièce.",
])
line("Tu veux ouvrir 0,20 lot sur l'euro-dollar. Une position d'environ 20 000 €.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : —",
 "🗣️ VOIX : appuie « 20 000 € ».",
 "✂️ MONTAGE : animation IA n°1 suite (un bloc « 0,20 LOT ≈ 20 000 € » grossit à côté du compte). Whoosh.",
])
line("Ton stop est placé pour perdre 10 € maximum.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : —",
 "🗣️ VOIX : appuie « 10 € maximum ».",
 "✂️ MONTAGE : animation IA n°1 suite (une ligne rouge « STOP −10 € » se pose sous le prix). Petit clic.",
])
line("À ×30, il te faut 667 € de marge. Tu ne les as pas : refusé.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : —",
 "🗣️ VOIX : appuie « 667 € ». « refusé » sec, détaché.",
 "✂️ MONTAGE : animation IA n°2 (balance : « MARGE ×30 = 667 € » trop lourde pour le compte « 500 € », gros ❌ rouge). LE MÊME son d'erreur qu'au hook (rappel).",
])
line("À ×400 : 50 € suffisent.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : —",
 "🗣️ VOIX : plus léger. Appuie « 50 € ».",
 "✂️ MONTAGE : animation IA n°2 suite (« MARGE ×400 = 50 € », petite brique qui passe, ✅ vert). Son de validation.",
])
line("Pourtant, c'est exactement la même position. Même mouvement du marché, même gain, même perte.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : —",
 "🗣️ VOIX : rythmée, trois temps : « même mouvement / même gain / même perte ».",
 "✂️ MONTAGE : animation IA n°3 (deux graphiques identiques côte à côte « ×30 » et « ×400 », le prix bouge pareil, le même « −10 € » s'affiche des deux côtés). Trois « tic ».",
])
line("À taille égale, le levier ne change pas ton résultat. Il change juste la marge.", [
 "🎬 PLAN : FACE, très serré (visage). C'est l'ACCENT de la vidéo (demande d'Elyfe).",
 "🎭 JEU : retour face caméra après l'IA. Regard droit dans l'objectif, mains à plat sur le bureau. Aucun geste parasite.",
 "🗣️ VOIX : lente, chaque mot détaché. 0,3 s de silence avant « Il change ». Appuie « ton résultat » puis « la marge ».",
 "✂️ MONTAGE : punch-in à 115 % sur « Il change juste la marge ». Texte : « MÊME TAILLE = MÊME RÉSULTAT » puis « SEULE LA MARGE CHANGE » (« MARGE » en #F4C430). Bruit d'impact court.",
])

section("PARTIE 3 — LE DANGER DE SUREXPOSITION — 0:42 à 0:55")
line("Mais cette liberté peut devenir dangereuse.", [
 "🎬 PLAN : GAUCHE, serré (coin gauche du bureau).",
 "🎭 JEU : tu te penches légèrement vers l'objectif, visage plus sombre.",
 "🗣️ VOIX : plus grave, plus lente. Appuie « dangereuse ».",
 "✂️ MONTAGE : whoosh grave, lumière qui baisse légèrement (vignettage).",
])
line("À ×400, avec tes 500 €, tu peux ouvrir un lot entier : 100 000 € d'exposition, pour 250 € de marge.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°4 couvre les lignes 14 et 15.",
 "🎭 JEU : —",
 "🗣️ VOIX : de plus en plus rapide, comme quelqu'un qui s'emballe. Appuie « 100 000 € ».",
 "✂️ MONTAGE : animation IA n°4 (le bloc de position gonfle de « 0,20 LOT » à « 1 LOT = 100 000 € », la marge « 250 € » s'allume). Son de moteur qui monte.",
])
line("Le marché bouge de 0,25 % contre toi… et tu perds 250 €. La moitié de ton compte.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : —",
 "🗣️ VOIX : 0,5 s de pause au niveau des « … ». « La moitié de ton compte » lent et grave.",
 "✂️ MONTAGE : animation IA n°4 suite (petite bougie rouge « −0,25 % », le compte passe de 500 € à 250 €, coupé en deux). Chute + alarme.",
])

section("CONCLUSION — PROTECTION OU LIBERTÉ ? — 0:55 à 1:10")
line("C'est exactement pour éviter ça que l'Europe limite le levier.", [
 "🎬 PLAN : GAUCHE, serré (coin gauche du bureau).",
 "🎭 JEU : hochement de tête lent, ton compréhensif.",
 "🗣️ VOIX : posée. Appuie « éviter ça ».",
])
line("Mais ça freine aussi ceux qui maîtrisent leur risque.", [
 "🎬 PLAN : DROITE, large (coin droit du bureau).",
 "🎭 JEU : main qui « freine » (paume vers le bas qui descend) sur « freine ».",
 "🗣️ VOIX : appuie « maîtrisent ».",
 "✂️ MONTAGE : animation IA n°5, courte, en incrustation à bords arrondis (curseur de levier « ×1 → ×100 » qu'on règle soi-même, style contrats perpétuels crypto, SANS marque). Petit clic de curseur.",
])
line("✂️ Parce qu'avoir un gros levier, ça ne t'oblige pas à l'utiliser à fond.", note_coupable(
 "🎬 PLAN : DROITE, même prise.",
 "🎭 JEU : tu fais le geste de baisser le curseur du levier à la main, sourire en coin.",
 "🗣️ VOIX : complice.",
 "✂️ MONTAGE : animation IA n°5 suite (le curseur redescend à « ×5 »). Clic."))
line("Alors, selon toi : l'Europe doit laisser plus de liberté aux particuliers, ou ces limites sont nécessaires ? Dis-le en commentaire.", note_cta("tu peux préparer un trade avec seulement 10 € de risque", "Envoie ça au pote qui trade avec ×400"))

build(
    title="SCRIPT REEL — LEVIER ESMA ×30 VS LEVIER ×400 (V2)",
    subtitle="Hors-série · 9:16 · durée visée 65-75 s · face cam (ta voix) + animations IA · V2 refaite d'après les commentaires d'Elyfe",
    props=["Un post-it « 500 € » (ton capital). Le même au début et à la fin : c'est lui qui fait la boucle.",
           "Écran derrière toi : un graphique EUR/USD, visible et un peu flou sur les 3 angles.",
           "Pour le monteur : image 1 = capture de l'article ESMA/AMF sur la limite ×30 ; image 2 = page d'un broker offshore qui affiche ×400 (logo et nom à supprimer)."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_LEVIER_ESMA_V2.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — Le compte et la position (0:17)", "A trading account card showing \"500 €\" appears on the left; next to it a block labeled \"0.20 LOT ≈ 20,000 €\" grows; a red horizontal line labeled \"STOP −10 €\" settles under the price."),
         ("2 — La balance de marge (0:27)", "A balance scale: on one side a heavy weight \"MARGIN ×30 = 667 €\" that the \"500 €\" account cannot lift, big red cross; then a small brick \"MARGIN ×400 = 50 €\" that passes, green check."),
         ("3 — Même résultat (0:33)", "Two identical price charts side by side labeled \"×30\" and \"×400\"; the price moves exactly the same way on both and the same \"−10 €\" appears on both sides."),
         ("4 — La surexposition (0:45)", "The position block inflates from \"0.20 LOT\" to \"1 LOT = 100,000 €\", a small red candle \"−0.25%\" appears, and the account card \"500 €\" splits in half to \"250 €\"."),
         ("5 — Le curseur de levier (0:59)", "A clean generic leverage slider from \"×1\" to \"×100\" with no brand logo, a finger drags it up to the max, then slowly back down to \"×5\"."),
        ],
        montage=[
         ("0:00-0:06", "FACE + post-it (pas d'image d'intro)", "❌ ORDRE REFUSÉ", "Zoom progressif → arrêt net + son d'erreur résonnant / tunnel"),
         ("0:06-0:14", "DROITE + image 1 (ESMA) puis image 2 (panoramique)", "Sous-titres", "Whoosh"),
         ("0:14-0:17", "Carton DA plein écran", "MARGE", "Boom grave"),
         ("0:17-0:37", "IA n°1, n°2, n°3 (DROITE)", "(aucun sous-titre sur l'IA)", "Pièce, clic, son d'erreur (rappel), validation, tics"),
         ("0:37-0:42", "FACE très serré (l'accent)", "MÊME TAILLE = MÊME RÉSULTAT · SEULE LA MARGE CHANGE", "Impact court"),
         ("0:42-0:55", "GAUCHE → IA n°4 (DROITE)", "Sous-titres puis rien sur l'IA", "Whoosh grave, moteur, chute + alarme"),
         ("0:55-1:05", "GAUCHE → DROITE + IA n°5 incrustée", "Sous-titres", "Clic de curseur"),
         ("1:05-1:12", "FACE + post-it (boucle)", "Envoie ça au pote qui…", "Fin sèche"),
        ],
        hooks=["**A — Le trade refusé (celle du script) :** « Et si je te disais qu'en Europe, tu peux préparer un trade avec seulement 10 € de risque… et ne même pas pouvoir l'ouvrir ? »",
               "**B — Le chiffre :** « Même position, même risque. Mais en Europe il te faut 667 € de marge… et ailleurs, 50 €. »",
               "**C — Le débat :** « ×30 ou ×400 : l'Europe te protège… ou te bride ? »"],
        facts=["**Limite ×30 :** depuis 2018 (mesures d'intervention de l'ESMA, puis reprises par les régulateurs nationaux dont l'AMF), le levier des CFD vendus aux clients particuliers est plafonné à 30:1 sur les paires de devises majeures (EUR/USD en fait partie), 20:1 sur les autres devises, l'or et les grands indices, et moins sur le reste (crypto 2:1). Les clients classés « professionnels » ne sont pas concernés.",
               "**Calcul de marge :** 0,20 lot EUR/USD = 20 000 € de valeur nominale. Marge à ×30 = 20 000 / 30 = 666,67 € (arrondi 667 €). À ×400 = 20 000 / 400 = 50 €. 1 lot = 100 000 € ; marge à ×400 = 250 €.",
               "**Stop à 10 € :** sur 0,20 lot EUR/USD, 1 pip vaut 2 $ (≈ 1,7 à 1,9 € selon le cours) ; un risque de 10 € correspond donc à un stop d'environ 5 à 6 pips. Exemple illustratif.",
               "**Perte de 250 € :** 100 000 € × 0,25 % = 250 €, soit la moitié d'un compte de 500 €. Ordre de grandeur : un mouvement de 0,25 % sur l'EUR/USD (≈ 25 pips) est courant sur une journée. Selon le niveau de « stop out » du broker, la position peut être fermée de force avant ou autour de ce seuil.",
               "**« Même gain, même perte » :** à taille de position identique, le P&L ne dépend pas du levier ; le levier ne change que la marge immobilisée (hors frais de financement, qui dépendent aussi de la taille, pas du levier).",
               "⚠️ **Conformité :** ne citer aucun broker offshore et flouter tout logo (image 2). En France, un prestataire non autorisé n'a pas le droit de démarcher des résidents français, et l'AMF publie des listes noires. Le reel pose une question de débat, il n'incite pas à aller chez un broker non régulé."],
        sources=["ESMA (2018). Product intervention measures on CFDs and binary options to retail clients (décision de mai 2018, applicable au 1er août 2018), esma.europa.eu.",
                 "AMF : décision de mesures d'intervention sur les CFD (2019) et listes noires des sites non autorisés, amf-france.org.",
                 "Spécification standard : 1 lot forex = 100 000 unités de la devise de base."]),
    first_last_note="Commence par 01, 02 puis 19 pour que le post-it « 500 € » soit à la même place (la boucle), puis 12. Les lignes 01-02 se jouent d'un trait (annonce « ligne un-deux »).",
)
