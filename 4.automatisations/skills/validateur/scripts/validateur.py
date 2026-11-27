#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""validateur.py : valide le nommage et les en-têtes d'un espace de travail.

Script Python autonome lancé par uv, qui fournit Python et PyYAML.

    uv run <skill>/scripts/validateur.py [path]              (défaut : .)
    uv run <skill>/scripts/validateur.py --group [path]      (regroupe par type)
    uv run <skill>/scripts/validateur.py --json [path]       (sortie structurée, avec codes, suggestions et risques)

`path` est un DOSSIER (parcours de l'arborescence) OU un FICHIER seul (validation
de ce seul fichier, sans toucher son dossier parent). Un chemin inexistant est
une erreur (code 1).

Sur tout ou partie de l'espace de travail, il valide deux choses :

  1. La convention de nommage des fichiers .md et des dossiers (CARPED) :
     minuscules + underscore, chaque segment tout-minuscule [a-z0-9] OU acronyme
     tout-MAJUSCULE (RAG, IA, SCORM), préfixe numéroté optionnel "N." pour les
     racines (1.depot). Deux exceptions. Le préfixe `_` (marqueur méta / staging :
     `_sources/`, `_template/`, `_author.md`) est admis. Les fichiers
     MAJUSCULES.md (AGENTS, CLAUDE, JOURNAL, IDENTITE, PERSONA, SKILL...) sont
     EXEMPTÉS du nommage (`^[A-Z][A-Z0-9_]*\\.md$`) mais TOUJOURS vérifiés pour
     leur en-tête.

  2. L'en-tête YAML des .md (« front matter ») : s'il est présent (délimité par
     `---`), il doit être fermé par un `---` final et lisible par PyYAML.
     L'absence d'en-tête est acceptée. Les champs date (clés de date) sont
     validés : valeur ISO 8601 à trois granularités (AAAA, AAAA-MM, AAAA-MM-JJ),
     clé conforme (minuscules + séparateur `_`), avec suggestion de conversion
     quand le format d'entrée est reconnu (JJ/MM/AAAA, AAAA/MM/JJ, JJ.MM.AAAA) et
     aucune suggestion sur un format ambigu (`07-02-2025`).

Sont ignorés au parcours : les fichiers et dossiers cachés (.git, .claude,
.DS_Store...), les dossiers transitoires ou de dépendances (tmp, node_modules,
vendor, __pycache__), le code de `vibe_coding/`, qui suit les conventions de son
langage, les liens symboliques, et les chemins ignorés par git (`.gitignore`),
que `--no-gitignore` réinclut. Couplage git facultatif : repli silencieux hors
dépôt git.

Codes de sortie : 0 si tout est conforme, 1 si au moins une violation. Le script
ne modifie jamais les fichiers : il diagnostique, l'appelant corrige.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass

import yaml

# Sélection unique du loader YAML, faite une fois au chargement du module.
# yaml.safe_load() utilise TOUJOURS le SafeLoader pur Python, même quand le
# binding C libyaml est installé ; il faut donc nommer CSafeLoader explicitement
# pour profiter de libyaml. Repli propre sur le SafeLoader pur si libyaml est
# absent. CSafeLoader lève la même hiérarchie d'exceptions que SafeLoader.
try:
    from yaml import CSafeLoader as _YAML_LOADER  # binding libyaml (C), plus rapide
except ImportError:
    from yaml import SafeLoader as _YAML_LOADER    # repli pur Python si libyaml absent


# --------------------------------------------------------------------------
# Convention de nommage
# --------------------------------------------------------------------------

# Convention CARPED : minuscules + underscore comme séparateur. Chaque segment
# (entre underscores) est soit tout-minuscule [a-z0-9], soit un acronyme
# tout-MAJUSCULE [A-Z0-9] (RAG, IA, SCORM...). Préfixe numéroté optionnel "N."
# pour les racines (1.depot, 4.automatisations). Interdits : espace, accent,
# tiret, point hors préfixe, casse mixte dans un segment (memoire_Ia).
# Un segment (entre underscores) : tout-minuscule, acronyme tout-MAJUSCULE, ou
# numéro à sous-niveau pointé (1.1, 2.10) pour les numérotations type module_1.1.
_SEGMENT = r"(?:[a-z0-9]+|[A-Z][A-Z0-9]*|\d+(?:\.\d+)+)"
_VALID_NAME = re.compile(rf"^(?:\d+\.)?{_SEGMENT}(?:_{_SEGMENT})*$")
# Préfixe _ = marqueur méta / staging (_sources/, _template/, _author.md, ...).
# Le reste suit les mêmes règles que _VALID_NAME.
_META_NAME = re.compile(rf"^_{_SEGMENT}(?:_{_SEGMENT})*$")
# Fichiers MAJUSCULES.md (AGENTS, CLAUDE, JOURNAL, IDENTITE, SKILL...) : exemptés.
_UPPERCASE_MD_FILE = re.compile(r"^[A-Z][A-Z0-9_]*\.md$")
# Noms-dates ISO 8601 (fichiers seulement) : 2026-06-20, suffixe optionnel
# (lettre(s) `b`, ou `-N` pour plusieurs sessions le même jour). Cohérent avec la
# règle date-valeur (tirets). Exception au séparateur underscore, pour les fichiers
# horodatés (comptes rendus de session, journaux datés).
_ISO_DATE_STEM = re.compile(r"^\d{4}-\d{2}-\d{2}(-\d+|[a-z]+)?$")


def valid_base_name(s: str) -> bool:
    return bool(_VALID_NAME.match(s) or _META_NAME.match(s))


# Dossiers exclus du scan : transitoires, dépendances, et le code de vibe_coding/,
# qui suit les conventions de son langage et non celles de l'espace de travail.
_EXCLUDED_DIRS = {"node_modules", "tmp", "vendor", "__pycache__", "vibe_coding"}


# --------------------------------------------------------------------------
# Structures de rapport
# --------------------------------------------------------------------------

@dataclass
class Issue:
    """Détail structuré d'une anomalie, pour la sortie JSON lisible par un agent."""

    code: str
    message: str
    line: int | None = None
    field: str | None = None
    value: str | None = None
    expected: str | None = None
    suggestion: str | None = None
    suggested_path: str | None = None
    risks: list[str] | None = None


@dataclass(eq=False)
class Finding:
    """Une violation : chemin (relatif au root), nature, raisons."""

    path: str      # chemin relatif au root
    kind: str      # "file", "dir", "frontmatter" ou "date"
    reasons: list[str]
    issues: list[Issue] | None = None


@dataclass
class ScanResult:
    """Résultat d'un scan de dossier : violations et compteurs du rapport."""

    findings: list[Finding]
    checked_files: int
    checked_dirs: int


@dataclass
class FrontMatter:
    """En-tête YAML extrait d'un fichier Markdown."""

    present: bool
    closed: bool
    lines: list[str]


# --------------------------------------------------------------------------
# Slugification / raisons de violation (nommage)
# --------------------------------------------------------------------------

# Table des accents vers leur équivalent ASCII (cas fréquents en français).
_ACCENT_MAP = {
    "à": "a", "â": "a", "ä": "a",
    "é": "e", "è": "e", "ê": "e", "ë": "e",
    "î": "i", "ï": "i",
    "ô": "o", "ö": "o",
    "ù": "u", "û": "u", "ü": "u",
    "ç": "c", "ÿ": "y", "ñ": "n",
}


def suggest_slug(s: str) -> str:
    """Propose une forme conforme à partir d'un nom invalide.

    Préserve un préfixe numéroté de tête "N." (racines CARPED). Met en minuscules,
    enlève les accents (cas français), remplace tirets, espaces et caractères
    spéciaux par des underscores, retire les underscores de bord. Vide ->
    "nom_valide". Les acronymes sont mis en minuscules ; à recapitaliser à la main
    si besoin (memoire_IA).
    """
    prefix = ""
    m = re.match(r"^(\d+\.)(.*)$", s)
    if m:
        prefix, s = m.group(1), m.group(2)
    s = s.lower()
    s = "".join(_ACCENT_MAP.get(ch, ch) for ch in s)
    out_chars: list[str] = []
    last_us = True
    for r in s:
        if ("a" <= r <= "z") or ("0" <= r <= "9"):
            out_chars.append(r)
            last_us = False
        else:
            if not last_us:
                out_chars.append("_")
                last_us = True
    out = "".join(out_chars).strip("_")
    if out == "":
        return f"{prefix}nom_valide" if prefix else "nom_valide"
    return prefix + out


def _contains_non_ascii(s: str) -> bool:
    return any(ord(r) > 127 for r in s)


def violation_reasons(s: str) -> list[str]:
    """Explicite la raison de l'échec de nommage (pour guider la correction).

    Liste les problèmes détectés puis un rappel final avec la forme attendue et
    un exemple de correction.
    """
    reasons: list[str] = []
    body = re.sub(r"^\d+\.", "", s)  # ôte le préfixe numéroté de tête (autorisé)
    if " " in s:
        reasons.append("espace")
    if "-" in body:
        reasons.append("tiret (séparateur attendu : _)")
    if any("." in seg and not re.fullmatch(r"\d+(?:\.\d+)+", seg)
           for seg in body.split("_")):
        reasons.append("point hors préfixe numéroté / sous-niveau (exemple : module_1.1)")
    if _contains_non_ascii(s):
        reasons.append("accent ou caractère non-ASCII")
    for seg in body.split("_"):
        if seg and seg != seg.lower() and seg != seg.upper():
            reasons.append("casse mixte (acronyme attendu tout en MAJUSCULES)")
            break
    if not reasons:
        reasons.append("caractère invalide")
    reasons.append(
        f'attendu : minuscules + underscore, acronymes en MAJUSCULES (exemple : "{suggest_slug(s)}")'
    )
    return reasons


def _replace_report_basename(path: str, suggested_name: str) -> str:
    """Remplace le dernier segment d'un chemin de rapport normalisé en `/`."""
    if "/" not in path:
        return suggested_name
    parent, _ = path.rsplit("/", 1)
    return f"{parent}/{suggested_name}"


def _rename_risks(path: str, suggested_path: str, full: str | None, root: str | None) -> list[str]:
    """Signale les points d'attention d'un renommage, sans le faire."""
    risks = ["check_references"]
    if path != suggested_path and path.lower() == suggested_path.lower():
        risks.append("case_only_rename")

    if full is not None and root is not None:
        suggested_full = os.path.join(root, *suggested_path.split("/"))
        same_target = os.path.normcase(os.path.abspath(full)) == os.path.normcase(
            os.path.abspath(suggested_full)
        )
        if os.path.exists(suggested_full) and not same_target:
            risks.append("target_exists")

    return risks


def _naming_finding(
    path: str,
    kind: str,
    current_name: str,
    suggested_name: str,
    reasons_source: str,
    *,
    full: str | None = None,
    root: str | None = None,
) -> Finding:
    """Construit une violation de nommage : diagnostic en texte et détails JSON."""
    reasons = violation_reasons(reasons_source)
    suggested_path = _replace_report_basename(path, suggested_name)
    issue = Issue(
        code=f"{kind}.invalid_name",
        message=", ".join(reasons),
        field="filename" if kind == "file" else "directory_name",
        value=current_name,
        expected="minuscules + underscore (acronymes en MAJUSCULES)",
        suggestion=suggested_name,
        suggested_path=suggested_path,
        risks=_rename_risks(path, suggested_path, full, root),
    )
    return Finding(path, kind, reasons, issues=[issue])


# --------------------------------------------------------------------------
# En-tête YAML : présence, fermeture, lisibilité
# --------------------------------------------------------------------------

def _strip_line_ending(line: str) -> str:
    """Retire uniquement la fin de ligne, en LF comme en CRLF."""
    if line.endswith("\n"):
        line = line[:-1]
    if line.endswith("\r"):
        line = line[:-1]
    return line


def _read_frontmatter(path: str) -> FrontMatter:
    """Lit seulement l'en-tête éventuel d'un fichier Markdown.

    Si la première ligne n'est pas `---`, on s'arrête aussitôt : le corps du
    fichier n'est pas utile au validateur. Si un en-tête est ouvert, on lit
    jusqu'au délimiteur fermant ou jusqu'à la fin du fichier.
    """
    with open(path, "r", encoding="utf-8") as f:
        first = f.readline()
        if first == "" or _strip_line_ending(first).strip() != "---":
            return FrontMatter(False, False, [])

        fm_lines: list[str] = []
        for line in f:
            line = _strip_line_ending(line)
            if line.strip() == "---":
                return FrontMatter(True, True, fm_lines)
            fm_lines.append(line)

    return FrontMatter(True, False, fm_lines)


def _frontmatter_issue(fm: FrontMatter) -> Issue | None:
    """Valide un en-tête déjà extrait et retourne un diagnostic structuré."""
    if not fm.present:
        return None
    if not fm.closed:
        message = "en-tête non fermé (manque le --- final)"
        return Issue(
            code="frontmatter.unclosed",
            message=message,
            expected="délimiteur --- final",
        )

    try:
        yaml.load("\n".join(fm.lines), _YAML_LOADER)
    except yaml.YAMLError as e:
        line = None
        mark = getattr(e, "problem_mark", None)
        if mark is not None and getattr(mark, "line", None) is not None:
            line = mark.line + 2  # +1 pour l'index 0, +1 pour le délimiteur ouvrant.
        return Issue(
            code="frontmatter.invalid_yaml",
            message=f"YAML invalide : {e}",
            line=line,
            expected="en-tête YAML lisible",
        )

    return None


def _check_frontmatter(fm: FrontMatter) -> str:
    """Valide un en-tête déjà extrait."""
    issue = _frontmatter_issue(fm)
    return "" if issue is None else issue.message


def check_frontmatter(path: str) -> str:
    """Valide l'en-tête d'un fichier Markdown.

    Retourne "" s'il n'y a pas d'en-tête ou si l'en-tête est valide. Retourne
    une raison si l'en-tête est présent mais cassé (non fermé, YAML invalide).
    """
    return _check_frontmatter(_read_frontmatter(path))


# --------------------------------------------------------------------------
# Champs date de l'en-tête
# --------------------------------------------------------------------------

# Clé canonique : minuscules, séparateur _ (standard YAML).
# Valeur : ISO 8601 à trois granularités (AAAA, AAAA-MM, AAAA-MM-JJ).
_FM_KV_LINE = re.compile(r"^([A-Za-z_][\w\-]*)\s*:\s*(.*?)\s*$")
_VALID_DATE_KEY = re.compile(r"^(date(_\w+)?|published|created|updated|modified)$")
_DATE_LIKE_KEY = re.compile(r"^(date[-_]?\w*|published|created|updated|modified)$", re.IGNORECASE)
_ISO_DATE_VALUE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
_DATE_DMY_SLASH = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})$")
_DATE_YMD_SLASH = re.compile(r"^(\d{4})/(\d{1,2})/(\d{1,2})$")
_DATE_DMY_DOT = re.compile(r"^(\d{1,2})\.(\d{1,2})\.(\d{4})$")
_DATE_DM_DASH = re.compile(r"^(\d{2})-(\d{2})-(\d{4})$")  # ambigu US/EU


def _pad2(s: str) -> str:
    return "0" + s if len(s) == 1 else s


def canonical_date_key(key: str) -> str:
    """Normalise une clé de date vers la forme canonique : minuscules + séparateur _."""
    return key.lower().replace("-", "_")


def suggest_iso_date(val: str) -> str:
    """Propose une transformation ISO 8601 quand le format d'entrée est reconnu.

    Retourne "" si le format n'est pas transformable automatiquement (ambigu ou
    textuel). L'ambiguïté US/EU de `JJ-MM-AAAA`/`MM-JJ-AAAA` n'est jamais suggérée.
    """
    m = _DATE_DMY_SLASH.match(val)  # JJ/MM/AAAA (convention européenne) -> AAAA-MM-JJ
    if m:
        return f"{m.group(3)}-{_pad2(m.group(2))}-{_pad2(m.group(1))}"
    m = _DATE_YMD_SLASH.match(val)  # AAAA/MM/JJ -> AAAA-MM-JJ
    if m:
        return f"{m.group(1)}-{_pad2(m.group(2))}-{_pad2(m.group(3))}"
    m = _DATE_DMY_DOT.match(val)    # JJ.MM.AAAA -> AAAA-MM-JJ
    if m:
        return f"{m.group(3)}-{_pad2(m.group(2))}-{_pad2(m.group(1))}"
    # JJ-MM-AAAA ou MM-JJ-AAAA : ambigu, pas de suggestion automatique.
    if _DATE_DM_DASH.match(val):
        return ""
    return ""


def _strip_surrounding_quotes(val: str) -> str:
    """Retire une paire de guillemets simples ou doubles autour d'une valeur."""
    if len(val) < 2:
        return val
    first, last = val[0], val[-1]
    if (first == '"' and last == '"') or (first == "'" and last == "'"):
        return val[1:-1]
    return val


def _date_issue(key: str, raw_val: str, *, line: int | None = None) -> Issue | None:
    """Valide un champ date et retourne un diagnostic structuré."""
    val = _strip_surrounding_quotes(raw_val.strip())
    if not _VALID_DATE_KEY.match(key):
        message = (
            f"clé `{key}` non conforme. Attendu : minuscules + séparateur _ "
            f"(clés valides : date, date_<suffixe>, published, created, updated, "
            f"modified). Suggestion : `{canonical_date_key(key)}`"
        )
        return Issue(
            code="date.invalid_key",
            message=message,
            line=line,
            field=key,
            value=val,
            expected="clé de date en minuscules avec séparateur _",
            suggestion=canonical_date_key(key),
        )

    if val == "":
        message = (
            f"`{key}` : valeur vide. Action : retirer le champ "
            f"(ou le remplir avec une date ISO si elle est connue)"
        )
        return Issue(
            code="date.empty_value",
            message=message,
            line=line,
            field=key,
            value="",
            expected="valeur ISO 8601 ou champ absent",
        )
    if _ISO_DATE_VALUE.match(val):
        return None

    message = (
        f"`{key}` : valeur `{val}` non conforme à ISO 8601. "
        f"Attendu : AAAA-MM-JJ, AAAA-MM ou AAAA"
    )
    sugg = suggest_iso_date(val)
    if sugg:
        message += f". Suggestion : `{sugg}`"
    return Issue(
        code="date.invalid_value",
        message=message,
        line=line,
        field=key,
        value=val,
        expected="AAAA-MM-JJ, AAAA-MM ou AAAA",
        suggestion=sugg or None,
        risks=["ambiguous_date_format"] if _DATE_DM_DASH.match(val) else None,
    )


def _check_date_field(key: str, raw_val: str) -> str:
    """Valide un champ date. Retourne une anomalie ou ""."""
    issue = _date_issue(key, raw_val)
    return "" if issue is None else issue.message


def _date_issues(fm: FrontMatter) -> list[Issue]:
    """Valide les champs date dans un en-tête déjà extrait."""
    if not fm.present:
        return []

    issues: list[Issue] = []
    for line_no, line in enumerate(fm.lines, start=2):
        m = _FM_KV_LINE.match(line)
        if m is None:
            continue
        key, raw_val = m.group(1), m.group(2)
        if not _DATE_LIKE_KEY.match(key):
            continue
        issue = _date_issue(key, raw_val, line=line_no)
        if issue:
            issues.append(issue)
    return issues


def _check_date_fields(fm: FrontMatter) -> list[str]:
    """Valide les champs date dans un en-tête déjà extrait."""
    return [issue.message for issue in _date_issues(fm)]


def check_date_fields(path: str) -> list[str]:
    """Valide les clés et valeurs des champs date dans l'en-tête.

    Retourne une liste d'anomalies (vide si tout va bien ou s'il n'y a pas
    d'en-tête). Ne suppose pas que l'en-tête est lisible en YAML (appelable en
    complément de check_frontmatter) : on lit l'en-tête ligne à ligne.
    """
    return _check_date_fields(_read_frontmatter(path))


# --------------------------------------------------------------------------
# Parcours du système de fichiers
# --------------------------------------------------------------------------

def _rel_display(full: str, root: str) -> str:
    """Chemin relatif à `root`, séparateurs normalisés en "/" sur toute plateforme.

    Sous Windows os.path.relpath rend des "\\" ; on les remplace par "/" pour une
    sortie identique sous macOS, Linux et Windows. On neutralise os.sep et, s'il
    existe, os.altsep (le second séparateur accepté par la plateforme).
    """
    rel = os.path.relpath(full, root)
    rel = rel.replace(os.sep, "/")
    if os.altsep:
        rel = rel.replace(os.altsep, "/")
    return rel


def _walk_sorted(root: str):
    """os.walk déterministe (tri lexical des dossiers et fichiers).

    Trie les entrées de chaque dossier pour produire un rapport stable. On
    modifie dirnames en place pour piloter la descente (filtrage des dossiers
    exclus, cachés ou liens symboliques).
    """
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        filenames.sort()
        yield dirpath, dirnames, filenames


def _git_ignored_paths(root: str) -> set[str]:
    """Chemins (absolus, normalisés) ignorés par git sous `root`.

    Une seule invocation de git : ce que le `.gitignore` exclut, le validateur
    l'exclut aussi (fichiers temporaires, secrets, fichiers générés...).
    `--directory` replie un dossier entièrement ignoré en une seule entrée. Repli
    silencieux sur un ensemble vide si `root` n'est pas un dépôt git, si git est
    absent, ou en cas d'erreur : la validation a lieu de toute façon (couplage git
    facultatif).
    """
    try:
        out = subprocess.run(
            ["git", "-C", root, "ls-files", "--others", "--ignored",
             "--exclude-standard", "--directory", "-z"],
            capture_output=True, text=True, timeout=15,
        )
    except (OSError, subprocess.SubprocessError):
        return set()
    if out.returncode != 0:
        return set()
    ignored: set[str] = set()
    for rel in out.stdout.split("\0"):
        if rel:
            ignored.add(os.path.normpath(os.path.join(root, rel)))
    return ignored


def _skip_dir(name: str, full: str, ignored: set[str]) -> bool:
    return (
        name.startswith(".")
        or name in _EXCLUDED_DIRS
        or os.path.islink(full)
        or os.path.normpath(full) in ignored
    )


def _check_markdown_file(
    full: str,
    findings: list[Finding],
    *,
    rel: str | None = None,
    root: str | None = None,
) -> None:
    """Valide un unique fichier .md (nommage du radical + en-tête + champs date).

    `full` est le chemin réel (pour lire le fichier). `rel` est le chemin à
    afficher dans le rapport ; s'il n'est pas fourni, il est calculé paresseusement
    depuis `root`, seulement quand une violation doit être ajoutée. Source unique
    de la logique de validation d'un .md : appelée aussi bien par le parcours de
    dossier (`valider`) que par le mode fichier seul, pour qu'un fichier soit jugé
    identiquement dans les deux cas.
    """
    name = os.path.basename(full)

    def display_path() -> str:
        nonlocal rel
        if rel is None:
            rel = _rel_display(full, root if root is not None else os.path.dirname(full))
        return rel

    # Nommage : exempte les MAJUSCULES.md et les noms-dates ISO.
    if not _UPPERCASE_MD_FILE.match(name):
        stem = name[: -len(".md")]
        if not valid_base_name(stem) and not _ISO_DATE_STEM.match(stem):
            findings.append(
                _naming_finding(
                    display_path(),
                    "file",
                    name,
                    f"{suggest_slug(stem)}.md",
                    stem,
                    full=full,
                    root=root,
                )
            )

    fm = _read_frontmatter(full)

    # En-tête : s'il est présent, il doit être fermé et lisible.
    fm_issue = _frontmatter_issue(fm)
    if fm_issue is not None:
        findings.append(Finding(display_path(), "frontmatter", [fm_issue.message], issues=[fm_issue]))

    # Champs date de l'en-tête : clés + valeurs ISO 8601.
    date_issues = _date_issues(fm)
    if date_issues:
        findings.append(
            Finding(display_path(), "date", [issue.message for issue in date_issues], issues=date_issues)
        )


def _scan_dir(root: str, *, collect_findings: bool, honor_gitignore: bool = True) -> ScanResult:
    """Scanne un dossier une seule fois et retourne violations et compteurs.

    `collect_findings=False` sert aux compteurs seuls : on applique les mêmes
    exclusions, sans lire ni valider les fichiers Markdown. `honor_gitignore=True`
    saute en plus les chemins ignorés par git (fichiers temporaires, secrets...).
    """
    findings: list[Finding] = []
    checked_files = 0
    checked_dirs = 0
    ignored = _git_ignored_paths(root) if honor_gitignore else set()

    for dirpath, dirnames, filenames in _walk_sorted(root):
        # Filtrage des sous-dossiers AVANT la descente.
        # On reconstruit dirnames[:] en retirant ce qu'il ne faut pas explorer ;
        # les dossiers valides restants sont aussi contrôlés pour leur nommage.
        kept: list[str] = []
        for d in dirnames:
            full = os.path.join(dirpath, d)
            if _skip_dir(d, full, ignored):
                continue

            checked_dirs += 1
            if collect_findings and not valid_base_name(d):
                findings.append(
                    _naming_finding(
                        _rel_display(full, root),
                        "dir",
                        d,
                        suggest_slug(d),
                        d,
                        full=full,
                        root=root,
                    )
                )
            kept.append(d)
        dirnames[:] = kept

        for name in filenames:
            if name.startswith(".") or not name.endswith(".md"):
                continue
            full = os.path.join(dirpath, name)
            if os.path.islink(full) or os.path.normpath(full) in ignored:
                continue

            checked_files += 1
            if collect_findings:
                _check_markdown_file(full, findings, root=root)

    return ScanResult(findings, checked_files, checked_dirs)


def valider(root: str) -> list[Finding]:
    """Scanne le chemin et retourne les violations de nommage et d'en-tête.

    Fichiers cachés ignorés, dossiers exclus sautés, liens symboliques sautés.
    Pour chaque dossier on valide le nom ; pour chaque .md on valide le nom (sauf
    MAJUSCULES.md, exemptés) PUIS toujours l'en-tête et les champs date.
    """
    return _scan_dir(root, collect_findings=True).findings


def valider_fichier(path: str) -> list[Finding]:
    """Valide un unique fichier passé directement en argument (mode fichier seul).

    Un .md est validé (nommage du nom de fichier + en-tête + champs date). Un
    fichier qui n'est pas un .md ne donne lieu à aucune violation, comme dans le
    parcours. Le dossier parent n'est PAS touché. Le chemin affiché est le nom du
    fichier, séparateurs normalisés en "/".
    """
    findings: list[Finding] = []
    if not path.endswith(".md"):
        return findings
    _check_markdown_file(path, findings, rel=os.path.basename(path))
    return findings


def count_entries_file(path: str) -> tuple[int, int]:
    """Comptes du rapport en mode fichier seul : 1 fichier vérifié si c'est un .md.

    Cohérent avec valider_fichier : un .md compte pour 1 fichier vérifié et 0 dossier ;
    un fichier non-.md (qui n'est pas vérifié) compte pour 0 fichier et 0 dossier.
    """
    return (1 if path.endswith(".md") else 0), 0


def count_entries(root: str) -> tuple[int, int]:
    """Compte les fichiers .md et les dossiers vérifiés (mêmes exclusions que valider)."""
    result = _scan_dir(root, collect_findings=False)
    return result.checked_files, result.checked_dirs


# --------------------------------------------------------------------------
# Rapport
# --------------------------------------------------------------------------

_KIND_ORDER = ("file", "dir", "frontmatter", "date")
_KIND_TITLES = {
    "file": "Nommage des fichiers",
    "dir": "Nommage des dossiers",
    "frontmatter": "En-têtes YAML",
    "date": "Champs date",
}


def _format_reason(reason: str) -> str:
    """Garde chaque violation lisible même si PyYAML renvoie une raison sur plusieurs lignes."""
    return reason.replace("\n", "\n     ")


def _finding_line(finding: Finding) -> str:
    reasons = ", ".join(_format_reason(reason) for reason in finding.reasons)
    return f"  !! {finding.path} ({finding.kind}): {reasons}"


def _report_counts(findings: list[Finding]) -> Counter[str]:
    return Counter(f.kind for f in findings)


def _print_summary(counts: Counter[str], checked_files: int, checked_dirs: int) -> None:
    print(f"Fichiers vérifiés : {checked_files}")
    print(f"Dossiers vérifiés : {checked_dirs}")
    print(f"Fichiers en violation : {counts['file']}")
    print(f"Dossiers en violation : {counts['dir']}")
    print(f"En-têtes en violation : {counts['frontmatter']}")
    print(f"Champs date en violation : {counts['date']}")


def _print_flat_findings(findings: list[Finding]) -> None:
    for finding in findings:
        print(_finding_line(finding))
    print()


def _print_grouped_findings(findings: list[Finding]) -> None:
    by_kind: dict[str, list[Finding]] = {kind: [] for kind in _KIND_ORDER}
    for finding in findings:
        by_kind.setdefault(finding.kind, []).append(finding)

    for kind in _KIND_ORDER:
        bucket = by_kind.get(kind, [])
        if not bucket:
            continue
        print(f"## {_KIND_TITLES[kind]} ({len(bucket)})")
        for finding in bucket:
            print(_finding_line(finding))
        print()


def _issue_payload(issue: Issue) -> dict:
    """Sérialise une anomalie en omettant les champs absents."""
    payload: dict[str, object] = {
        "code": issue.code,
        "message": issue.message,
    }
    optional = {
        "line": issue.line,
        "field": issue.field,
        "value": issue.value,
        "expected": issue.expected,
        "suggestion": issue.suggestion,
        "suggested_path": issue.suggested_path,
        "risks": issue.risks,
    }
    for key, value in optional.items():
        if value is not None and value != []:
            payload[key] = value
    return payload


def _finding_payload(finding: Finding) -> dict:
    """Sérialise une violation sans casser le contrat path/kind/reasons."""
    payload: dict[str, object] = {
        "path": finding.path,
        "kind": finding.kind,
        "reasons": finding.reasons,
    }
    if finding.issues:
        issue_payloads = [_issue_payload(issue) for issue in finding.issues]
        codes = {issue.code for issue in finding.issues}
        payload["code"] = next(iter(codes)) if len(codes) == 1 else f"{finding.kind}.multiple"
        payload["issues"] = issue_payloads
        if len(issue_payloads) == 1:
            issue = issue_payloads[0]
            for key in ("line", "field", "value", "expected", "suggestion", "suggested_path", "risks"):
                if key in issue:
                    payload[key] = issue[key]
    return payload


def _report_payload(findings: list[Finding], checked_files: int, checked_dirs: int) -> dict:
    counts = _report_counts(findings)
    return {
        "ok": not findings,
        "checked": {"files": checked_files, "dirs": checked_dirs},
        "violations": {kind: counts[kind] for kind in _KIND_ORDER},
        "findings": [_finding_payload(f) for f in findings],
    }


def print_report(
    findings: list[Finding],
    checked_files: int,
    checked_dirs: int,
    *,
    report_format: str = "text",
) -> int:
    """Affiche les violations sur stdout et retourne un code (0 OK, 1 si violations).

    Formats disponibles :
    - "text" : sortie par défaut, stable et concise ;
    - "grouped" : violations regroupées par famille d'erreur, pour les gros scans ;
    - "json" : sortie structurée pour un filtrage ou un traitement automatique.
    """
    if report_format == "json":
        print(json.dumps(_report_payload(findings, checked_files, checked_dirs),
                         ensure_ascii=False, indent=2))
        return 0 if not findings else 1
    if report_format not in {"text", "grouped"}:
        raise ValueError(f"format de rapport inconnu : {report_format}")

    counts = _report_counts(findings)
    if report_format == "grouped":
        _print_grouped_findings(findings)
    else:
        _print_flat_findings(findings)

    _print_summary(counts, checked_files, checked_dirs)

    if not findings:
        print("Tout est OK.")
        return 0
    return 1


def run(path: str, *, report_format: str = "text", honor_gitignore: bool = True) -> int:
    """Exécute la validation sur un dossier OU un fichier seul, affiche le rapport.

    Si `path` est un dossier on parcourt l'arborescence ; si c'est un fichier on
    valide ce seul fichier sans toucher à son dossier parent. L'appelant (main) a
    déjà vérifié l'existence du chemin.
    """
    if os.path.isdir(path):
        result = _scan_dir(path, collect_findings=True, honor_gitignore=honor_gitignore)
        findings = result.findings
        checked_files, checked_dirs = result.checked_files, result.checked_dirs
    else:
        findings = valider_fichier(path)
        checked_files, checked_dirs = count_entries_file(path)
    return print_report(findings, checked_files, checked_dirs, report_format=report_format)


# --------------------------------------------------------------------------
# Entrée
# --------------------------------------------------------------------------

def _force_utf8_stdout() -> None:
    """Force stdout en UTF-8, indépendamment de la console, pour que les accents s'affichent partout."""
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    except (AttributeError, ValueError):
        pass


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="validateur",
        description="Valide le nommage (.md et dossiers) et les en-têtes sous [path] (défaut : .).",
    )
    p.add_argument("path", nargs="?", default=".",
                   help="chemin à valider (défaut : le dossier courant)")
    p.add_argument("--format", choices=("text", "grouped", "json"), default="text",
                   help="format de sortie : text (défaut), grouped ou json")
    p.add_argument("--group", action="store_true",
                   help="raccourci de --format grouped")
    p.add_argument("--json", action="store_true",
                   help="raccourci de --format json")
    p.add_argument("--no-gitignore", action="store_true",
                   help="ne pas sauter les chemins ignorés par git")
    return p


def main(argv: list[str]) -> int:
    _force_utf8_stdout()
    parser = build_parser()
    args = parser.parse_args(argv)
    # Dossier ou fichier seul sont tous deux acceptés. Seul un chemin inexistant
    # est une erreur.
    if not os.path.exists(args.path):
        print(f"Erreur : chemin introuvable : {args.path}", file=sys.stderr)
        return 1

    report_format = args.format
    if args.group:
        report_format = "grouped"
    if args.json:
        report_format = "json"
    return run(args.path, report_format=report_format, honor_gitignore=not args.no_gitignore)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
