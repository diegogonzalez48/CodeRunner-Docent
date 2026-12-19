"""Tipus «sql_docent»: compara la consulta de l'alumne amb la del docent en dues bases.

La solució és el camp Resposta de la pregunta. No calen resultats esperats: n'hi ha prou amb una prova buida.
Les bases surten dels fitxers exemple.sql (visible) i oculta.sql (oculta), adjunts al tipus o a la pregunta.
Paràmetres:
  ordre     true si l'ordre de les files compta
  noms      true si els noms de les columnes han de coincidir
  mira      consulta que ensenya com ha quedat la base, quan la resposta la modifica (UPDATE, INSERT, CREATE…)
  parcial   true per donar mitja nota si les files són bones però l'ordre o els noms no
  requereix, prohibeix   expressió regular → missatge
No s'executa cap programa: tot passa dins de SQLite, en memòria i sense accés a fitxers.
"""
#@@COMU@@

import sqlite3, time
from collections import Counter

SOLUCIO = json.loads("""{{ QUESTION.answer | json_encode | e('py') }}""")
MAX_FILES, LIMIT = 5000, 3
BASES = [(n, open(n, encoding="utf-8").read()) for n in ("exemple.sql", "oculta.sql") if os.path.exists(n)]
if not BASES:
    acaba(0, prologuehtml=avis("Falta el fitxer exemple.sql. Avisa el docent."))
NEGATS = {sqlite3.SQLITE_ATTACH, sqlite3.SQLITE_DETACH, sqlite3.SQLITE_PRAGMA}


def instruccions(text):
    """Separa les instruccions per «;», tenint en compte cometes, comentaris i disparadors."""
    tros, llista = "", []
    for part in re.split(r"(;)", text):
        tros += part
        if part == ";" and sqlite3.complete_statement(tros):
            llista.append(tros)
            tros = ""
    llista.append(tros)
    return [x for x in llista if re.sub(r"--[^\n]*|/\*.*?\*/|[\s;]", "", x, flags=re.S)]


class Resultat:
    def __init__(self, columnes, files):
        self.columnes, self.files = columnes, files


def normal(v):
    if isinstance(v, float):
        v = round(v, 4)
        return int(v) if v == int(v) else v
    return v


def consulta(esquema, sql, resposta):
    con = sqlite3.connect(":memory:", isolation_level=None)
    con.executescript(esquema)
    con.execute("PRAGMA foreign_keys = ON")
    final = time.monotonic() + LIMIT
    con.set_progress_handler(lambda: 1 if time.monotonic() > final else 0, 10000)
    # Les dades binàries i els textos gegants tampoc no han de poder omplir la memòria.
    con.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, 1_000_000)
    if resposta:
        con.set_authorizer(lambda accio, a, b, c, d: sqlite3.SQLITE_DENY if accio in NEGATS else sqlite3.SQLITE_OK)
    resultat = Resultat([], [])
    for s in instruccions(sql):
        cur = con.execute(s)
        if cur.description:
            files = cur.fetchmany(MAX_FILES + 1)
            if len(files) > MAX_FILES:
                raise ValueError(f"Surten més de {MAX_FILES} files. Falta alguna condició que relacioni les taules?")
            resultat = Resultat([c[0] for c in cur.description], [tuple(normal(v) for v in f) for f in files])
    if PARAMS.get("mira"):
        cur = con.execute(PARAMS["mira"])
        resultat = Resultat([c[0] for c in cur.description], [tuple(normal(v) for v in f) for f in cur.fetchall()])
    return resultat


def taula(r, maxim=15):
    if not r.columnes:
        return "<em>Cap resultat</em>"
    cel = lambda v: "<em>NULL</em>" if v is None else html.escape(str(v))
    cap = "".join(f"<th>{html.escape(c)}</th>" for c in r.columnes)
    cos = "".join("<tr>" + "".join(f"<td>{cel(v)}</td>" for v in f) + "</tr>" for f in r.files[:maxim])
    peu = f"<p>… {len(r.files)} files en total</p>" if len(r.files) > maxim else ""
    return f'<table class="table table-sm table-bordered"><thead><tr>{cap}</tr></thead><tbody>{cos}</tbody></table>{peu}'


def compara(bo, seu):
    """Torna (nota, motiu)."""
    mig = 0.5 if PARAMS.get("parcial") else 0.0
    if len(bo.columnes) != len(seu.columnes):
        return 0.0, f"S'esperaven {len(bo.columnes)} columnes i n'hi ha {len(seu.columnes)}."
    if Counter(bo.files) != Counter(seu.files):
        if len(bo.files) != len(seu.files):
            return 0.0, f"S'esperaven {len(bo.files)} files i n'hi ha {len(seu.files)}."
        return 0.0, "El nombre de files és bo, però els valors no."
    if PARAMS.get("ordre") and bo.files != seu.files:
        return mig, "Les files són bones, però no surten en l'ordre demanat."
    if PARAMS.get("noms") and [c.lower() for c in bo.columnes] != [c.lower() for c in seu.columnes]:
        return mig, "Les dades són bones, però els noms de les columnes no són els demanats."
    return 1.0, "Correcte"


falten = condicions(sense_comentaris(RESPOSTA, "--"))
if falten:
    acaba(0, prologuehtml=avis("\n".join(falten)))
if not instruccions(RESPOSTA):
    acaba(0, prologuehtml=avis("No hi ha cap instrucció SQL."))

files, notes = [["iscorrect", "Base", "Esperat", "Obtingut", "Comentari"]], []
for i, (nom, esquema) in enumerate(BASES):
    visible = i == 0
    try:
        bo = consulta(esquema, SOLUCIO, False)
    except Exception as e:
        acaba(0, prologuehtml=avis("La solució del docent falla. Avisa'l."), instructorhtml=avis(f"{nom}: {e}"))
    try:
        seu = consulta(esquema, RESPOSTA, True)
    except (sqlite3.Error, sqlite3.Warning, ValueError) as e:
        text = str(e)
        if text == "interrupted":
            text = f"La consulta ha trigat més de {LIMIT} segons."
        elif "not authorized" in text:
            text = "Aquesta instrucció no està permesa a la pregunta."
        acaba(0, prologuehtml=avis("La consulta dona un error:\n" + text))
    if PRECHECK:
        acaba(1, prologuehtml=avis("La consulta s'executa sense errors. Encara no s'ha comprovat el resultat."))
    nota, motiu = compara(bo, seu)
    notes.append(nota)
    if visible:
        files.append([1 if nota == 1 else 0, "D'exemple", taula(bo), taula(seu), html.escape(motiu)])
    else:
        files.append([1 if nota == 1 else 0, "Oculta", "<em>No es mostra</em>", "<em>No es mostra</em>",
                      "Correcte" if nota == 1 else "Amb unes altres dades la consulta no dona el resultat correcte."])
acaba(min(notes), testresults=files, columnformats=["%s", "%h", "%h", "%h"])
