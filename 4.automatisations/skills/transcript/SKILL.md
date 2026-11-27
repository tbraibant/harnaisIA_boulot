---
name: transcript
description: "Transcrit en texte une vidéo ou un enregistrement : une adresse YouTube, une vidéo d'une autre plateforme (avec la skill video_download), ou un fichier audio ou vidéo posé sur ma machine. Rend un texte brut horodaté, puis, si utile, un document Markdown à en-tête. Se déclenche sur « transcris cette vidéo », « transcris cet enregistrement », « récupère le transcript », « extrais le texte de cette vidéo », ou /transcript."
---

# Transcript

Cette skill tire le texte d'une vidéo ou d'un enregistrement. Elle pilote des programmes que `uv` lance sur ma machine sans rien y installer à demeure, et FFmpeg pour les fichiers. Quand elle passe par Whisper, la transcription se fait sur ma machine : les voix ne la quittent pas.

Ce qui suit s'adresse à l'agent.

Produire un transcript texte brut dans `1.depot/tmp/transcripts/`.
Entrées acceptées : URL vidéo, YouTube ou autre plateforme, ou fichier local audio/vidéo. Ne pas refuser un fichier sur son extension seule : s'il existe, l'inspecter avec `ffprobe` et tenter une extraction audio raisonnable avec `ffmpeg`.

Par défaut : transcript horodaté, une ligne par segment, format `[HH:MM:SS] texte`, langues YouTube `fr en`.
Si l'utilisateur demande sans horodatages, produire seulement le texte.

## Livrables

Toujours préserver deux niveaux quand un document final est utile :

1. **Transcript brut** : fichier texte pur, sans front matter, sans titre, sans section.
2. **Document final** : fichier Markdown avec seulement un front matter YAML, puis le transcript brut copié tel quel.

Si l'utilisateur demande uniquement un fichier texte brut, livrer seulement le transcript brut.

## Frontière avec la skill video_download

- `transcript` possède le livrable texte.
- Pour une URL YouTube, ne pas appeler video_download par réflexe : commencer par `youtube-transcript-api`.
- Pour toute autre URL, l'acquisition appartient à video_download : la déléguer avant de transcrire.
- Si l'utilisateur veut un fichier audio ou vidéo comme livrable final, utiliser video_download comme skill principale.
- video_download est une skill à part, que l'utilisateur intègre ou non. Si son dossier n'est pas dans `4.automatisations/skills/`, ne pas la remplacer par une commande improvisée : le dire, puis proposer soit de l'intégrer, soit de fournir le fichier audio ou vidéo, qui se traite alors comme un fichier local.

## Workflow

### 1. Clarifier

Déduire ou demander seulement ce qui manque : source, langue souhaitée, horodatages oui/non, brut seul ou document Markdown final.
Créer seulement les dossiers nécessaires, avec la commande adaptée au terminal réel.
Aiguiller la source avant d'agir : URL YouTube, aller en 2 ; autre URL, déléguer l'acquisition à video_download puis reprendre en 3 ; fichier local, aller en 4.

### 2. YouTube : chemin prioritaire

Extraire l'identifiant YouTube (`watch`, `shorts`, `youtu.be`, `embed`, ou id direct). Pour le mode horodaté par défaut, utiliser la CLI officielle en JSON de travail : elle contient `text`, `start` et `duration`.

```bash
uvx --from youtube-transcript-api youtube_transcript_api "$VIDEO_ID" --languages fr en --format json > "1.depot/tmp/transcripts/_work/nom_descriptif.json"
```

À partir de ce JSON, écrire le transcript brut final en UTF-8 : une ligne par snippet, `[HH:MM:SS] text`. Pour un seul identifiant vidéo, la sortie JSON est une liste contenant la liste des snippets. Si le terminal abîme les accents, relancer en forçant la sortie Python en UTF-8 selon le shell disponible.

Si l'utilisateur demande explicitement un transcript sans horodatages, la CLI peut écrire directement le brut :

```bash
uvx --from youtube-transcript-api youtube_transcript_api "$VIDEO_ID" --languages fr en --format text > "1.depot/tmp/transcripts/nom_descriptif.raw.txt"
```

Remarque optionnelle : si une commande échoue ou si une option est incertaine, consulter l'aide native de l'outil concerné.

```bash
uvx --from youtube-transcript-api youtube_transcript_api --help
PYTHONIOENCODING=utf-8 uvx --from whisper-ctranslate2 whisper-ctranslate2 --help
ffmpeg -h
ffprobe -h
```

remarque: L'aide de `whisper-ctranslate2` contient des caractères hors cp1252 : sans `PYTHONIOENCODING=utf-8`, elle échoue sur `UnicodeEncodeError` dans un terminal Windows. Adapter la syntaxe au shell réel (`$env:PYTHONIOENCODING = "utf-8"` sous PowerShell).

### 3. Déléguer l'acquisition, puis transcrire

Sur YouTube, avant de renoncer au transcript direct, lister les transcripts disponibles ou essayer une autre langue pertinente.

```bash
uvx --from youtube-transcript-api youtube_transcript_api --list-transcripts "$VIDEO_ID"
```

Sinon, et pour toute URL non-YouTube, déléguer seulement l'acquisition à la skill video_download. Lui demander explicitement d'inspecter la source, de ne pas télécharger la vidéo complète, et de fournir soit un fichier de sous-titres exploitable dans `1.depot/tmp/transcripts/_work/`, soit l'audio seul dans `1.depot/tmp/transcripts/_audio/`, ainsi que les métadonnées de la source (titre, auteur, date de publication), dont dépendent le front matter et le nom du document final.

Quand video_download a fourni un fichier de sous-titres, reprendre ici : convertir ce fichier en transcript texte brut dans `1.depot/tmp/transcripts/`, avec horodatages sauf demande contraire. Si video_download a fourni un audio, passer à Whisper.

```bash
uvx --from whisper-ctranslate2 whisper-ctranslate2 "$AUDIO" --model large-v3-turbo --device cpu --output_format json --output_dir 1.depot/tmp/transcripts/_work
```

### 4. Fichier local

`ffmpeg` lit, extrait et convertit les médias ; ici il sert surtout à obtenir un audio propre pour Whisper. Si `ffmpeg` manque, ne rien installer d'office : expliquer à l'utilisateur ce qu'est ffmpeg et demander confirmation pour installer via `brew` sur macOS ou `scoop` sur Windows.

```bash
ffprobe -hide_banner -i "$FILE"
ffmpeg -i "$INPUT" -vn -ac 1 -ar 16000 -c:a pcm_s16le "1.depot/tmp/transcripts/_work/nom_descriptif.wav"
uvx --from whisper-ctranslate2 whisper-ctranslate2 "$AUDIO" --model large-v3-turbo --device cpu --output_format json --output_dir 1.depot/tmp/transcripts/_work
```

Le JSON Whisper est un format de travail : convertir ses segments en fichier texte brut dans `1.depot/tmp/transcripts/`, au format `[HH:MM:SS] texte`. Si l'utilisateur demande sans horodatages, produire ou convertir en texte nu.

Prévenir avant une première exécution de `whisper-ctranslate2`, car `uvx` peut télécharger des dépendances et le modèle. `large-v3-turbo` est le défaut pour préserver la qualité attendue ; utiliser un modèle plus léger seulement si l'utilisateur le demande ou valide le compromis.

## Whisper : vérifier avant de conclure

`whisper-ctranslate2` annonce « Transcription results written to … » sur sa sortie d'erreur **même quand il a planté** et n'a rien écrit. Ne jamais se fier à ce message ni au code de sortie, surtout à travers un tube (`| tail`, `| head`) qui rapporte le code du dernier maillon et masque celui de Whisper. Le seul critère de succès est l'existence du fichier JSON attendu dans `--output_dir`. Le vérifier avant d'annoncer quoi que ce soit.

**Device.** Le défaut `--device auto` bascule sur CUDA dès qu'un GPU est détecté, puis échoue si les bibliothèques CUDA manquent (`RuntimeError: Library cublas64_12.dll is not found or cannot be loaded`), ce que rien ne permet de prévoir sans lancer. Toujours passer `--device cpu`, le seul réglage qui fonctionne partout. Si l'utilisateur sait son GPU NVIDIA appareillé (cuBLAS, cuDNN), le laisser demander `--device auto` pour gagner en vitesse.

Ne pas forcer `--compute_type` ni `--threads` : leurs défauts, `auto` et `0`, laissent CTranslate2 choisir la quantification et le nombre de fils les plus rapides que le matériel supporte. L'inférence sur processeur reste lente : lancer en tâche de fond et prévenir l'utilisateur.

**Détection de la langue.** Whisper la déduit des trente premières secondes. Ne pas la présumer d'après le nom du fichier ni des métadonnées de piste, souvent étiquetées `eng` par défaut. Ne forcer `--language` que si l'utilisateur l'a demandé ou si la détection s'est visiblement trompée.

**Silences.** Whisper hallucine et boucle parfois sur de longs silences. Le remède est `--vad_filter True`, qui écarte les zones que le modèle Silero juge non parlées. Ne pas l'activer par défaut : il retire de la matière, peut rogner une parole douce et contrevient donc à la règle « ne rien retirer » ci-dessous. N'y recourir qu'après avoir constaté le symptôme, et le signaler dans la réponse finale.

## Préserver le transcript brut

Le fichier brut doit rester entièrement non modifié après sa génération :

- conserver tous les retours ligne tels que produits par l'outil de transcript ;
- préserver chaque horodatage présent ou généré ;
- garder les indications non verbales, par exemple `(Laughter)` ou `(Applause)`, exactement à leur place ;
- ne pas ajouter de titre, section, note, résumé ou commentaire ;
- ne pas fusionner les lignes, créer des paragraphes ou corriger le style ;
- ne rien retirer, y compris pauses, répétitions, hésitations ou fragments.

Ce brut est la matière première. Toute mise en contexte éventuelle va dans le front matter du document final, jamais dans le corps du transcript.

## Document final Markdown

Créer le document final seulement après avoir sauvegardé le brut. Le corps du Markdown est exactement le contenu du brut, précédé uniquement du front matter YAML.

Pour une vidéo YouTube :

```yaml
---
author: [nom si identifiable dans le transcript ou le titre]
url: [URL YouTube]
name: [titre descriptif basé sur le contenu]
date: [date du contenu, YYYY-MM-DD, si identifiable ; sinon omettre]
transcribed_at: [date de transcription, YYYY-MM-DD]
---
```

Pour un fichier local :

```yaml
---
author: [nom si identifiable ; sinon omettre]
name: [titre descriptif basé sur le contenu]
source: [nom du fichier source]
date: [date du contenu, YYYY-MM-DD, si identifiable ; sinon omettre]
transcribed_at: [date de transcription, YYYY-MM-DD]
---
```

Déduire les métadonnées de celles rendues par video_download, du transcript, du nom de fichier ou de l'URL. Ne pas consulter une page web pour fabriquer des métadonnées. Quand elles manquent, décrire ce que le transcript contient sans trancher ce qu'il ne dit pas : ne jamais inventer le sujet, l'auteur ni la date.

Nommer le document final `intervenant_sujet.md`, selon la règle de nommage du dossier : minuscules, mots séparés par des underscores, sans espace ni accent. Si l'intervenant est inconnu : `sujet.md`. La date vit dans l'en-tête, pas dans le nom. Le transcript brut porte le même nom, suffixé `.raw.txt`.

## Interdits

- Ne jamais lancer `yt-dlp` depuis cette skill : toute acquisition depuis une URL appartient à video_download. `ffmpeg` reste autorisé pour un fichier local.
- Ne jamais appeler video_download si `youtube-transcript-api` répond déjà à la demande YouTube simple.
- Ne jamais installer globalement ou via système sans confirmation.
- Ne jamais supposer que le terminal est Bash : adapter variables, chemins et création de dossiers.
- Ne jamais nettoyer, corriger, résumer, fusionner les lignes ou reformater le transcript brut.
- Ne jamais livrer le JSON ou un fichier de travail comme transcript final.
- Ne jamais conclure au succès de Whisper sur la foi de son message final ou de son code de sortie : vérifier que le JSON existe.
- Ne jamais ajouter de structure dans le corps du transcript : pas de titres, sections ou paragraphes artificiels.
- Ne pas consulter une page web pour fabriquer des métadonnées.

Réponse finale : annoncer les chemins sauvegardés, la présence ou non d'horodatages, la méthode utilisée (`youtube-transcript-api`, sous-titres récupérés, ou `whisper-ctranslate2`) et toute limite utile. Rappeler que `1.depot/tmp/` est une zone de transit : proposer de ranger le document final, par la skill `fiche` si elle est intégrée, qui le catalogue dans `3.connaissances/bibliotheque/`.

## Installation

À faire une seule fois, quand la skill vient d'être intégrée.

1. Vérifie que `uv --version` répond. Sinon, arrête-toi et dis-le-moi : uv lance tous les programmes de cette skill.
2. Vérifie que `ffmpeg -version` répond. S'il manque, explique-moi en une phrase à quoi il sert et propose-moi sa commande d'installation, `brew install ffmpeg` sur Mac ou `scoop install ffmpeg` sur Windows, sans la lancer sans mon accord. Il ne sert qu'aux fichiers posés sur ma machine : une vidéo YouTube sous-titrée se transcrit sans lui.
3. Regarde si `video_download` est dans `4.automatisations/skills/`. Sinon, préviens-moi que seules les adresses YouTube et les fichiers de ma machine seront transcrits.
4. Dis-moi en deux phrases comment te demander une transcription, et où le texte sera rangé.
