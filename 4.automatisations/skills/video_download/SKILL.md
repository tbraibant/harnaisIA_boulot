---
name: video_download
description: "Télécharge une vidéo ou sa seule piste sonore depuis YouTube, Vimeo, Instagram, X et d'autres plateformes, donne les informations d'une vidéo, liste ses formats ou récupère ses sous-titres. Sert aussi la skill transcript, à qui elle fournit le son ou les sous-titres d'une adresse hors YouTube. Se déclenche sur « télécharge cette vidéo », « récupère l'audio de cette vidéo », « donne-moi les infos de cette vidéo », « liste les formats », ou /video_download."
---

# Video download

Cette skill télécharge une vidéo, ou seulement son audio, depuis une plateforme en ligne. Elle pilote `yt-dlp`, que `uv` lance sur ma machine sans rien y installer à demeure, et FFmpeg pour assembler ou convertir. Elle ne télécharge jamais plusieurs vidéos sans me le demander.

Ce qui suit s'adresse à l'agent.

Télécharger ou inspecter des médias web avec `yt-dlp`, lancé via `uvx`, en sauvegardant toujours les résultats dans un dossier contrôlé.

Par défaut, les livrables vont dans `1.depot/tmp/downloads/`. Si la skill transcript demande une acquisition auxiliaire, fournir seulement ce dont elle a besoin dans `1.depot/tmp/transcripts/_work/` ou `1.depot/tmp/transcripts/_audio/`.

## Frontière avec la skill transcript

- `video_download` possède les livrables média : vidéo, audio, métadonnées, formats disponibles, fichiers de sous-titres associés.
- `transcript` possède le texte final : transcript brut et document Markdown final.
- Si l'utilisateur demande le texte d'une vidéo ou d'un audio, utiliser transcript comme skill principale.
- En auxiliaire pour transcript, ne pas télécharger la vidéo complète : récupérer d'abord des sous-titres exploitables, sinon seulement l'audio.
- transcript est une skill à part, que l'utilisateur intègre ou non. Si son dossier n'est pas dans `4.automatisations/skills/` et que l'utilisateur veut un texte, le dire et proposer de l'intégrer : cette skill s'arrête au fichier audio ou aux sous-titres.

## Outils

- `yt-dlp` acquiert les flux, métadonnées, formats et sous-titres depuis la plateforme.
- `ffmpeg` assemble les flux audio/vidéo séparés, extrait l'audio ou change de conteneur quand `yt-dlp` en a besoin.
- `ffprobe` inspecte un fichier obtenu : durée, codecs, pistes, résolution.

Beaucoup de plateformes exposent la meilleure vidéo et le meilleur audio comme deux flux séparés. `yt-dlp` les télécharge ; `ffmpeg` les assemble souvent sans réencodage.

Si `ffmpeg` ou `ffprobe` manque, ne rien installer d'office : expliquer le besoin et demander confirmation pour installer via `brew` sur macOS ou `scoop` sur Windows.

## Workflow

### 1. Clarifier le livrable

Déduire ou demander seulement ce qui manque : média attendu, URL, qualité, format, dossier de sortie, sous-titres oui/non.

Ne pas télécharger plusieurs éléments par surprise. Si l'URL est une playlist, une chaîne ou une page qui contient plusieurs médias, demander confirmation ou limiter explicitement.

Créer seulement les dossiers nécessaires, avec la syntaxe du terminal réel.

```bash
mkdir -p 1.depot/tmp/downloads
```

### 2. Inspecter sans télécharger

À utiliser si l'utilisateur veut des infos, doit choisir un format, si la demande est ambiguë, ou pour toute acquisition auxiliaire : transcript a besoin du titre, de l'auteur et de la date de publication.

```bash
uvx yt-dlp --print "Title: %(title)s" --print "Duration: %(duration_string)s" --print "Uploader: %(uploader)s" --print "Upload date: %(upload_date)s" "$URL"
uvx yt-dlp --list-formats "$URL"
uvx yt-dlp --list-subs "$URL"
```

Remarque optionnelle : si une commande échoue ou si une option est incertaine, consulter l'aide native de l'outil concerné.

```bash
uvx yt-dlp --help
ffmpeg -h
ffprobe -h
```

Si `yt-dlp` affiche un avertissement YouTube sur l'absence de runtime JavaScript, ne pas le traiter automatiquement comme un échec. Continuer si l'extraction réussit ; proposer une réparation seulement si l'extraction échoue ou si des formats manquent.

Si YouTube renvoie 403, demande une connexion ou bloque l'accès alors que la vidéo est lisible dans le navigateur de l'utilisateur, proposer `--cookies-from-browser` après confirmation. Choisir le navigateur réel : `chrome`, `firefox`, `safari`, `edge`, `brave` ou `opera`.

#### YouTube force le streaming SABR

Symptôme : `ERROR: [youtube] <id>: The page needs to be reloaded`, précédé d'un avertissement sur des formats web sans url. Aucun format n'est récupérable, y compris sur des vidéos publiques et sans restriction.

Parade, dans cet ordre :

```bash
# 1. Client d'extraction qui n'exige ni runtime JS ni cookies (à essayer en premier).
uvx yt-dlp@latest --extractor-args "youtube:player_client=android_vr" "$URL"

# 2. Si android_vr échoue, solveur JavaScript via deno (brew install deno), plus lourd.
uvx yt-dlp@latest --remote-components ejs:github --cookies-from-browser chrome "$URL"
```

`player_client=ios` ne convient pas : il réclame un jeton PO et ne laisse que les images. Un 403 isolé au milieu d'un lot est en général transitoire, relancer la seule vidéo concernée suffit.

#### Forcer le H.264 quand la vidéo sera projetée

Le sélecteur `bv*[ext=mp4]` accepte aussi bien du H.264 que de l'**AV1**, et une source non-YouTube peut livrer du **VP9**. Ces deux derniers se lisent dans VLC et les navigateurs récents, mais ni dans QuickTime sur Mac Intel, ni dans PowerPoint, ni sur la plupart des TBI. Dès que le livrable sera projeté ou inséré dans un diaporama, forcer explicitement l'encodage :

```bash
uvx yt-dlp@latest -f "bv*[vcodec^=avc1][height<=1080]+ba[ext=m4a]/bv*[vcodec^=avc1]+ba" --merge-output-format mp4 -o "..." "$URL"
```

Contrepartie à annoncer : H.264 compresse moins bien qu'AV1, le fichier peut doubler de taille. Quand la source ne propose aucun H.264 (cas de Facebook, VP9 uniquement), le seul recours est un réencodage local, à proposer plutôt qu'à décider :

```bash
ffmpeg -i "$IN" -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -c:a copy -movflags +faststart "$OUT"
```

Vérifier le codec réellement obtenu après coup, le sélecteur ne garantit rien si le format demandé n'existe pas :

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height -of csv=p=0 "$FILE"
```

### 3. Télécharger par le chemin le moins coûteux

Principes :

- audio demandé : télécharger seulement l'audio ;
- vidéo demandée : privilégier mp4/m4a si la compatibilité compte ;
- fichier léger : plafonner la résolution avant d'envisager un réencodage local ;
- sous-titres seuls : utiliser `--skip-download` ;
- avant tout téléchargement, fixer explicitement le chemin de sortie avec `-o` pour éviter les ambiguïtés sur le nom et l'emplacement du fichier.

```bash
# Vidéo mp4 jusqu'à 1080p.
uvx yt-dlp -f "bv*[ext=mp4][height<=1080]+ba[ext=m4a]/bv*[height<=1080]+ba/b[height<=1080]" --merge-output-format mp4 -o "1.depot/tmp/downloads/nom_descriptif.%(ext)s" "$URL"

# Meilleure vidéo disponible, avec préférence mp4.
uvx yt-dlp -f "bv*[ext=mp4]+ba[ext=m4a]/bv*+ba/b" --merge-output-format mp4 -o "1.depot/tmp/downloads/nom_descriptif.%(ext)s" "$URL"

# Audio mp3.
uvx yt-dlp -x --audio-format mp3 -o "1.depot/tmp/downloads/nom_descriptif.%(ext)s" "$URL"

# Audio m4a, si l'utilisateur veut éviter une conversion mp3.
uvx yt-dlp -f "bestaudio[ext=m4a]/bestaudio" -o "1.depot/tmp/downloads/nom_descriptif.%(ext)s" "$URL"

# Sous-titres sans vidéo, comme fichiers associés.
uvx yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs "fr.*,en.*" -o "1.depot/tmp/downloads/nom_descriptif.%(ext)s" "$URL"
```

### 4. Acquisition auxiliaire pour transcript

Uniquement si transcript le demande ou si la demande utilisateur vise un transcript et que le chemin direct de transcript ne suffit pas. Commencer par l'inspection de la section 2 et rendre les métadonnées avec le média : privé de titre, d'auteur et de date, transcript invente le sujet du document final.

```bash
# Sous-titres exploitables pour transcript, sans vidéo.
uvx yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs "fr.*,en.*" -o "1.depot/tmp/transcripts/_work/nom_descriptif.%(ext)s" "$URL"

# Audio seul pour Whisper, sans vidéo complète.
uvx yt-dlp -x --audio-format wav --audio-quality 0 -o "1.depot/tmp/transcripts/_audio/nom_descriptif.%(ext)s" "$URL"
```

Après acquisition, rendre la main à transcript pour produire le texte final.

### 5. Vérifier et annoncer

Vérifier si la demande implique durée, codec, résolution, taille ou qualité.

```bash
ffprobe -hide_banner -i "$FILE"
du -h "$FILE"
```

Réponse finale : annoncer le chemin sauvegardé, le type de sortie, la qualité ou le plafond appliqué, les conversions ou assemblages réalisés, et les limites utiles. Rappeler que `1.depot/tmp/` est une zone de transit : un fichier à garder se range ailleurs, sous un nom conforme à la règle de nommage du dossier.

## Correspondances rapides

Traduire l'intention utilisateur en options natives `yt-dlp`, sans recréer d'interface simplifiée. Si l'option est incertaine, consulter `uvx yt-dlp --help`.

- « Donne-moi les infos » : `--print`, sans téléchargement.
- « Liste les formats » : `--list-formats`, sans téléchargement.
- « Télécharge ce format précis » : après `--list-formats`, utiliser `-f FORMAT_ID` avec `-o`.
- « Récupère l'audio en mp3 » : `-x --audio-format mp3`, sortie dans `1.depot/tmp/downloads/`.
- « Audio sans conversion mp3 » : `-f "bestaudio[ext=m4a]/bestaudio"`.
- « Télécharge en 720p » : même patron que 1080p avec `height<=720`.
- « Télécharge en léger » : proposer ou appliquer un plafond 480p si le contexte est clair.
- « Télécharge avec sous-titres » : `--write-subs --write-auto-subs --sub-langs ...`.
- « Sous-titres seulement » : `--skip-download` avec les options de sous-titres.
- « Donne-moi le transcript » : utiliser transcript ; ici, acquisition seulement si transcript en a besoin.

## Interdits

- Ne jamais télécharger sans chemin de sortie explicite avec `-o`.
- Ne jamais installer globalement ou via système sans confirmation.
- Prévenir si une commande `uvx` risque de télécharger un paquet lourd ou surprenant.
- Ne jamais supposer que le terminal est Bash : adapter variables, chemins, création de dossiers et localisation des binaires.
- Ne jamais utiliser cette skill seule pour produire un transcript final.
- Ne jamais télécharger une vidéo complète si l'audio ou les sous-titres suffisent.
- Ne jamais télécharger playlist, chaîne ou lot de médias sans confirmation explicite.
- Ne pas inventer une option `yt-dlp` ou `ffmpeg` : consulter l'aide native en cas de doute.
- Ne pas réencoder localement par réflexe : privilégier le bon format au téléchargement.

## Installation

À faire une seule fois, quand la skill vient d'être intégrée.

1. Vérifie que `uv --version` répond. Sinon, arrête-toi et dis-le-moi : uv lance `yt-dlp`, le programme de cette skill.
2. Vérifie que `ffmpeg -version` répond. S'il manque, explique-moi en une phrase à quoi il sert et propose-moi sa commande d'installation, `brew install ffmpeg` sur Mac ou `scoop install ffmpeg` sur Windows, sans la lancer sans mon accord. Sans lui, l'assemblage de l'image et du son et l'extraction de l'audio échouent.
3. Dis-moi en deux phrases comment te demander un téléchargement, et où le fichier sera rangé.
