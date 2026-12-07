"""Épisode 14 — Effet de dotation. Lancer : python3 episodes/ep14_effet_dotation.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

section("HOOK — 0:00 à 0:05")
line("Ce mug, tu me l'achètes combien ?", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens un mug simple (logo d'école ou neutre) à environ 25 cm de l'objectif.",
 "🎭 JEU : tu tends le mug vers la caméra comme un vendeur, regard caméra.",
 "🗣️ VOIX : rapide, ton de marchand.",
 "✂️ MONTAGE : son de tasse posée sur une table au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « ☕ COMBIEN ? ».",
])
line("Trois euros ? OK.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : petite moue, tu hausses les épaules.",
 "🗣️ VOIX : détachée.",
])
line("Maintenant, il est à toi. Tu me le revends combien ?", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu poses le mug « devant le spectateur » (vers la caméra), puis tu tends la main pour le reprendre sur « revends ».",
 "🗣️ VOIX : appuie « à toi » et « revends ». 0,5 s de silence après.",
 "✂️ MONTAGE : le zoom s'arrête net (punch-in à 120 %) + cloche grave résonnante.",
])

section("PARTIE 1 — LE QUOTIDIEN — 0:05 à 0:11")
line("Dès qu'un objet t'appartient, ton cerveau le trouve plus précieux.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu serres le mug contre toi sur « t'appartient ».",
 "🗣️ VOIX : posée. Appuie « plus précieux ».",
])
line("✂️ C'est pour ça que ta vieille voiture vaut « au moins » 2 000 € de plus que ce que l'acheteur propose.", note_coupable(
 "🎬 PLAN : GAUCHE, même prise.",
 "🎭 JEU : bras croisés, air vexé, comme face à un acheteur.",
 "🗣️ VOIX : amusée, outrée.",
 "✂️ MONTAGE : petit « pop »."))

section("PARTIE 2 — LE NOM + LA PREUVE — 0:11 à 0:28")
line("Ça s'appelle l'EFFET DE DOTATION.", note_mot_cle("DOTATION"))
line("En 1990, Kahneman, Knetsch et Thaler distribuent des mugs à la moitié d'une classe.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre la ligne.",
 "🎭 JEU : ton de conteur, tu montres le mug.",
 "🗣️ VOIX : appuie « 1990 » et « la moitié ».",
 "✂️ MONTAGE : animation IA n°1 (une salle de classe vue de dessus ; un mug apparaît sur une table sur deux). Son de tasses.",
])
line("Ceux qui ont un mug peuvent le vendre. Les autres peuvent l'acheter.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : une main qui « vend », l'autre qui « achète ».",
 "🗣️ VOIX : rythmée.",
 "✂️ MONTAGE : animation IA n°2 (deux colonnes « VENDEURS » / « ACHETEURS »). Whoosh.",
])
line("Résultat : les propriétaires demandent environ deux fois plus que ce que les acheteurs sont prêts à payer.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : tu montres deux doigts sur « deux fois plus ».",
 "🗣️ VOIX : lente. Appuie « deux fois plus ».",
 "✂️ MONTAGE : animation IA n°2 suite (deux étiquettes : « ≈ 7 $ » côté vendeurs, « ≈ 3 $ » côté acheteurs). Son « cha-ching ».",
])
line("Même mug. Même classe. Juste parce qu'il était à eux.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : tu lèves le mug à hauteur du visage sur « même mug ».",
 "🗣️ VOIX : appuie « à eux ».",
 "✂️ MONTAGE : texte « À MOI = ×2 » en #F4C430. Mini-zoom de 105 %.",
])

section("PARTIE 3 — LE LIEN TRADING — 0:28 à 0:50")
line("En trading, l'effet de dotation te fait tomber amoureux de TA crypto.", note_virage("amoureux"))
line("Tu l'as achetée, tu l'as étudiée, tu la défends en commentaire.", [
 "🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4, tu tapes sur ton téléphone avec passion.",
 "🎭 JEU : tu tapes vite, sourcils froncés, comme dans une dispute en ligne.",
 "🗣️ VOIX : rythmée, de plus en plus passionnée.",
 "✂️ MONTAGE : animation IA n°3 (un cœur autour d'un logo de crypto générique, des bulles de commentaires « TO THE MOON » qui s'empilent). Clavier rapide.",
])
line("Le prix chute de 60 %. Et toi : « elle est sous-évaluée ».", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : tu regardes l'écran, tu te figes, puis tu souris nerveusement.",
 "🗣️ VOIX : appuie « 60 % ». Ton faussement confiant sur la citation.",
 "✂️ MONTAGE : animation IA n°3 suite (le cœur se fissure, le prix s'effondre). Son de chute.",
])
line("Une position, ce n'est pas ta famille. Ce n'est pas ton identité.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu secoues la tête lentement.",
 "🗣️ VOIX : appuie « famille » et « identité ».",
])
line("Pose-toi une question : si tu ne l'avais pas, tu l'achèterais aujourd'hui, à ce prix ?", [
 "🎬 PLAN : FACE, très serré (visage).",
 "🎭 JEU : index levé à côté du visage, regard droit dans l'objectif.",
 "🗣️ VOIX : lente, chaque mot pesé. Appuie « aujourd'hui ».",
 "✂️ MONTAGE : texte « TU L'ACHÈTERAIS AUJOURD'HUI ? » en #F4C430. Bruit de marteau de juge.",
])

section("CONCLUSION + CTA — 0:50 à 0:58")
line("Alors… ce mug, tu me le revends combien ?", [
 "🎬 PLAN : FACE, même cadrage qu'à la ligne 01 (c'est la boucle).",
 "🎭 JEU : tu reprends LE MÊME mug, à la même place qu'au hook. Sourire.",
 "🗣️ VOIX : complice, plus lente qu'au début.",
 "✂️ MONTAGE : son de tasse (le même qu'au début).",
])
line("Quel objet tu refuses de vendre, même à un bon prix ? Dis-le en commentaire.", note_cta("Ce mug, tu me l'achètes combien", "Envoie ça au pote marié à sa crypto"))

build(
    title="SCRIPT REEL — BIAIS #14 : L'EFFET DE DOTATION",
    subtitle="Série « Ton cerveau te ment » — épisode 14/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA",
    props=["Un mug simple. Le même du début à la fin : c'est lui qui fait la boucle.",
           "Ton téléphone (lignes 12-13).",
           "Écran derrière toi : un graphique en forte baisse, visible et un peu flou sur les 3 angles."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_BIAIS_14_DOTATION.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — La classe et les mugs (0:14)", "Top view of a classroom with rows of desks; a coffee mug appears on every other desk, one after another."),
         ("2 — Vendeurs vs acheteurs (0:19)", "Two columns labeled \"SELLERS\" and \"BUYERS\"; above the sellers a price tag \"≈ $7\", above the buyers a price tag \"≈ $3\"; the sellers' tag grows bigger."),
         ("3 — Amoureux de sa crypto (0:31)", "A heart surrounds a generic coin logo while comment bubbles \"TO THE MOON\" pile up; then the price line crashes and the heart cracks in two."),
        ],
        montage=[
         ("0:00-0:05", "FACE + mug", "☕ COMBIEN ?", "Tasse, cloche grave"),
         ("0:05-0:11", "GAUCHE", "Sous-titres", "Pop"),
         ("0:11-0:13", "Carton DA plein écran", "DOTATION", "Boom + glitch"),
         ("0:13-0:24", "IA n°1, n°2 (DROITE)", "(aucun sous-titre sur l'IA)", "Tasses, whoosh, cha-ching"),
         ("0:24-0:28", "FACE + mug", "À MOI = ×2", "—"),
         ("0:28-0:44", "FACE → IA n°3 (DROITE) → GAUCHE", "Sous-titres", "Clavier, chute"),
         ("0:44-0:50", "FACE", "TU L'ACHÈTERAIS AUJOURD'HUI ?", "Marteau de juge"),
         ("0:50-0:58", "FACE + mug (boucle)", "Envoie ça au pote qui…", "Tasse, fin sèche"),
        ],
        hooks=["**A — Le mug (celle du script) :** « Ce mug, tu me l'achètes combien ? »",
               "**B — L'expérience :** « Même mug, même classe. Mais s'il est à toi, il vaut deux fois plus cher. »",
               "**C — Le trader :** « Ta crypto a pris −60 % et tu dis qu'elle est sous-évaluée ? On en parle. »"],
        facts=["**Kahneman, Knetsch & Thaler (1990), Journal of Political Economy :** des mugs (environ 6 $ en magasin) sont distribués à la moitié des étudiants d'une classe. Les prix médians de vente demandés par les propriétaires (autour de 7 $) étaient environ deux fois plus élevés que les prix médians d'achat proposés (autour de 3 $). Les valeurs exactes varient selon les sessions de l'expérience : à l'oral, uniquement « environ deux fois plus ». Les étiquettes ≈ 7 $ / ≈ 3 $ de l'animation sont des arrondis.",
               "⚠️ **Limite :** l'ampleur de l'effet dépend de la procédure (Plott & Zeiler, 2005, ont montré qu'il diminue fortement avec des consignes et un entraînement très contrôlés). Le principe reste l'un des résultats les plus cités de l'économie comportementale.",
               "**Voiture « 2 000 € de plus » et crypto « −60 % » :** exemples illustratifs à la 2e personne, pas des statistiques."],
        sources=["Kahneman, D., Knetsch, J. L. & Thaler, R. H. (1990). Experimental tests of the endowment effect and the Coase theorem. Journal of Political Economy, 98(6), 1325-1348.",
                 "Thaler, R. (1980). Toward a positive theory of consumer choice. Journal of Economic Behavior & Organization, 1(1), 39-60.",
                 "Plott, C. R. & Zeiler, K. (2005). The willingness to pay–willingness to accept gap, the « endowment effect », subject misconceptions, and experimental procedures. American Economic Review, 95(3), 530-545."]),
    first_last_note="Commence par 01, 02, 03 puis 16, 17 pour que le mug soit dans la même main et à la même position (la boucle). Les lignes 04-05, 07-08-09 et 12-13 peuvent se jouer d'un trait.",
)
