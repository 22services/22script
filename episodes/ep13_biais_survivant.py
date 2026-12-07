"""Épisode 13 — Biais du survivant. Lancer : python3 episodes/ep13_biais_survivant.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))
from reel_docx import *
ROOT = os.path.join(os.path.dirname(__file__), '..')

section("HOOK — 0:00 à 0:05")
line("Les avions qui rentrent de la guerre sont criblés de balles. Tu blindes où ?", [
 "🎬 PLAN : FACE, plan serré épaules. Tu tiens un petit avion en papier (avec des points rouges dessinés sur les ailes) à environ 25 cm de l'objectif.",
 "🎭 JEU : tu fais voler l'avion en papier dans le cadre, puis tu le présentes face caméra sur « Tu blindes où ? ».",
 "🗣️ VOIX : rapide, ton d'énigme. 0,3 s de silence après la question.",
 "✂️ MONTAGE : bruit d'avion à hélices au 1er frame. Zoom progressif lent (100 % → 110 %) sur les lignes 01 à 03. Texte en haut : « ✈️ TU BLINDES OÙ ? ».",
])
line("Là où il y a des trous ? Perdu.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu montres les points rouges, puis tu fais « non » du doigt sur « Perdu ».",
 "🗣️ VOIX : appuie « Perdu », sec.",
 "✂️ MONTAGE : buzzer de quiz.",
])
line("Il faut blinder là où il n'y en a pas.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu pointes une zone de l'avion sans point rouge (le moteur). Regard caméra, sérieux.",
 "🗣️ VOIX : lente. Appuie « n'y en a pas ».",
 "✂️ MONTAGE : le zoom s'arrête net (punch-in à 120 %) + cloche grave résonnante.",
])

section("PARTIE 1 — LA PREUVE — 0:05 à 0:20")
line("C'est l'idée du statisticien Abraham Wald, pendant la Seconde Guerre mondiale.", [
 "🎬 PLAN : DROITE, large (sous IA). L'animation IA n°1 couvre la ligne.",
 "🎭 JEU : ton de conteur.",
 "🗣️ VOIX : appuie « Seconde Guerre mondiale ».",
 "✂️ MONTAGE : animation IA n°1 (silhouette de bombardier vue de dessus, criblée de points rouges sur les ailes et le fuselage, rien sur les moteurs). Bruit d'avion.",
])
line("Les avions touchés au moteur… ne rentraient jamais. On ne les voyait pas.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : main qui plonge vers le bas sur « ne rentraient jamais ».",
 "🗣️ VOIX : 0,5 s de pause au niveau des « … ». Appuie « jamais ».",
 "✂️ MONTAGE : animation IA n°2 (des avions fantômes, en pointillés, touchés aux moteurs, qui disparaissent). Son de chute qui s'éloigne.",
])
line("On ne regarde que ceux qui ont survécu. Et on en tire la mauvaise conclusion.", [
 "🎬 PLAN : GAUCHE, serré.",
 "🎭 JEU : index sur la tempe, puis tu secoues la tête sur « mauvaise conclusion ».",
 "🗣️ VOIX : posée. Appuie « survécu ».",
])

section("PARTIE 2 — LE NOM — 0:20 à 0:24")
line("Ça s'appelle le BIAIS DU SURVIVANT.", note_mot_cle("SURVIVANT"))
line("✂️ C'est pour ça qu'on croit que « les vieux trucs étaient plus solides » : on ne voit que ceux qui ont tenu.", note_coupable(
 "🎬 PLAN : GAUCHE, même prise.",
 "🎭 JEU : tu tapotes un vieil objet du bureau (une vieille montre, une vieille lampe), sourire.",
 "🗣️ VOIX : amusée.",
 "✂️ MONTAGE : petit « pop »."))

section("PARTIE 3 — LE LIEN TRADING — 0:24 à 0:50")
line("En trading, ton fil d'actu, c'est l'avion qui est rentré.", note_virage("l'avion qui est rentré"))
line("Captures de gains, Lambo, « j'ai fait plus 300 % ». Tu ne vois que les survivants.", [
 "🎬 PLAN : DROITE, large (sous IA). Tu es de 3/4, tu fais défiler ton téléphone.",
 "🎭 JEU : les yeux qui s'écarquillent, sourire envieux.",
 "🗣️ VOIX : rythmée, de plus en plus rapide.",
 "✂️ MONTAGE : animation IA n°3 (un mur de captures de gains vertes et de voitures de luxe qui défilent). Notifications en rafale.",
])
line("Les comptes brûlés, eux, personne ne les poste.", [
 "🎬 PLAN : DROITE, même prise (sous IA).",
 "🎭 JEU : tu poses le téléphone, l'air sombre.",
 "🗣️ VOIX : plus lente. Appuie « personne ».",
 "✂️ MONTAGE : animation IA n°3 suite (derrière le mur, une montagne de comptes à 0 € en gris). Son grave.",
])
line("Pourtant, l'AMF a étudié près de 15 000 particuliers qui tradaient le forex et les CFD.", [
 "🎬 PLAN : FACE, serré.",
 "🎭 JEU : tu montres une feuille (le rapport imprimé) à côté de ton visage.",
 "🗣️ VOIX : appuie « l'AMF » et « 15 000 ».",
])
line("Sur quatre ans, 89 % ont perdu de l'argent.", [
 "🎬 PLAN : FACE, même prise.",
 "🎭 JEU : tu poses la feuille, regard fixe. Silence de 0,5 s avant « 89 % ».",
 "🗣️ VOIX : lente, grave. Appuie « 89 % ».",
 "✂️ MONTAGE : texte « 89 % ONT PERDU » en #F4C430 + « clang ». Mini-zoom de 105 %.",
])
line("Avant de copier quelqu'un, demande-toi : combien ont fait pareil… et ont tout perdu ?", [
 "🎬 PLAN : FACE, très serré (visage).",
 "🎭 JEU : index levé à côté du visage, regard droit dans l'objectif.",
 "🗣️ VOIX : lente, chaque mot pesé. 0,3 s de pause au niveau des « … ». Appuie « tout perdu ».",
 "✂️ MONTAGE : texte « TU NE VOIS QUE LES SURVIVANTS » en #F4C430. Bruit de marteau de juge.",
])

section("CONCLUSION + CTA — 0:50 à 0:58")
line("Alors… tu blindes où, maintenant ?", [
 "🎬 PLAN : FACE, même cadrage qu'à la ligne 01 (c'est la boucle).",
 "🎭 JEU : tu reprends LE MÊME avion en papier, à la même place qu'au hook. Tu pointes le moteur.",
 "🗣️ VOIX : complice, plus lente qu'au début.",
 "✂️ MONTAGE : bruit d'avion à hélices (le même qu'au début).",
])
line("Tu connais combien de traders qui ont tout perdu ? Réponds en commentaire.", note_cta("Les avions qui rentrent de la guerre", "Envoie ça au pote qui copie les traders d'Instagram"))

build(
    title="SCRIPT REEL — BIAIS #13 : LE BIAIS DU SURVIVANT",
    subtitle="Série « Ton cerveau te ment » — épisode 13/20 · 9:16 · durée visée 58-62 s · face cam (ta voix) + animations IA",
    props=["Un avion en papier avec des points rouges dessinés sur les ailes et le fuselage (rien sur le nez / moteur). Le même du début à la fin : c'est lui qui fait la boucle.",
           "Ton téléphone (lignes 10-11).",
           "Une feuille imprimée avec le titre de l'étude AMF (ligne 12).",
           "Un vieil objet sur le bureau (montre, lampe) pour la ligne 08.",
           "Écran derrière toi : un compte de trading à 0 €, visible et un peu flou sur les 3 angles."],
    out=os.path.join(ROOT, "scripts", "SCRIPT_REEL_BIAIS_13_SURVIVANT.docx"),
    annex=annexe_standard(
        prompts=[
         ("1 — Le bombardier (0:06)", "Top view of a WWII bomber silhouette covered with red dots on the wings and fuselage, with clean engines and cockpit."),
         ("2 — Les avions qui ne rentrent pas (0:10)", "Ghost bombers drawn in dotted lines, each with red dots only on the engines, fade away one by one into the black background."),
         ("3 — Le mur des gains (0:26)", "A wall of green profit screenshots and luxury car icons scrolls by; then the camera pulls back to reveal, behind it, a huge grey mountain of accounts showing \"0 €\"."),
        ],
        montage=[
         ("0:00-0:05", "FACE + avion en papier", "✈️ TU BLINDES OÙ ?", "Avion, buzzer, cloche grave"),
         ("0:05-0:15", "IA n°1, n°2 (DROITE)", "(aucun sous-titre sur l'IA)", "Avion, chute"),
         ("0:15-0:20", "GAUCHE", "Sous-titres", "—"),
         ("0:20-0:24", "Carton DA plein écran", "SURVIVANT", "Boom + glitch"),
         ("0:24-0:36", "FACE → IA n°3 (DROITE)", "Sous-titres", "Notifications, son grave"),
         ("0:36-0:43", "FACE + feuille AMF", "89 % ONT PERDU", "Clang"),
         ("0:43-0:50", "FACE", "TU NE VOIS QUE LES SURVIVANTS", "Marteau de juge"),
         ("0:50-0:58", "FACE + avion (boucle)", "Envoie ça au pote qui…", "Avion, fin sèche"),
        ],
        hooks=["**A — L'avion (celle du script) :** « Les avions qui rentrent de la guerre sont criblés de balles. Tu blindes où ? »",
               "**B — Le chiffre :** « 89 % des particuliers étudiés par l'AMF ont perdu de l'argent. Pourquoi tu ne vois que les autres ? »",
               "**C — Le trader :** « Les comptes brûlés, personne ne les poste. »"],
        facts=["**Abraham Wald :** statisticien du Statistical Research Group (Columbia) pendant la Seconde Guerre mondiale. Ses mémos sur la vulnérabilité des avions raisonnent sur les avions qui ne sont pas revenus. ⚠️ L'histoire est souvent simplifiée et le célèbre schéma de l'avion criblé de points rouges est une illustration moderne, pas un document d'époque. Le script raconte l'idée, pas un récit historique détaillé.",
               "**Étude AMF (octobre 2014) :** 14 799 clients particuliers, sur 4 ans (2009-2012), forex / CFD (marchés non régulés, effet de levier). 89 % ont perdu de l'argent. Perte moyenne : 10 887 € ; perte médiane : 1 843 €. À l'oral : « près de 15 000 », « sur quatre ans », « 89 % ». Limite : période et produits précis (forex/CFD avant les restrictions ESMA de 2018), pas tout le trading.",
               "**« Plus 300 % », Lambo :** exemples illustratifs de contenus vus sur les réseaux, pas des statistiques."],
        sources=["AMF (2014). Étude sur les investisseurs particuliers et le trading sur le Forex/CFD (2009-2012), communiqué d'octobre 2014, amf-france.org.",
                 "Mangel, M. & Samaniego, F. J. (1984). Abraham Wald's work on aircraft survivability. Journal of the American Statistical Association, 79(386), 259-267.",
                 "Wald, A. (1943). A method of estimating plane vulnerability based on damage of survivors. Statistical Research Group, Columbia University (réédité en 1980, CRC 432)."]),
    first_last_note="Commence par 01, 02, 03 puis 15, 16 pour que l'avion en papier soit dans la même main et à la même position (la boucle). Les lignes 04-05, 10-11 et 12-13 peuvent se jouer d'un trait.",
)
