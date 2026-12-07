"""Épisode 12 — Compte mental / effet « argent du casino ». Lancer : python3 episodes/ep12_argent_casino.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

section("HOOK — 0:00 à 0:05")
line("Tu trouves 50 € par terre. Tu en fais quoi ?", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens un billet de 50 € (vrai ou factice) à environ 25 cm de l'objectif.",
 "🎭 JEU : tu ramasses le billet depuis le bas du cadre sur « par terre », regard caméra.",
 "🗣️ VOIX : rapide, ton de devinette. 0,3 s de silence après la question.",
 "✂️ MONTAGE : son de billet froissé au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « 💶 50 € TROUVÉS ».",
])
line("Resto, fringues, un truc sympa. Facile.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu agites le billet, sourire insouciant.",
 "🗣️ VOIX : légère, rapide.",
])
line("Mais 50 € de ton salaire… là, tu réfléchis.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu replies le billet lentement, sourcils froncés sur « tu réfléchis ».",
 "🗣️ VOIX : 0,5 s de pause au niveau des « … ». Appuie « salaire ».",
 "✂️ MONTAGE : le zoom s'arrête net (punch-in à 120 %) + cloche grave résonnante.",
])

section("PARTIE 1 — LE QUOTIDIEN — 0:05 à 0:12")
line("Pourtant, un euro, c'est un euro. Mais ton cerveau range l'argent dans des tiroirs.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu ouvres et fermes des tiroirs imaginaires devant toi.",
 "🗣️ VOIX : posée. Appuie « un euro, c'est un euro » et « tiroirs ».",
])
line("✂️ La prime, le remboursement d'impôts, le cadeau d'anniversaire : c'est de l'argent « bonus ».", note_coupable(
 "🎬 PLAN : GAUCHE, même prise.",
 "🎭 JEU : tu comptes sur tes doigts, puis guillemets avec les doigts sur « bonus ».",
 "🗣️ VOIX : rythmée.",
 "✂️ MONTAGE : trois « ding » de caisse enregistreuse."))

section("PARTIE 2 — LE NOM + LA PREUVE — 0:12 à 0:30")
line("Ça s'appelle le COMPTE MENTAL. Et sa version la plus dangereuse : l'effet ARGENT DU CASINO.", note_mot_cle("ARGENT DU CASINO"))
line("En 1990, Richard Thaler, futur prix Nobel, et Eric Johnson font parier des étudiants avec de l'argent réel.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre la ligne.",
 "🎭 JEU : ton de conteur, tu poses des jetons imaginaires sur le bureau.",
 "🗣️ VOIX : appuie « prix Nobel » et « argent réel ».",
 "✂️ MONTAGE : animation IA n°1 (une table de jeu, des jetons, « 1990 »). Bruit de jetons.",
])
line("Ceux qui venaient de gagner prenaient plus de risques ensuite.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : tu pousses une grosse pile de jetons vers l'avant.",
 "🗣️ VOIX : appuie « plus de risques ».",
 "✂️ MONTAGE : animation IA n°2 (une pile de jetons « GAINS » poussée entièrement au centre de la table). Son de jetons qui glissent.",
])
line("Comme si cet argent n'était pas vraiment le leur.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : tu hausses les épaules, mains ouvertes, sur « pas vraiment le leur ».",
 "🗣️ VOIX : lente. Appuie « pas vraiment ».",
 "✂️ MONTAGE : texte « « C'EST PAS MON ARGENT » 🎰 » en #F4C430. Mini-zoom de 105 %.",
])

section("PARTIE 3 — LE LIEN TRADING — 0:30 à 0:50")
line("En trading, cette phrase devrait te faire peur : « je joue avec mes gains ».", note_virage("mes gains"))
line("Bon mois, compte en plus 30 %. Alors tu doubles ta taille de position.", [
 "🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4 face à l'écran.",
 "🎭 JEU : tu te frottes les mains, puis tu montes le curseur de taille.",
 "🗣️ VOIX : excitée. Appuie « doubles ».",
 "✂️ MONTAGE : animation IA n°3 (une courbe de capital qui monte, puis un curseur « TAILLE » poussé à fond). Son de moteur qui accélère.",
])
line("Un seul mauvais trade… et le mois entier s'envole.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : tu te figes, puis tu souffles comme sur une bougie.",
 "🗣️ VOIX : 0,5 s de pause au niveau des « … ». Appuie « s'envole ».",
 "✂️ MONTAGE : animation IA n°3 suite (la courbe retombe d'un coup sous son point de départ). Chute + alarme.",
])
line("Tes gains, c'est TON argent. Pas celui du casino.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : tu tapes deux fois du doigt sur ta poitrine sur « TON ».",
 "🗣️ VOIX : appuie fort « TON ».",
])
line("Garde le même risque par trade. Que tu sois en gain ou en perte.", [
 "🎬 PLAN : FACE, très serré (visage).",
 "🎭 JEU : index levé à côté du visage, regard droit dans l'objectif.",
 "🗣️ VOIX : lente, chaque mot pesé. Appuie « même risque ».",
 "✂️ MONTAGE : texte « MÊME RISQUE · TOUJOURS » en #F4C430. Bruit de marteau de juge.",
])

section("CONCLUSION + CTA — 0:50 à 0:58")
line("Alors… ces 50 €, tu les dépenses comment ?", [
 "🎬 PLAN : FACE, même cadrage qu'à la ligne 01 (c'est la boucle).",
 "🎭 JEU : tu ressors LE MÊME billet, à la même place qu'au hook. Sourire.",
 "🗣️ VOIX : complice, plus lente qu'au début.",
 "✂️ MONTAGE : son de billet froissé (le même qu'au début).",
])
line("Tu ferais quoi avec 50 € trouvés ? Dis-le en commentaire.", note_cta("Tu trouves 50 € par terre", "Envoie ça au pote qui « joue avec ses gains »"))

build(
    title="SCRIPT REEL — BIAIS #12 : LE COMPTE MENTAL (ARGENT DU CASINO)",
    subtitle="Série « Ton cerveau te ment » — épisode 12/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA",
    props=["Un billet de 50 € (vrai ou factice bien marqué « factice »). Le même du début à la fin : c'est lui qui fait la boucle.",
           "Écran derrière toi : une courbe de capital qui monte, visible et un peu floue sur les 3 angles."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_BIAIS_12_ARGENT_CASINO.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — La table de jeu (0:15)", "A casino-style table seen from above with neat piles of chips; the year \"1990\" appears briefly at the top."),
         ("2 — Pousser les gains (0:19)", "A pile of chips labeled \"WINNINGS\" is pushed entirely to the center of the table in one move, while a smaller pile labeled \"MY MONEY\" stays carefully aside."),
         ("3 — Doubler la taille (0:32)", "An equity curve rises, a slider labeled \"POSITION SIZE\" is pushed to the max, then the curve drops in one candle below its starting point."),
        ],
        montage=[
         ("0:00-0:05", "FACE + billet", "💶 50 € TROUVÉS", "Billet, cloche grave"),
         ("0:05-0:11", "GAUCHE", "Sous-titres", "Caisse enregistreuse"),
         ("0:11-0:15", "Carton DA plein écran", "ARGENT DU CASINO", "Boom + glitch"),
         ("0:15-0:24", "IA n°1, n°2 (DROITE)", "(aucun sous-titre sur l'IA)", "Jetons"),
         ("0:24-0:29", "FACE", "« C'EST PAS MON ARGENT » 🎰", "—"),
         ("0:29-0:45", "FACE → IA n°3 (DROITE) → GAUCHE", "Sous-titres", "Moteur, chute, alarme"),
         ("0:45-0:50", "FACE", "MÊME RISQUE · TOUJOURS", "Marteau de juge"),
         ("0:50-0:58", "FACE + billet (boucle)", "Envoie ça au pote qui…", "Billet, fin sèche"),
        ],
        hooks=["**A — Le billet (celle du script) :** « Tu trouves 50 € par terre. Tu en fais quoi ? »",
               "**B — Le Nobel :** « Un prix Nobel a prouvé que tu ne dépenses pas tous tes euros de la même façon. »",
               "**C — Le trader :** « « Je joue avec mes gains. » C'est exactement comme ça qu'on rend un bon mois. »"],
        facts=["**Compte mental :** concept de Richard Thaler (prix Nobel d'économie 2017), notamment Thaler (1985, Marketing Science ; 1999, Journal of Behavioral Decision Making).",
               "**Thaler & Johnson (1990), Management Science :** expériences avec de l'argent réel (étudiants). Après un gain préalable, les participants étaient plus enclins à prendre un risque (« house money effect ») ; après une perte, ils l'étaient moins, sauf si le pari offrait une chance de revenir à zéro (« break-even effect »). Formulation orale qualitative, sans chiffres.",
               "⚠️ **Limite :** des travaux plus récents (par ex. Journal of Risk and Uncertainty, 2023) trouvent l'effet « argent du casino » beaucoup moins universel : il semble dépendre du type de pari et du nombre de tours joués.",
               "**+30 % et « doubler la taille » :** exemple illustratif à la 2e personne, pas une statistique ni une promesse de gain."],
        sources=["Thaler, R. H. & Johnson, E. J. (1990). Gambling with the house money and trying to break even: The effects of prior outcomes on risky choice. Management Science, 36(6), 643-660.",
                 "Thaler, R. H. (1999). Mental accounting matters. Journal of Behavioral Decision Making, 12(3), 183-206.",
                 "Journal of Risk and Uncertainty (2023), article sur l'effet « house money » vs gains exceptionnels, DOI 10.1007/s11166-023-09411-5."]),
    first_last_note="Commence par 01, 02, 03 puis 15, 16 pour que le billet soit dans la même main et à la même position (la boucle). Les lignes 04-05, 07-08 et 11-12 peuvent se jouer d'un trait.",
)
