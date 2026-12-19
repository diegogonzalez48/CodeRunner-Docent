"""Tipus «powershell_docent»: un script, una funció o una ordre de PowerShell 7.

Igual que «bash_docent», amb pwsh: Extra prepara la carpeta, Codi de prova és PowerShell (si és buit,
«./resposta.ps1»). Cal tenir pwsh instal·lat al Jobe.
"""
#@@COMU@@

PWSH = shutil.which("pwsh", path="/usr/local/bin:/usr/bin:/bin")
if not PWSH:
    acaba(0, prologuehtml=avis("Aquest servidor no té PowerShell (pwsh). Avisa el docent."))
ENTORN = {"POWERSHELL_TELEMETRY_OPTOUT": "1", "POWERSHELL_UPDATECHECK": "Off", "NO_COLOR": "1", "DOTNET_gcServer": "0",
          "DOTNET_EnableDiagnostics": "0", "DOTNET_CLI_TELEMETRY_OPTOUT": "1"}
OPCIONS = [PWSH, "-NoLogo", "-NoProfile", "-NonInteractive"]


def pwsh(codi, entrada, carpeta, limit):
    codi = "$PSStyle.OutputRendering = 'PlainText'\n$ProgressPreference = 'SilentlyContinue'\n" + codi
    with open(os.path.join(carpeta, "prova.ps1"), "w") as f:
        f.write(codi)
    return executa(OPCIONS + ["-File", "prova.ps1"], entrada, carpeta, limit, ENTORN)


carpeta = tempfile.mkdtemp(dir=os.getcwd())
with open(os.path.join(carpeta, "resposta.ps1"), "w") as f:
    f.write(RESPOSTA + "\n")
sortida, errors, codi = pwsh("""$e = $null
[void][System.Management.Automation.Language.Parser]::ParseFile((Resolve-Path ./resposta.ps1), [ref]$null, [ref]$e)
$e | ForEach-Object { "Línia $($_.Extent.StartLineNumber): $($_.Message)" }
""", "", carpeta, 20)
shutil.rmtree(carpeta, ignore_errors=True)
if codi or errors.strip():
    acaba(0, prologuehtml=avis("PowerShell no s'ha pogut engegar al servidor. Avisa el docent.\n" + errors))
if sortida.strip():
    acaba(0, prologuehtml=avis("Hi ha un error de sintaxi. No s'ha executat cap prova:\n" + sortida))

falten = condicions(sense_comentaris(RESPOSTA, "#"))
if falten:
    acaba(0, prologuehtml=avis("\n".join(falten)))
if PRECHECK and not any(p.get("testcode") or p.get("expected") for p in PROVES):
    acaba(1, prologuehtml=avis("La sintaxi és correcta."))


def fa_prova(prova):
    carpeta = tempfile.mkdtemp(dir=os.getcwd())
    if (prova.get("extra") or "").strip():
        _, errors, codi = pwsh("$ErrorActionPreference = 'Stop'\n" + prova["extra"], "", carpeta, 20)
        if codi:
            return "", "La preparació de la prova ha fallat. Avisa el docent.\n" + errors
    with open(os.path.join(carpeta, "resposta.ps1"), "w") as f:
        f.write(RESPOSTA + "\n")
    sortida, errors, _ = pwsh(prova.get("testcode") or "./resposta.ps1", prova.get("stdin"), carpeta, int(PARAMS.get("temps", 20)))
    shutil.rmtree(carpeta, ignore_errors=True)
    return sortida, errors


corregeix(fa_prova)
