# Historique de commandes par terminal VS Code

> 🎯 Dans chaque terminal lancé depuis Terminal Keeper, **↑ rappelle les commandes de CE bouton**
> (Claude, Codex, AGY… séparés), et elles **survivent au redémarrage** de VS Code.
>
> 📅 État validé par l'exploitant le **2026-11-28** (après l'incident du 25/11, § 9).
> Portée : **poste de travail** — le profil PowerShell est global à tous les projets.

---

## 1. En bref

- ✅ Un historique **par bouton** Terminal Keeper : Claude ≠ Codex ≠ AGY ≠ serveurs.
- ✅ Conservé à la fermeture/réouverture de VS Code et à la fermeture d'un onglet.
- ⚠️ **Limite assumée** : deux terminaux ouverts depuis le **même** bouton partagent leur historique.
- ✅ Titres d'onglets non concernés : renommage manuel conservé, nom effacé → titre dynamique (§ 6).
- ⛔ Sans `profile.ps1`, tout redevient partagé : **ne jamais le supprimer** (§ 9).

---

## 2. Les 4 pièces

```text
.vscode/sessions.json        "env": { "TK_HIST": "claude-code" }   ← nomme le bouton
        ▼  Terminal Keeper → vscode.window.createTerminal({ env })
Profil VS Code PLC_CODESYS   terminal par défaut = PowerShell 7 (pwsh.exe)
        ▼  pwsh charge au démarrage
Documents\PowerShell\profile.ps1   TK_HIST → fichier d'historique
        ▼
PSReadLine   ...\PSReadLine\terminal-sessions\claude-code.txt   (lecture ↑, écriture à chaque commande)
```

1. **`.vscode/sessions.json`** (dépôt) — une clé `env.TK_HIST` par bouton.
2. **Profil VS Code `PLC_CODESYS`** (poste) — fait démarrer les terminaux en **PowerShell 7**.
3. **`profile.ps1`** (poste, hors dépôt) — traduit `TK_HIST` en fichier d'historique.
   Copie versionnée : [`pwsh_profile.ps1`](pwsh_profile.ps1) (même dossier que cette doc).
4. **`.vscode/settings.json`** (dépôt) — persistance des terminaux et titres d'onglets.

---

## 3. Pièce 1 — `.vscode/sessions.json`

```json
{
    "name": "🧠 Claude Code",
    "env": { "TK_HIST": "claude-code" },
    "autoExecuteCommands": true,
    "commands": ["claude"]
}
```

Terminal Keeper recopie les clés de l'entrée (`name`, `env`…) dans les options de
`vscode.window.createTerminal` (`dist/extension.js`, `buildTerminal`). La variable existe donc
**avant** le démarrage du shell.

Clés actuelles : `task-manager`, `supervisor`, `omniroute`, `dsh`, `agy`, `claude-code`, `codex`,
`cc-ollama-deepseek`, `cc-omniroute-gemini` (⚠️ partagée par les deux entrées Gemini 3.8 et
Gemini 4), `cc-ollama-glm`, `cc-ollama-minimax`.

### ➕ Ajouter un bouton

1. Nouvelle entrée avec un `env.TK_HIST` **neuf** (pas de doublon, sinon historique partagé).
2. Caractères `[A-Za-z0-9._-]` (les autres deviennent `-`).
3. Rien à faire côté profil : le fichier se crée au premier lancement.

### ⚠️ Ne pas faire

- ❌ `$env:TK_HIST='x'; <commande>` **dans** `commands` : le profil s'exécute avant, la variable est vide.
- ❌ Identifier un terminal par `$PID` : change à chaque lancement.

---

## 4. Pièce 2 — profil VS Code `PLC_CODESYS`

Réglage du profil (`%APPDATA%\Code\User\profiles\<id>\settings.json`) :

```json
"terminal.integrated.defaultProfile.windows": "PowerShell"
// "PowerShell" → ...\Microsoft.PowerShell_8wekyb3d8bbwe\pwsh.exe
```

🔎 Pourquoi c'est important : chaque PowerShell lit **son** dossier de profil.

- PowerShell 7 (`pwsh`) → `Documents\PowerShell\profile.ps1` ✅ (installé)
- Windows PowerShell 5.1 (`powershell.exe`) → `Documents\WindowsPowerShell\profile.ps1` ❌ (absent)

⚠️ Les profils VS Code `2026_Projet_YGO_ExcavatriceDragage` et `ESP32` ont
`defaultProfile.windows = "Windows PowerShell"` (5.1) : dans ces profils, **pas de cloisonnement**.
Travailler dans `PLC_CODESYS`, ou passer ces profils en `"PowerShell"`.

---

## 5. Pièce 3 — `profile.ps1`

- Emplacement : `C:\Users\<user>\Documents\PowerShell\profile.ps1`
  (= `$PROFILE.CurrentUserAllHosts`, tous hôtes PowerShell 7).
- Contenu de référence : [`pwsh_profile.ps1`](pwsh_profile.ps1) (même dossier que cette doc).

Cœur du fichier :

```powershell
if ((Get-Module -ListAvailable -Name PSReadLine) -and ($env:TK_HIST -or $env:TERM_PROGRAM -eq 'vscode')) {
    $__histDir = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows\PowerShell\PSReadLine\terminal-sessions'
    if (-not (Test-Path -LiteralPath $__histDir)) {
        New-Item -ItemType Directory -Path $__histDir -Force | Out-Null
    }
    $__key = if ($env:TK_HIST) { $env:TK_HIST } else { 'default' }
    $__key = ($__key -replace '[^A-Za-z0-9._-]', '-')
    Set-PSReadLineOption -HistorySavePath (Join-Path $__histDir "$__key.txt")
    Set-PSReadLineOption -HistorySaveStyle SaveIncrementally
    Set-PSReadLineOption -MaximumHistoryCount 4096
}
```

- `HistorySavePath` → un fichier par clé.
- `SaveIncrementally` → écrit après chaque commande (rien de perdu si VS Code est tué).
- Terminal VS Code ouvert à la main (sans `TK_HIST`) → `default.txt`, partagé entre eux.
- Hors VS Code → comportement PowerShell standard (`ConsoleHost_history.txt`).

📌 Ne pas confondre avec `Documents\PowerShell\Microsoft.PowerShell_profile.ps1` : autre fichier,
créé le 25/11 par l'installation de `Microsoft.WinGet.CommandNotFound`. Indépendant, à laisser.

---

## 6. Pièce 4 — `.vscode/settings.json` (persistance et titres)

```json
"terminal.integrated.tabs.title": "${sequence}",
"terminal.integrated.tabs.description": "${process}",
"terminal.integrated.enablePersistentSessions": true,
"terminal.integrated.persistentSessionReviveProcess": "onExitAndWindowClose",
"terminal.integrated.persistentSessionScrollback": 5000
```

- Persistance : VS Code restaure les onglets (noms et scrollback) à la réouverture.
  🔎 Le **scrollback** affiché ≠ l'historique ↑ : ce dernier vient du fichier de `profile.ps1`.
- Titres : le `name` de Terminal Keeper est un titre fixe à la création. Renommer un onglet à la
  main le fixe ; **effacer le nom** le remet en titre dynamique. Le profil ne touche pas aux titres.

Réglages Terminal Keeper associés (`sessions.json`) :

- `activateOnStartup: false` → rien n'est relancé au démarrage, VS Code restaure tel quel.
- `keepExistingTerminals: true` → une activation ne tue pas l'existant (mais crée des doublons).
- `noClear: true` → **casse exacte** : `noclear` est ignoré sans erreur.

---

## 7. Vérifier / réinstaller

Dans un terminal lancé depuis Terminal Keeper :

```powershell
$env:TK_HIST                               # ex. claude-code
(Get-PSReadLineOption).HistorySavePath     # ...\terminal-sessions\claude-code.txt
```

- `TK_HIST` vide → terminal créé avant le changement : fermer et relancer depuis le bouton.
- Chemin en `ConsoleHost_history.txt` → `profile.ps1` absent ou terminal en PowerShell 5.1 (§ 4).

Installé = référence ?

```powershell
(Get-FileHash $PROFILE.CurrentUserAllHosts).Hash -eq (Get-FileHash TOOLS\PROJECT_WORKSPACE\pwsh_profile.ps1).Hash
```

Réinstaller (nouveau poste ou fichier perdu) :

```powershell
Copy-Item TOOLS\PROJECT_WORKSPACE\pwsh_profile.ps1 $PROFILE.CurrentUserAllHosts
```

Puis fermer et relancer les terminaux (le profil n'est lu qu'au démarrage du shell).

Test complet : une commande différente dans Claude, Codex et AGY → redémarrer VS Code → ↑ dans
chacun ne rend que la sienne.

---

## 8. Fichiers

| Fichier | Emplacement | Versionné |
|---|---|---|
| `sessions.json` | `<repo>\.vscode\` | oui |
| `settings.json` | `<repo>\.vscode\` | oui |
| `profile.ps1` | `%USERPROFILE%\Documents\PowerShell\` | non → copie `TOOLS/PROJECT_WORKSPACE/pwsh_profile.ps1` |
| profil VS Code `PLC_CODESYS` | `%APPDATA%\Code\User\profiles\<id>\settings.json` | non |
| historiques `<clé>.txt` | `%LOCALAPPDATA%\Microsoft\Windows\PowerShell\PSReadLine\terminal-sessions\` | non |

📌 Toute modification de `profile.ps1` : mettre à jour **les deux** (installé + copie de ce dossier).

---

## 9. REX

- 🔴 **2026-11-25 — profil disparu, historiques mélangés.** `profile.ps1` a été supprimé (demande
  d'origine non retrouvée dans les sessions Claude) ; le même soir l'installation de
  `Microsoft.WinGet.CommandNotFound` a créé `Microsoft.PowerShell_profile.ps1`. Symptôme : ↑ dans
  AGY rappelait des commandes Codex. Correctif 2026-11-28 : profil recréé, en-tête « NE PAS
  SUPPRIMER », copie versionnée dans `TOOLS/PROJECT_WORKSPACE/`.
- 🟡 **2026-11-28 — numérotation par instance écartée.** Idée : un numéro par clic sur le même
  bouton (`claude-code-1`, `-2`…). Écartée : VS Code ne donne au shell aucun identifiant stable
  par onglet et relance les terminaux restaurés en parallèle → les historiques seraient
  redistribués au hasard au redémarrage. Choix de l'exploitant : un historique par bouton.
- 🔴 **PID n'est pas une identité** : il change à chaque lancement (1re version, 2026-11-14).
- 🔴 **Ordre d'exécution** : le profil s'exécute avant les commandes envoyées au shell.
- 🟡 **Propriétés JSON inconnues ignorées sans erreur** (`noclear` au lieu de `noClear`).
