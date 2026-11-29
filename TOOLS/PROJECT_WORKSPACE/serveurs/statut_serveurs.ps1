# Affiche en boucle l'etat des serveurs locaux : port, reponse HTTP, PID, URL.
# Lance par mprocs (processus "Statut"). Parametre -Une : une seule passe puis fin (test).
param([switch]$Une)

$esc = [char]27
$VERT = "$esc[32m"; $JAUNE = "$esc[33m"; $ROUGE = "$esc[31m"; $GRIS = "$esc[90m"; $GRAS = "$esc[1m"; $RAZ = "$esc[0m"

$serveurs = @(
    @{ Nom = "Task Manager"; Port = 8081;  Url = "http://127.0.0.1:8081/TASK_VIEWER.html" },
    @{ Nom = "Superviseur";  Port = 8082;  Url = "http://127.0.0.1:8082/" },
    @{ Nom = "OmniRoute";    Port = 20128; Url = "http://127.0.0.1:20128/" },
    @{ Nom = "DSH (Ollama)"; Port = 11434; Url = "http://127.0.0.1:11434/" }
)

function Test-Port([int]$Port) {
    $client = New-Object System.Net.Sockets.TcpClient
    try {
        $ar = $client.BeginConnect("127.0.0.1", $Port, $null, $null)
        $ok = $ar.AsyncWaitHandle.WaitOne(500, $false)
        if ($ok -and $client.Connected) { $client.EndConnect($ar); return $true }
        return $false
    } catch {
        return $false
    } finally {
        $client.Close()
    }
}

function Get-HttpCode([string]$Url) {
    try {
        $r = Invoke-WebRequest -Uri $Url -UseBasicParsing -TimeoutSec 2
        return [int]$r.StatusCode
    } catch {
        if ($_.Exception.Response) { return [int]$_.Exception.Response.StatusCode }
        return 0
    }
}

do {
    Clear-Host
    Write-Host ("$GRAS" + "ETAT DES SERVEURS$RAZ  |  " + (Get-Date -Format "HH:mm:ss") + "  |  IP 127.0.0.1")
    Write-Host "$GRIS------------------------------------------------------------$RAZ"
    foreach ($s in $serveurs) {
        $ouvert = Test-Port $s.Port
        if ($ouvert) {
            $etatTxt = "$VERT" + "OUVERT$RAZ"
            $code = Get-HttpCode $s.Url
            if ($code -eq 200) { $httpTxt = "$VERT" + "HTTP 200$RAZ" }
            elseif ($code -gt 0) { $httpTxt = "$JAUNE" + "HTTP $code$RAZ" }
            else { $httpTxt = "$ROUGE" + "HTTP --$RAZ" }
            $procId = "-"
            $conn = Get-NetTCPConnection -LocalPort $s.Port -State Listen -ErrorAction SilentlyContinue | Select-Object -First 1
            if ($conn) { $procId = $conn.OwningProcess }
        } else {
            $etatTxt = "$ROUGE" + "FERME$RAZ"
            $httpTxt = "$GRIS" + "HTTP --$RAZ"
            $procId = "-"
        }
        Write-Host ("$GRAS{0,-14}$RAZ port {1,-6} {2}   {3}   PID {4}" -f $s.Nom, $s.Port, $etatTxt, $httpTxt, $procId)
        Write-Host ("    $GRIS{0}$RAZ" -f $s.Url)
    }
    Write-Host "$GRIS------------------------------------------------------------$RAZ"
    Write-Host "Rafraichi toutes les 5 secondes."
    if ($Une) { break }
    Start-Sleep -Seconds 5
} while ($true)
