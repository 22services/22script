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

Liste et lien trading de chaque biais : annexe de `scripts/SCRIPT_REEL_BIAIS_01_COUTS_IRRECUPERABLES.docx`. Fait : #1 coûts irrécupérables, #2 aversion à la perte, #3 biais de confirmation, #4 erreur du parieur, #5 excès de confiance, #6 ancrage, #7 effet de troupeau (FOMO), #8 récence, #9 rétrospectif, #10 illusion de contrôle, #11 effet de disposition, #12 compte mental (argent du casino), #13 survivant, #14 dotation, #15 statu quo. Prochain : #16 biais de disponibilité.

Piège fréquent : `first_last_note` (« puis N-1, N ») et les numéros de ligne cités dans `props` doivent correspondre à la numérotation réelle → vérifier avec la sortie du build (nb de lignes) avant de publier.

## Publication — AUTOMATIQUE après chaque nouveau script (sans demander)

1. `python3 tools/shrink_docx.py scripts/X.docx <scratchpad>/X_small.docx`, puis `sha256sum` du fichier réduit.
2. Google Drive `create_file` : contentMimeType = docx, title = nom du fichier sans extension, `base64Content` = **référence de fichier** `sha256:<hash>:<chemin absolu>` (ne jamais taper le base64). Drive convertit en Google Doc et garde les commentaires. Vérifier avec `read_file_content` (includeComments) : nb de commentaires = nb de lignes + 3.
3. `share_file` : elyfe.pro@gmail.com (l'associé) en **writer**. Pas d'accès par lien. Vérifier avec `get_file_permissions`.
4. Google Sheets (spreadsheetId `1xPGYGYB6hXC9ydo0joAlNadeZZ-9x3x272Yr6dK9KAU`, onglet `SCRIPTS`, sheetId 1397542777) : lire `SCRIPTS!A1:A50`, écrire dans la 1re cellule vide de la colonne A avec `update_formulas` : `=HYPERLINK("<url du doc>/edit";"<titre>")` (séparateur « ; », locale FR). ⚠️ `update_spreadsheet` (batchUpdate, smart chips) est refusé par l'API (permission denied) : utiliser HYPERLINK.
5. Mettre à jour « Fait : » dans la section Série + la liste ci-dessous, commit + push.

Publiés : A2 #1 coûts irrécupérables (importé par l'utilisateur) · A3 #2 aversion à la perte (doc 1PsZN8XKN7JrQnApU9t_TV0LnVS7f3VKJN-fxQphfCN0) · A4 #3 biais de confirmation (doc 1k4ybQgRP5GyIz0sGMejZGwqOGirxuRBaVKVR5mZHfok) · A5 #4 (1H_i7Znudu-Vkns_wJ7Di7zdd8F7W9BkIEx2L6nAHmu0) · A6 #5 (1gl7v2vVd8QuKGa3FPho-N3b03i2tPnWNDM_j6Gj9Eqw) · A7 #6 (18zdeTLl0Nz8QQy7iEh-_RrdOvGDdndK1rPT_GQTJ7eI) · A8 #7 (1E5RGb3gI3n2sIS2DWyFyo5k9Hjoy1NHbtsJHV7UptE4) · A9 #8 (1FUVOZmxoIYe693wl_TFco5rbfFWm-Ps88w4S6YLVW3Q) · A10 #9 (10w8EEwDHhV0zG6DuZvLahEAQplHfhoWhQqPpA83Hpeg) · A11 #10 (1q-2vqcoHbGgXsRX2YeGrNOB71TMJSXPDon1tC0sBY64) · A12 #11 (1GYIm1s9Ufrayu2Bh9wImmR7yJ_o4S4VNZhCxK9qfvcg) · A13 #12 (12dSLUWL6CGRl9SCdcSSU1zhsrET6QDUxPrGC7nDH008) · A14 #13 (1cOd3jDyuLo5ZqzcbXs5LxPwIzEC5jEbdjwGl1U8Iy2I) · A15 #14 (1GrF_4GUEBbO9sKQvgBTofUYCK9HDgxhIGZgMdU0Nvo8) · A16 #15 (1ZvIEOkH0iNPMfOam9tyx-fKvUjrOgP-vQcFdRXRVf-k) · A17 hors-série levier ESMA V2 (15sCPtHVHK5x54fpNv4I5gPvPaTjEbv1qRa4GfppFQ10, `episodes/hs01_levier_esma_v2.py`).

## Montage (Claude)

Entrée : `FACE.mp4`, `GAUCHE.mp4`, `DROITE.mp4` + le .docx. Transcrire avec horodatage des mots (faster-whisper, à installer avec pip), repérer « Ligne N, prise P » et « garde », découper avec les marges, assembler de 01 à N avec ffmpeg en suivant l'angle de chaque commentaire, retirer les claps. L'utilisateur fournit les animations IA et les bruitages.
