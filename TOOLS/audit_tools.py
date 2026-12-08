#!/usr/bin/env python3
"""Audit local des outils du dépôt.

Rattachement: TOOLS
Rôle: point d'entrée de l'audit local
Usage direct: oui, tâche VS Code « État de TOOLS » ou commande documentée dans TOOLS/README.md
Appelé par: .vscode/tasks.json
Périmètre: TOOLS/; contrôle de son point de lancement VS Code
Entrées: index Git, fichiers locaux non ignorés, README et références explicites du runner
Sorties: rapport texte, Markdown ou JSON sur stdout
Écritures: aucune dans le dépôt
Dépendances: bibliothèque standard Python; STruCpp embarqué, contrôlé sur demande avec --versions
Documentation: TOOLS/README.md
Sous-scripts: aucun
"""

import argparse
import ast
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import sys
from urllib.parse import unquote
import zipfile


ROOT = Path(__file__).resolve().parent.parent
RUNNER = "TOOLS/AGENT_WORKFLOW/scripts/run_all_gates.py"
GRAFCET = "TOOLS/GRAFCET_GENERATOR"
SAMPLES = "TOOLS/SAMPLES_XML_CODESYS"
WINCH = "TOOLS/TEST_AUTO_CI/RESULTS/H_TREUILS_BENNE"
VERSIONS = {
    "TOOLS/COMPILER_ST2C_STruCpp/bin/win32-x64/strucpp.exe": "0.6.2",
    "TOOLS/LINTER_ST/bin/win32-x64/strucpp.exe": "0.6.3",
}
SCRIPT_EXTENSIONS = {".py", ".ps1", ".bat", ".cmd", ".sh", ".js", ".mjs", ".cjs", ".vbs"}
ACTION_ORDER = ("Corriger", "À documenter", "Candidat au nettoyage", "À vérifier", "Protégé")
LINK_DESTINATION = r'(?P<target><[^>]+>|(?:\\[()]|\([^()]*\)|[^\s()])+)'
INLINE_LINK = re.compile(
    r"\[(?P<label>[^\]]*)\]\(\s*" + LINK_DESTINATION
    + r"""(?:\s+(?:"[^"]*"|'[^']*'|\([^)]*\)))?\s*\)"""
)
REFERENCE_LINK = re.compile(r"^ {0,3}\[(?P<label>[^\]]+)\]:\s*" + LINK_DESTINATION)
LIMITS = (
    "Références statiques. Les usages dynamiques, manuels ou externes restent non vérifiés.",
    "Liens README contrôlés sur le chemin local. Les ancres et URL externes restent non vérifiées.",
    "Les gates et les tests ne sont pas exécutés par cet audit.",
)


def static_argument(node, prefix):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.JoinedStr) and node.values:
        first, *rest = node.values
        if (
            isinstance(first, ast.FormattedValue)
            and isinstance(first.value, ast.Name)
            and first.value.id == "S"
            and first.conversion == -1
            and first.format_spec is None
            and all(isinstance(part, ast.Constant) for part in rest)
        ):
            return prefix + "".join(part.value for part in rest)
    return ""


def runner_references(tree):
    """Lire les chemins déclarés par le runner sans l'importer."""
    prefix = next((
        node.value.value
        for node in tree.body
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "S" for target in node.targets)
        and isinstance(node.value, ast.Constant)
        and isinstance(node.value.value, str)
    ), None)
    plans = next((
        node.value.elts
        for node in tree.body
        if isinstance(node, ast.AnnAssign)
        and isinstance(node.target, ast.Name)
        and node.target.id == "PLANS"
        and isinstance(node.value, ast.List)
    ), None)
    if prefix is None or plans is None:
        raise ValueError(f"{RUNNER} ne fournit plus les déclarations statiques S et PLANS")
    references = []
    for plan in plans:
        gate = ast.literal_eval(plan.elts[1])
        for arg in plan.elts[3].elts:
            path = static_argument(arg, prefix)
            if path in {".", "CODE", "CODE_XML"} or path.startswith(("TOOLS/", "CODE/", "CODE_XML/")):
                references.append(reference(f"{RUNNER}:{arg.lineno}", path, f"Commande G{gate}", required=True))
    plan_count = sum(ref["target"].startswith("TOOLS/") for ref in references)
    if not plan_count:
        raise ValueError(f"{RUNNER} ne fournit plus de chemins statiques lisibles")
    plan_lines = range(plans[0].lineno, plans[-1].end_lineno + 1)
    for node in ast.walk(tree):
        if isinstance(node, ast.JoinedStr) and node.lineno not in plan_lines:
            path = static_argument(node, prefix)
            if path.startswith("TOOLS/"):
                references.append(reference(f"{RUNNER}:{node.lineno}", path, "Commande du runner", required=True))
    return references, plan_count


def skipped_g500_line(tree):
    """Repérer le résultat vert attribué à G500 lorsqu'aucun log n'est fourni."""
    return next((
        node.lineno for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "append"
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "results"
        and node.args
        and isinstance(node.args[0], ast.Tuple)
        and len(node.args[0].elts) == 3
        and isinstance(node.args[0].elts[0], ast.Constant)
        and isinstance(node.args[0].elts[0].value, str)
        and "G500" in node.args[0].elts[0].value
        and "aucun log fourni" in node.args[0].elts[0].value
        and isinstance(node.args[0].elts[1], ast.Constant)
        and node.args[0].elts[1].value is True
    ), None)


def reference(caller, target, kind, *, required):
    return {"caller": caller, "target": target, "kind": kind, "required": required}


def readme_summary(path):
    """Lire le premier paragraphe descriptif ou le titre seul d'un README."""
    if not path.is_file():
        return None
    lines = path.read_text(encoding="utf-8-sig", errors="replace").splitlines()
    title = None
    paragraph = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("#") and not title:
            title = stripped.lstrip("# ").strip()
        if stripped.startswith(("```", "~~~")):
            break
        if not stripped or stripped.startswith(("#", "<!--", ">")):
            if paragraph:
                break
            continue
        paragraph.append(INLINE_LINK.sub(r"\g<label>", stripped).replace("`", "").replace("**", ""))
    summary = " ".join(paragraph) or title or ""
    return summary[:240] + ("…" if len(summary) > 240 else "") or None


def local_readme_links(root, paths):
    for path in paths:
        fenced = None
        content = (root / path).read_text(encoding="utf-8-sig", errors="replace")
        for line_number, line in enumerate(content.splitlines(), 1):
            marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
            if marker:
                token = marker[1]
                if fenced is None:
                    fenced = token
                elif token.startswith(fenced) and not line[marker.end():].strip():
                    fenced = None
                continue
            if fenced:
                continue
            definition = REFERENCE_LINK.match(line)
            matches = [definition] if definition else INLINE_LINK.finditer(line)
            for match in matches:
                raw = match["target"].strip("<>")
                if re.match(r"^(?:[a-z][a-z0-9+.-]*:|//|\\\\)", raw, re.I):
                    continue
                target = unquote(re.split(r"[#?]", raw, maxsplit=1)[0])
                if not target:
                    continue
                target = re.sub(r"\\([()])", r"\1", target).replace("\\", "/")
                base = "" if target.startswith("/") else str(PurePosixPath(path).parent)
                normalized = posixpath.normpath(posixpath.join(base, target.lstrip("/")))
                if normalized == ".." or normalized.startswith("../"):
                    continue
                yield reference(f"{path}:{line_number}", normalized, "Lien README", required=True) | {
                    "label": match["label"].replace("`", ""),
                }


def vscode_references(root):
    """Repérer le point d'entrée de la tâche versionnée dans le format JSON courant."""
    path = ".vscode/tasks.json"
    if not (root / path).is_file():
        return []
    try:
        config = json.loads((root / path).read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError:
        return []
    return [
        reference(path, arg, f'Tâche VS Code « {task.get("label", "")} »', required=True)
        for task in config.get("tasks", [])
        if task.get("options", {}).get("cwd", "${workspaceFolder}") == "${workspaceFolder}"
        for arg in task.get("args", [])
        if isinstance(arg, str) and arg.startswith("TOOLS/") and "${" not in arg
    ]


def discover_tools(root):
    """Recenser les fichiers Git et les dossiers directs présents sur disque."""
    tracked = subprocess.check_output(
        ["git", "-C", str(root), "ls-files", "-z", "--", "TOOLS"],
        text=True,
        encoding="utf-8",
    ).rstrip("\0").split("\0")
    untracked = subprocess.check_output(
        ["git", "-C", str(root), "ls-files", "--others", "--exclude-standard", "-z", "--", "TOOLS"],
        text=True,
        encoding="utf-8",
    ).rstrip("\0").split("\0")
    tracked = set(filter(None, tracked))
    untracked = set(filter(None, untracked))
    directories = {f"TOOLS/{path.name}" for path in (root / "TOOLS").iterdir()
                   if path.is_dir() and not path.is_symlink()}
    groups = defaultdict(list, {path: [] for path in directories})
    sizes = {}
    missing = []
    for path in sorted(tracked | untracked):
        file = root / path
        if file.is_symlink() or file.is_file():
            sizes[path] = file.lstat().st_size
        elif path in tracked:
            missing.append(path)
        owner = "/".join(path.split("/")[:2])
        if path != owner or PurePosixPath(path).suffix.lower() in SCRIPT_EXTENSIONS:
            groups[owner].append(path)
    return tracked, untracked & sizes.keys(), groups, directories, sizes, missing


def known_uses(root, signatures):
    uses = []
    for path, signature in signatures.items():
        file = root / path
        if file.is_file():
            lines = file.read_text(encoding="utf-8-sig", errors="replace").splitlines()
            line = next((index for index, content in enumerate(lines, 1) if signature in content), None)
            if line:
                uses.append(f"{path}:{line} (source)")
    return uses


def audit(root, verify_versions):
    tracked, untracked, groups, directories, sizes, missing = discover_tools(root)
    findings = []

    def report(status, path, finding, evidence, next_step, **details):
        findings.append({
            "status": status, "path": path, "finding": finding, "evidence": evidence,
            "next_step": next_step, **details,
        })

    for path in missing:
        report(
            "Corriger", path, "Fichier suivi absent du disque.",
            f"git ls-files -- {path} le recense.",
            "Confirmer le retrait prévu ou rétablir le fichier.",
        )

    readmes = [path for path in sizes if PurePosixPath(path).name.casefold() == "readme.md"
               or path.casefold().endswith(".readme.md")]
    references = list(local_readme_links(root, readmes)) + vscode_references(root)
    runner_count = 0
    if (root / RUNNER).is_file():
        tree = ast.parse((root / RUNNER).read_text(encoding="utf-8-sig"))
        declared, runner_count = runner_references(tree)
        references.extend(declared)
        line = skipped_g500_line(tree)
        if line:
            report(
                "Corriger", RUNNER, "G500 sauté apparaît comme réussi.",
                f'{RUNNER}:{line} ajoute « aucun log fourni » avec le résultat True.',
                "Faire apparaître G500 comme sauté lorsqu'aucun log n'est fourni.",
            )
    elif RUNNER not in missing:
        report(
            "Corriger", RUNNER, "Runner absent.",
            "Le chemin attendu est absent du disque.",
            "Vérifier l'emplacement du runner et la déclaration de ses références.",
        )
    for ref in references:
        ref["exists"] = (root / ref["target"]).exists()
        if not ref["exists"] and ref["required"]:
            report(
                "Corriger", ref["target"], "Référence locale cassée.",
                f'{ref["caller"]} → {ref["target"]} ({ref["kind"]}).',
                "Mettre à jour la référence ou rétablir la cible attendue.",
                caller=ref["caller"],
            )

    incoming = defaultdict(list)
    for ref in references:
        if ref["exists"]:
            incoming[ref["target"]].append(ref)

    tool_details = []
    for path, files in sorted(groups.items()):
        is_directory = path in directories or any(file != path for file in files)
        expected_readme = f"{path}/README.md" if is_directory else f"{path.rsplit('.', 1)[0]}.README.md"
        readme = expected_readme if (root / expected_readme).is_file() else None
        summary = readme_summary(root / readme) if readme else None
        if not is_directory and not summary:
            shared = next((ref for ref in incoming[path] if ref["caller"].startswith("TOOLS/README.md:")), None)
            if shared:
                readme, summary = "TOOLS/README.md", shared["label"]
        if not summary:
            reason = f"{expected_readme} absent." if readme is None else f"{readme} sans désignation."
            report("À documenter", path, "Désignation manquante.", reason, "Renseigner le README de l'outil.")

        scripts = [file for file in files if file in sizes
                   and PurePosixPath(file).suffix.lower() in SCRIPT_EXTENSIONS]
        unknown = [script for script in scripts if not any(
            ref["caller"].rsplit(":", 1)[0] != script for ref in incoming[script]
        )]
        if unknown:
            report(
                "À vérifier", path, f"{len(unknown)} script(s) sans référence statique détectée.",
                "Aucun point d'entrée repéré dans les liens README, le runner ou les tâches VS Code examinées.",
                "Confirmer les usages manuels, dynamiques ou externes.",
                scripts=unknown,
            )
        tool_refs = [ref for ref in references if any(
            candidate == path or (is_directory and candidate.startswith(path + "/"))
            for candidate in (ref["caller"].rsplit(":", 1)[0], ref["target"])
        )]
        tool_details.append({
            "name": PurePosixPath(path).name,
            "path": path,
            "kind": "directory" if is_directory else "script",
            "description": summary or "À documenter",
            "readme": readme,
            "tracked_files": sum(file in tracked for file in files),
            "missing_tracked_files": [file for file in files if file in tracked and file not in sizes],
            "untracked_files": sum(file in untracked for file in files),
            "script_files": len(scripts),
            "size_bytes": sum(sizes.get(file, 0) for file in files),
            "references": tool_refs,
        })

    data_path = f"{GRAFCET}/data_auto.json"
    html_path = f"{GRAFCET}/cycle_auto_lumineux.html"
    generator_path = f"{GRAFCET}/generate_cycle_auto.py"
    if (root / data_path).is_file() and (root / html_path).is_file():
        expected = json.loads((root / data_path).read_text(encoding="utf-8-sig"))
        html = (root / html_path).read_text(encoding="utf-8-sig")
        match = re.search(r"^\s*const AUTO_DATA = (.+);$", html, re.MULTILINE)
        if match is None:
            report(
                "Corriger", html_path, "Données Auto intégrées introuvables.",
                "Déclaration const AUTO_DATA absente du HTML.",
                f"Vérifier la génération à partir de {data_path}.",
            )
        else:
            observed = json.loads(match[1])
            if observed != expected:
                try:
                    expected_steps = {step["id"]: step for step in expected["steps"]}
                    observed_steps = {step["id"]: step for step in observed["steps"]}
                except (KeyError, TypeError) as exc:
                    raise ValueError(f"{data_path} ou {html_path} a un format d'étapes invalide") from exc
                changed = [
                    name for name in sorted(expected_steps.keys() | observed_steps.keys())
                    if expected_steps.get(name) != observed_steps.get(name)
                ]
                detail = ", ".join(changed) or "ordre des étapes ou autres données"
                report(
                    "Corriger", html_path, "GRAFCET Auto désynchronisé.",
                    f"Données intégrées différentes de {data_path} ({detail}).",
                    "Vérifier l'égalité JSON/HTML après régénération.",
                )

            if (root / generator_path).is_file():
                generator = (root / generator_path).read_text(encoding="utf-8-sig")
                if "let AUTO_DATA = null;" not in html and "let AUTO_DATA = null;" in generator:
                    report(
                        "Corriger", generator_path, "Le générateur ne rafraîchit pas le HTML Auto déjà produit.",
                        f"{html_path} a perdu le marqueur let AUTO_DATA = null; attendu par le générateur.",
                        "Vérifier qu'une évolution du JSON est reprise lors d'une seconde génération.",
                    )

    copy_path = f"{WINCH}/reports/WINCH_INTEG_test.st"
    source_path = f"{WINCH}/tests/test_winch_integ.st"
    if (root / copy_path).is_file() and (root / source_path).is_file():
        copy = (root / copy_path).read_bytes()
        if copy == (root / source_path).read_bytes():
            uses = known_uses(root, {
                "TOOLS/TEST_AUTO_CI/scripts/config/registry.yaml": source_path,
                "TOOLS/AGENT_WORKFLOW/scripts/G481_check_winch_integ.py": '/ "tests" / "test_winch_integ.st"',
            })
            report(
                "Candidat au nettoyage", copy_path, "Copie exacte du test d'intégration treuil.",
                f"Source {source_path}. SHA-256 commun {hashlib.sha256(copy).hexdigest()}.",
                "Vérifier la régénération de la copie puis soumettre le retrait à l'exploitant.",
                sources=[source_path], size_bytes=len(copy),
                known_uses=uses + [ref["caller"] for ref in incoming[copy_path]],
            )

    zip_path = f"{SAMPLES}/SamplesXMLCodesys_20260913.zip"
    if (root / zip_path).is_file():
        duplicates = Counter()
        sources = []
        with zipfile.ZipFile(root / zip_path) as archive:
            for entry in archive.infolist():
                if entry.is_dir():
                    continue
                name = PurePosixPath(entry.filename).name
                source = root / SAMPLES / name
                if source.suffix.lower() != ".xml" or not source.is_file():
                    duplicates["unique"] += 1
                    continue
                unpacked = source.read_bytes()
                if entry.file_size > len(unpacked) * 2:
                    duplicates["unique"] += 1
                    continue
                packed = archive.read(entry)
                if packed == unpacked:
                    duplicates["exact"] += 1
                elif packed.replace(b"\r\n", b"\n") == unpacked.replace(b"\r\n", b"\n"):
                    duplicates["eol"] += 1
                else:
                    duplicates["unique"] += 1
                    continue
                sources.append({
                    "entry": entry.filename, "path": source.relative_to(root).as_posix(),
                    "match": "identique" if packed == unpacked else "fins de ligne",
                })
        if duplicates and not duplicates["unique"]:
            report(
                "Candidat au nettoyage", zip_path, "Archive couverte par les XML décompressés.",
                f'{duplicates["exact"]} XML identiques, {duplicates["eol"]} différents seulement '
                f"par leurs fins de ligne. Sources dans {SAMPLES}/. Aucune entrée unique.",
                "Confirmer les usages de l'archive et soumettre le retrait à l'exploitant.",
                sources=sources, size_bytes=(root / zip_path).stat().st_size,
                known_uses=known_uses(root, {
                    "TOOLS/CONVERTER_ST2XML_PLCopenXML/tests/conftest.py": ' / "SAMPLES_XML_CODESYS"',
                }) + [ref["caller"] for ref in incoming[zip_path]],
            )
        elif duplicates["unique"]:
            report(
                "À vérifier", zip_path, "Doublon intégral non établi.",
                f'{duplicates["unique"]} entrée(s) sans copie équivalente confirmée.',
                "Examiner les entrées restantes et les usages de l'archive.",
            )

    traces = "TOOLS/PLC_CSV_SNAPSHOT/RESULTS"
    trace_count = sum(path.startswith(traces + "/") for path in sizes)
    if trace_count:
        report(
            "Protégé", traces, "Traces d'acquisition et snapshots.",
            f"{trace_count} fichiers présents dans l'inventaire Git et local.",
            "Conserver les traces. Les registres de mise en service sont aussi exclus du nettoyage.",
        )

    if verify_versions:
        for path, expected in VERSIONS.items():
            executable = root / path
            if not executable.is_file():
                report("Corriger", path, "Exécutable indisponible.", "Fichier absent du disque.",
                       "Rétablir l'exécutable attendu pour cet outil.")
                continue
            result = subprocess.run(
                [str(executable), "-v"], cwd=root, capture_output=True, text=True, timeout=5,
            )
            output = (result.stdout + result.stderr).strip()
            match = re.search(r"\bversion\s+(\S+)", output)
            if result.returncode or match is None:
                report("Corriger", path, "Version non confirmée.",
                       f"Sortie de -v (code {result.returncode}) : {output}",
                       "Contrôler l'exécutable embarqué.")
            elif match[1] != expected:
                report("Corriger", path, "Version inattendue.",
                       f"Version attendue {expected}, détectée {match[1]}.",
                       "Confirmer la version que cet outil doit embarquer.")
            else:
                report("OK", path, "Version confirmée.", f"La commande -v indique {expected}.", "")

    findings.sort(key=lambda finding: (
        (ACTION_ORDER + ("OK",)).index(finding["status"]), finding["path"], finding["evidence"],
    ))
    return {
        "scope": "TOOLS",
        "tool_directories": len(directories),
        "tracked_files": len(tracked),
        "untracked_files": len(untracked),
        "missing_tracked_files": len(missing),
        "size_bytes": sum(sizes.values()),
        "root_scripts": [tool["path"] for tool in tool_details if tool["kind"] == "script"],
        "tool_details": tool_details,
        "static_runner_references": runner_count,
        "references": references,
        "limits": [*LIMITS, "Traces et registres de mise en service protégés."]
                  + ([] if verify_versions else ["Versions STruCpp non vérifiées. Option --versions."]),
        "findings": findings,
    }


def render(result, *, markdown=False, color=False):
    colors = {"Corriger": "31", "À documenter": "33", "Candidat au nettoyage": "36",
              "À vérifier": "33", "Protégé": "34", "OK": "32"}

    def heading(title):
        return f"## {title}" if markdown else title.upper()

    yield "# État de TOOLS" if markdown else "État de TOOLS"
    yield ""
    yield (
        f'{result["tool_directories"]} dossiers présents · {len(result["root_scripts"])} scripts à la racine · '
        f'{result["tracked_files"]} fichiers suivis ({result["missing_tracked_files"]} absents) · '
        f'{result["untracked_files"]} fichiers locaux non ignorés · {result["size_bytes"]:,} octets présents.'
    )
    yield (
        f'{result["static_runner_references"]} références TOOLS dans PLANS · '
        f'{len(result["references"])} références locales examinées au total.'
    )
    counts = Counter(finding["status"] for finding in result["findings"])
    yield " · ".join(f"{status} {counts[status]}" for status in ACTION_ORDER)
    yield ""
    yield heading("Actions proposées")
    yield ""

    actions = [finding for finding in result["findings"] if finding["next_step"]]
    if not actions:
        yield "Aucune action proposée."
    for finding in actions:
        status = finding["status"]
        if color:
            status = f"\x1b[{colors[status]}m{status}\x1b[0m"
        title = f'[{status}] {finding["path"]}'
        yield f'- **{title}**' if markdown else title
        yield f'  {finding["finding"]} {finding["evidence"]}'
        if "known_uses" in finding:
            yield f'  Volume concerné · {finding["size_bytes"]:,} octets.'
            uses = ", ".join(finding["known_uses"]) or "Aucun usage statique relevé."
            yield f"  Usages connus · {uses}"
        if markdown and "scripts" in finding:
            yield "  <details><summary>Scripts concernés</summary>"
            yield ""
            for script in finding["scripts"]:
                yield f"  - `{script}`"
            yield ""
            yield "  </details>"
        yield f'  À valider · {finding["next_step"]}'
        if not markdown:
            yield ""

    yield ""
    yield heading("Fiches des outils")
    for tool in result["tool_details"]:
        yield ""
        path = tool["path"]
        yield f"### `{path}`" if markdown else path
        yield tool["description"]
        doc = tool["readme"]
        if doc:
            yield f"README · `{doc}`" if markdown else f"README · {doc}"
        yield (
            f'{tool["tracked_files"]} suivis ({len(tool["missing_tracked_files"])} absents) · '
            f'{tool["untracked_files"]} locaux · {tool["script_files"]} scripts · {tool["size_bytes"]:,} octets.'
        )
        refs = tool["references"]
        if refs:
            broken = sum(not ref["exists"] for ref in refs)
            first = next((ref for ref in refs if ref["exists"]), refs[0])
            yield f'Références · {len(refs)} ({broken} cassées). Exemple · {first["caller"]} → {first["target"]}'
        else:
            yield "Références · aucune détectée."
    checks = [finding for finding in result["findings"] if not finding["next_step"]]
    if checks:
        yield ""
        yield heading("Vérifications")
        for finding in checks:
            yield f'- [{finding["status"]}] {finding["path"]} · {finding["evidence"]}'
    yield ""
    yield heading("Périmètre du contrôle")
    for limit in result["limits"]:
        yield f"- {limit}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    formats = parser.add_mutually_exclusive_group()
    formats.add_argument("--json", action="store_true", help="Afficher les résultats détaillés en JSON.")
    formats.add_argument("--markdown", action="store_true", help="Afficher un rapport partageable en Markdown.")
    parser.add_argument("--versions", action="store_true", help="Vérifier les versions des deux STruCpp.")
    args = parser.parse_args()
    interactive = sys.stdout.isatty()
    if not interactive:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    try:
        result = audit(ROOT, args.versions)
    except (OSError, ValueError, SyntaxError, subprocess.SubprocessError, zipfile.BadZipFile) as exc:
        print(f"ERREUR — Audit interrompu: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        color = interactive and "NO_COLOR" not in os.environ and os.environ.get("TERM") != "dumb"
        print("\n".join(render(result, markdown=args.markdown, color=color and not args.markdown)))
    return int(any(finding["status"] == "Corriger" for finding in result["findings"]))


if __name__ == "__main__":
    sys.exit(main())
