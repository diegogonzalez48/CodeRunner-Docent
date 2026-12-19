# --- Part comuna: dades de la pregunta, taula de resultats i execució aïllada ---
import ctypes, html, json, os, re, shutil, subprocess, sys, tempfile

RESPOSTA = json.loads("""{{ STUDENT_ANSWER | json_encode | e('py') }}""").replace("\r\n", "\n")
PROVES = json.loads("""{{ TESTCASES | json_encode | e('py') }}""")
PARAMS = json.loads("""{{ QUESTION.parameters | json_encode | e('py') }}""") or {}
TOT_O_RES = json.loads("""{{ QUESTION.allornothing | json_encode | e('py') }}""") not in (0, "0", False, None)
PRECHECK = "{{ IS_PRECHECK }}" == "1"
if isinstance(PROVES, dict):
    PROVES = list(PROVES.values())
if not isinstance(PARAMS, dict):
    PARAMS = {}

# --8<-- [start:proteccio]
# El programa que corregeix porta les proves ocultes a dins. Abans d'executar res de l'alumne, s'esborra
# el fitxer (i la còpia compilada que en fa Jobe) i es tanca la porta de /proc perquè no es pugui llegir.
shutil.rmtree("__pycache__", ignore_errors=True)
try:
    os.remove(os.path.abspath(__file__))
except OSError:
    pass
ctypes.CDLL(None).prctl(4, 0, 0, 0, 0)  # PR_SET_DUMPABLE = 0
# --8<-- [end:proteccio]


def acaba(fraccio, **camps):
    """Torna el resultat a CodeRunner, sempre en JSON, i acaba."""
    camps["fraction"] = max(0.0, min(1.0, fraccio))
    print(json.dumps({k: v for k, v in camps.items() if v is not None}))
    sys.exit(0)


def avis(text):
    return "<p>" + html.escape(text).replace("\n", "<br>") + "</p>"


def sense_comentaris(codi, marca):
    """Treu les línies de comentari, perquè no comptin com a codi."""
    return "\n".join(x for x in codi.split("\n") if not x.lstrip().startswith(marca))


def condicions(codi):
    """Comprova els paràmetres «requereix» i «prohibeix»: {"expressió regular": "missatge"}."""
    errors = []
    for patro, missatge in (PARAMS.get("requereix") or {}).items():
        if not re.search(patro, codi, re.I | re.M):
            errors.append(missatge)
    for patro, missatge in (PARAMS.get("prohibeix") or {}).items():
        if re.search(patro, codi, re.I | re.M):
            errors.append(missatge)
    return errors


def neteja(text):
    """Els espais al final de línia i les línies buides del final no compten."""
    return "\n".join(x.rstrip() for x in (text or "").replace("\r\n", "\n").rstrip().split("\n"))


def executa(ordre, entrada, carpeta, limit, entorn=None):
    """Executa una ordre a la carpeta donada. Torna (sortida, errors, codi)."""
    env = {"PATH": "/usr/local/bin:/usr/bin:/bin", "HOME": carpeta, "LANG": "C.UTF-8", "LC_ALL": "C.UTF-8", "TMPDIR": carpeta}
    env.update(entorn or {})
    try:
        p = subprocess.run(ordre, input=(entrada or "").encode(), cwd=carpeta, env=env, timeout=limit,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
        return p.stdout.decode("utf-8", "replace")[:20000], p.stderr.decode("utf-8", "replace")[:4000], p.returncode
    except subprocess.TimeoutExpired:
        return "", f"Temps esgotat: ha passat de {limit} segons.", 124


def amagada(prova, be):
    mostra = prova.get("display", "SHOW")
    return mostra == "HIDE" or (mostra == "HIDE_IF_FAIL" and not be) or (mostra == "HIDE_IF_SUCCEED" and be)


def corregeix(fa_prova):
    """Passa totes les proves amb fa_prova(prova) -> (sortida, errors) i fa la taula."""
    files, total, punts, ocultes = [["iscorrect", "Prova", "Entrada", "Esperat", "Obtingut", "ishidden"]], 0.0, 0.0, 0
    tapa = False
    for prova in PROVES:
        sortida, errors = fa_prova(prova)
        be = neteja(sortida) == neteja(prova.get("expected"))
        obtingut = neteja(sortida)
        if not be and errors.strip():
            obtingut = (obtingut + "\n\n[errors]\n" + errors.strip()).strip()
        oculta = amagada(prova, be) or tapa
        if not be and str(prova.get("hiderestiffail", "0")) == "1":
            tapa = True
        pes = float(prova.get("mark") or 1)
        total += pes
        punts += pes if be else 0
        ocultes += 1 if oculta and not be else 0
        files.append([1 if be else 0, prova.get("testcode") or "", prova.get("stdin") or "", neteja(prova.get("expected")),
                      obtingut, 1 if oculta else 0])
    if not any(f[2] for f in files[1:]):      # sense entrada, sobra la columna
        files = [f[:2] + f[3:] for f in files]
    fraccio = punts / total if total else 0
    if TOT_O_RES and fraccio < 1:
        fraccio = 0.0
    peu = avis("Falla alguna prova oculta: pensa en els casos que l'enunciat no posa d'exemple.") if ocultes else None
    acaba(fraccio, testresults=files, epiloguehtml=peu, showdifferences=None)
# --- Final de la part comuna ---
