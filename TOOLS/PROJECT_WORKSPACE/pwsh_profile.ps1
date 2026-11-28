# =====================================================================
# Historique fleche haut : un fichier par bouton Terminal Keeper
# Doc : <depot ExcavatriceDragage>\TOOLS\PROJECT_WORKSPACE\TERMINAL_HISTORY.md
# Copie versionnee (reference) : TOOLS\PROJECT_WORKSPACE\pwsh_profile.ps1
# - TK_HIST est pose par Terminal Keeper (env de chaque entree de sessions.json).
# - Fichier : %LOCALAPPDATA%\...\PSReadLine\terminal-sessions\<TK_HIST>.txt
# - Terminal VS Code sans TK_HIST : default.txt.
# - NE PAS SUPPRIMER ce fichier : sans lui, tous les terminaux partagent
#   le meme historique (ConsoleHost_history.txt). Incident du 25/11/2026.
# =====================================================================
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
