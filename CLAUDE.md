# 22script — scripts de reels IA & Trading

Chaîne IA & Trading (Instagram / TikTok / YouTube Shorts) tenue par l'utilisateur et son associé. Objectif : des reels **viraux** pour faire du reach, pas une vitrine. L'utilisateur tourne en **face cam avec sa propre voix** (jamais de voix off IA) ; des animations IA sont insérées dans le même reel. **Le monteur, c'est Claude.**

Langue de travail : français, tutoiement, ton direct.

## Règle n°1 : TOUS les scripts suivent ce format (validé par l'utilisateur)

Livrable = un `.docx` (ouvert ensuite dans Google Docs) généré avec `tools/reel_docx.py`. Ne pas écrire le .docx à la main.

1. **1 réplique = 1 ligne surlignée = 1 plan = 1 commentaire Word en marge**, numérotée 01, 02… Lignes courtes (une phrase ou un bout de phrase par plan).
2. Chaque commentaire suit cet ordre :
   - `🎬 PLAN : FACE|GAUCHE|DROITE, cadrage…` → **l'angle est obligatoire et en premier** (le générateur s'en sert pour la feuille de tournage).
   - `🎭 JEU :` regard, expression, geste précis **et sur quel mot**, posture.
   - `🗣️ VOIX :` ton, débit, pauses chiffrées en secondes, mot à appuyer.
   - `✂️ MONTAGE :` zooms (progressif / punch-in en %), bruitages, texte à l'écran, n° d'animation IA. Préciser « (sous IA) » dans PLAN quand l'image est une animation.
3. **En-tête automatique** : comment lire le script, checklist de préparation (accessoires de l'épisode à fournir via `props`), explication du tournage dans le désordre.
4. **Feuille de tournage automatique** : un bloc par angle (FACE → GAUCHE → DROITE), 1 bloc = 1 fichier (`FACE.mp4`…). Protocole du **clap vocal** avant chaque prise : « Ligne N, prise P » + clap des mains → 2 s de silence → la ligne → 1 s d'expression tenue. « garde » après une bonne prise, sinon on prend la dernière.
5. **Annexes pour le monteur** (page séparée) : prompts d'animation IA, tableau de montage, 3 hooks A/B, vérification des faits, sources.

Nouvel épisode : copier `episodes/ep01_couts_irrecuperables.py` → `episodes/epNN_<slug>.py`, réécrire les `section()` / `line()` / `annexe()`, lancer `python3 episodes/epNN_<slug>.py`. Sortie dans `scripts/`.

## Structure narrative d'un reel (≈ 60 s, ≈ 200 mots dits)

HOOK (0-4 s, on parle dès la 1re image, pas de « salut ») → exemple du quotidien → le nom du biais en carton plein écran + une preuve (étude / histoire) → lien trading (la chute) → CTA avec une question facile en commentaire + texte à l'écran « envoie ça au pote qui… ». La fin revient sur l'accessoire ou l'image du hook pour que le reel boucle. Une ligne marquée ✂️ qu'on peut couper si on dépasse 65 s.

Pourquoi : selon Adam Mosseri, les signaux qui comptent le plus sur Instagram sont le temps de visionnage, les likes rapportés à la portée et les envois en DM rapportés à la portée.

## DA (direction artistique) — identique sur toute la série

- Décor : bureau éclairé en lumière jaune, écrans allumés, fond noir, 3 angles (FACE = poitrine, hauteur des yeux ; GAUCHE = 3/4 serré ; DROITE = 3/4 large avec bureau et écran).
- Animations IA : **fond noir + points en arrière-plan #F4C430**, nettes, lisibles, « pas de place au doute », **toujours bruitées**. Prompts en anglais avec une base commune (voir l'annexe de l'épisode 01).
- **Mot-clé** du reel (ex. « MARGE », « IRRÉCUPÉRABLES ») : carton plein écran sur fond DA, très gros, entièrement dans la zone sûre du 9:16, avec un bruit d'impact.
- Sous-titres : police lisible (Montserrat ExtraBold / Poppins Bold), blanc + mot-clé en #F4C430. **Jamais de sous-titres sur une animation IA.**
- Images incrustées : bords arrondis ; une image trop grande se présente en mouvement (panoramique), pas en entier.

## Rigueur

- Vérifier chaque chiffre et citer la source dans l'annexe « vérification des faits », avec ses limites (taille d'échantillon, prix courants vs constants…). Formuler à l'oral ce que la source permet de dire, pas plus.
- Les montants de trade sont des exemples à la 2e personne, jamais des stats ni des promesses de gains.
- Conformité : loi influenceurs du 9 juin 2023 → pas de promo de broker / lien affilié sans vérifier le cadre AMF.

## Série « Ton cerveau te ment » (20 biais)

Liste et lien trading de chaque biais : annexe de `scripts/SCRIPT_REEL_BIAIS_01_COUTS_IRRECUPERABLES.docx`. Fait : #1 coûts irrécupérables, #2 aversion à la perte.

## Publication (après chaque nouveau script)

1. `python3 tools/shrink_docx.py scripts/X.docx <scratchpad>/X_small.docx` puis `base64 -w0`.
2. Connecteur Google Drive → `create_file` (contentMimeType = docx, base64Content) : Drive le convertit en Google Doc et garde les commentaires. Titre = nom du fichier sans extension. Vérifier avec `read_file_content` (includeComments) que tous les commentaires sont là.
3. `share_file` : elyfe.pro@gmail.com (l'associé) en **writer** (Éditeur). Ne PAS ouvrir l'accès par lien (accès général « Limité »).
4. Ajouter le lien du Doc dans le Google Sheet « nugz project », onglet **SCRIPTS**, colonne A, 1re ligne vide (une ligne par script, en puce « smart chip »). Sheet : https://docs.google.com/spreadsheets/d/1xPGYGYB6hXC9ydo0joAlNadeZZ-9x3x272Yr6dK9KAU/edit?gid=1397542777 — le connecteur Drive ne sait pas écrire dans une cellule : sans connecteur Google Sheets, donner le lien à l'utilisateur pour qu'il le colle.

Publiés : #2 aversion à la perte → https://docs.google.com/document/d/1PsZN8XKN7JrQnApU9t_TV0LnVS7f3VKJN-fxQphfCN0/edit (A3). #1 déjà importé par l'utilisateur (A2).

## Montage (Claude)

Entrée : `FACE.mp4`, `GAUCHE.mp4`, `DROITE.mp4` + le .docx. Transcrire avec horodatage des mots (faster-whisper, à installer avec pip), repérer « Ligne N, prise P » et « garde », découper avec les marges, assembler de 01 à N avec ffmpeg en suivant l'angle de chaque commentaire, retirer les claps. L'utilisateur fournit les animations IA et les bruitages.
