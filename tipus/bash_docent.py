"""Tipus «bash_docent»: un script, una funció o una ordre de Bash.

Cada prova s'executa en una carpeta nova i buida:
  - Extra:          ordres que preparen la carpeta abans (crear fitxers, per exemple)
  - Codi de prova:  l'ordre que s'executa; si és buit, «bash resposta.sh»
  - Entrada:        l'entrada estàndard
Paràmetres: requereix, prohibeix (expressió regular → missatge) i temps (segons per prova; 5 per defecte).
"""
#@@COMU@@

carpeta = tempfile.mkdtemp(dir=os.getcwd())
with open(os.path.join(carpeta, "resposta.sh"), "w") as f:
    f.write(RESPOSTA + "\n")
_, errors, codi = executa(["bash", "-n", "resposta.sh"], "", carpeta, 5)
if codi:
    acaba(0, prologuehtml=avis("Hi ha un error de sintaxi. No s'ha executat cap prova:\n" + errors))
shutil.rmtree(carpeta)

falten = condicions(sense_comentaris(RESPOSTA, "#"))
if falten:
    acaba(0, prologuehtml=avis("\n".join(falten)))
if PRECHECK and not any(p.get("testcode") or p.get("expected") for p in PROVES):
    acaba(1, prologuehtml=avis("La sintaxi és correcta."))


def fa_prova(prova):
    carpeta = tempfile.mkdtemp(dir=os.getcwd())
    if (prova.get("extra") or "").strip():
        _, errors, codi = executa(["bash", "-e", "-c", prova["extra"]], "", carpeta, 5)
        if codi:
            return "", "La preparació de la prova ha fallat. Avisa el docent.\n" + errors
    with open(os.path.join(carpeta, "resposta.sh"), "w") as f:
        f.write(RESPOSTA + "\n")
    os.chmod(os.path.join(carpeta, "resposta.sh"), 0o700)
    sortida, errors, _ = executa(["bash", "-c", prova.get("testcode") or "bash resposta.sh"], prova.get("stdin"),
                                 carpeta, int(PARAMS.get("temps", 5)))
    shutil.rmtree(carpeta, ignore_errors=True)
    return sortida, errors


corregeix(fa_prova)
