#!/usr/bin/env python3
"""Fa els fitxers XML per importar al Moodle a partir dels tipus (tipus/) i de les preguntes (banc/*.yml).

Ús: python3 eines/construeix.py [--banc CARPETA] [--desti CARPETA] [--arrel NOM] [--llavor TEXT]
Amb --llavor, la base oculta de SQL va adjunta a cada pregunta i es genera amb aquella llavor.
"""
import argparse
import base64
import json
import pathlib
import subprocess
import sys
from xml.sax.saxutils import escape

import markdown
import yaml

ARREL = pathlib.Path(__file__).resolve().parent.parent
PRECHECK = {"cap": 0, "buit": 1, "exemples": 2, "seleccionades": 3, "totes": 4}
VISIBLE = {"exemple": "SHOW", "mostra": "SHOW", "oculta": "HIDE", "oculta-si-falla": "HIDE_IF_FAIL"}
DADES = ARREL / "tipus" / "dades"

TIPUS = {
    "bash_docent": {"titol": "Bash: script, funció o ordre", "ace": "sh", "temps": 40, "memoria": 400, "fitxers": []},
    "sql_docent": {"titol": "SQL amb una base visible i una d'oculta", "ace": "sql", "temps": 20, "memoria": 500,
                   "fitxers": ["exemple.sql", "oculta.sql"]},
    "powershell_docent": {"titol": "PowerShell 7: script, funció o ordre", "ace": "powershell", "temps": 120, "memoria": 0,
                          "fitxers": [], "sandbox": {"numprocs": 200, "disklimit": 100}},
}


def text(valor):
    valor = "" if valor is None else str(valor)
    if any(c in valor for c in "<>&\n"):
        return "<![CDATA[" + valor.replace("]]>", "]]]]><![CDATA[>") + "]]>"
    return escape(valor)


def fitxer(nom, dades):
    return f'<file name="{escape(nom)}" path="/" encoding="base64">{base64.b64encode(dades).decode()}</file>'


def camp(nom, valor):
    return f"    <{nom}>{text(valor)}</{nom}>"


def a_html(md):
    return markdown.markdown(md, extensions=["fenced_code", "tables", "sane_lists"])


def categoria(cami):
    return f"""  <question type="category">
    <category><text>$course$/top/{escape(cami)}</text></category>
    <info format="html"><text></text></info>
  </question>"""


def pregunta(nom, html, camps, proves, fitxers, etiquetes=()):
    linies = ['  <question type="coderunner">', f"    <name><text>{text(nom)}</text></name>",
              f'    <questiontext format="html"><text>{text(html)}</text></questiontext>',
              '    <generalfeedback format="html"><text></text></generalfeedback>',
              "    <defaultgrade>1</defaultgrade>", "    <penalty>0</penalty>", "    <hidden>0</hidden>"]
    linies += [camp(k, v) for k, v in camps.items()]
    linies.append("    <testcases>")
    for p in proves:
        visible = p.get("visible", "mostra")
        linies.append(f'      <testcase testtype="0" useasexample="{int(visible == "exemple")}" '
                      f'hiderestiffail="{int(bool(p.get("talla")))}" mark="{float(p.get("punts", 1)):.7f}">')
        for xml, clau in (("testcode", "codi"), ("stdin", "entrada"), ("expected", "esperat"), ("extra", "extra")):
            linies.append(f"        <{xml}><text>{text(p.get(clau))}</text></{xml}>")
        linies.append(f"        <display><text>{VISIBLE[visible]}</text></display>\n      </testcase>")
    linies += ["      " + fitxer(n, d) for n, d in fitxers.items()]
    linies.append("    </testcases>")
    if etiquetes:
        linies.append("    <tags>" + "".join(f"<tag><text>{text(e)}</text></tag>" for e in etiquetes) + "</tags>")
    linies.append("  </question>")
    return "\n".join(linies)


def quiz(parts):
    return '<?xml version="1.0" encoding="UTF-8"?>\n<quiz>\n' + "\n".join(parts) + "\n</quiz>\n"


def plantilla(tipus):
    comu = (ARREL / "tipus" / "comu.py").read_text(encoding="utf-8")
    codi = (ARREL / "tipus" / f"{tipus}.py").read_text(encoding="utf-8")
    assert "#@@COMU@@" in codi
    return "\n".join(x for x in codi.replace("#@@COMU@@", comu).split("\n") if "--8<--" not in x)


def fes_tipus(arrel):
    parts = [categoria(f"{arrel}/Tipus propis")]
    for nom, t in TIPUS.items():
        descripcio = (ARREL / "tipus" / f"{nom}.py").read_text(encoding="utf-8").split('"""')[1]
        camps = {
            "coderunnertype": nom, "prototypetype": 2, "allornothing": 1, "penaltyregime": "0, 10, 20, ...",
            "precheck": 1, "hidecheck": 0, "showsource": 0, "answerboxlines": 12, "answerboxcolumns": 100,
            "answerpreload": "", "globalextra": "", "useace": 1, "resultcolumns": "", "template": plantilla(nom),
            "iscombinatortemplate": 1, "allowmultiplestdins": 1, "answer": "", "validateonsave": 0,
            "testsplitterre": "|#<ab@17943918#@>#\\n|ms", "language": "python3", "acelang": t["ace"], "sandbox": "",
            "grader": "TemplateGrader", "cputimelimitsecs": t["temps"], "memlimitmb": t["memoria"],
            "sandboxparams": json.dumps(t["sandbox"]) if "sandbox" in t else "", "templateparams": "",
            "hoisttemplateparams": 1, "extractcodefromjson": 1, "templateparamslang": "None", "templateparamsevalpertry": 0,
            "templateparamsevald": "", "twigall": 0, "uiplugin": "ace", "uiparameters": "", "attachments": 0,
            "attachmentsrequired": 0, "maxfilesize": 0, "filenamesregex": "", "filenamesexplain": "", "displayfeedback": 1,
            "giveupallowed": 0, "prototypeextra": "",
        }
        fitxers = {f: (DADES / f).read_bytes() for f in t["fitxers"]}
        parts.append(pregunta(f"PROTOTYPE_{nom}", f"<p><strong>{escape(t['titol'])}</strong></p><pre>{escape(descripcio)}</pre>",
                              camps, [], fitxers))
    return quiz(parts)


def fes_banc(cami, arrel, llavor):
    banc = yaml.safe_load(cami.read_text(encoding="utf-8"))
    parts, proves_mestre = [categoria(f"{arrel}/{banc['categoria']}")], []
    for i, p in enumerate(banc["preguntes"], 1):
        nom = f"{banc['prefix']}{i:02} · {p['nom']}"
        tipus = p.get("tipus", banc["tipus"])
        aleatoria, parametres = p.get("aleatoria"), p.get("parametres")
        if aleatoria and parametres:      # els paràmetres fixos s'afegeixen al JSON que fa Twig
            obert = aleatoria.rstrip()
            assert obert.endswith("}")
            aleatoria = obert[:-1].rstrip() + ", " + json.dumps(parametres, ensure_ascii=False)[1:]
        params = aleatoria or (json.dumps(parametres, ensure_ascii=False) if parametres else "")
        proves = p.get("proves") or [{"codi": "-- dues bases", "visible": "mostra"}]
        camps = {
            "coderunnertype": tipus, "prototypetype": 0, "allornothing": int(not p.get("parcial")),
            "penaltyregime": p.get("penalitzacio", banc.get("penalitzacio", "0, 10, 20, ...")),
            "precheck": PRECHECK[p.get("precheck", banc.get("precheck", "cap"))], "hidecheck": 0, "showsource": 0,
            "answerboxlines": p.get("files_resposta", banc.get("files_resposta", 12)), "answerboxcolumns": 100, "answerpreload": p.get("inici", ""),
            "globalextra": p.get("codi_forats", ""), "useace": "", "resultcolumns": "", "template": p.get("plantilla", ""),
            "iscombinatortemplate": 0 if p.get("plantilla") else "", "allowmultiplestdins": "", "answer": p["solucio"].rstrip("\n"),
            "validateonsave": 1, "testsplitterre": "", "language": "", "acelang": "", "sandbox": "", "grader": "",
            "cputimelimitsecs": "", "memlimitmb": "", "sandboxparams": "", "templateparams": params.strip(),
            "hoisttemplateparams": 1, "extractcodefromjson": 1, "templateparamslang": "twig" if aleatoria else "None",
            "templateparamsevalpertry": 0, "templateparamsevald": "", "twigall": int(bool(aleatoria)),
            "uiplugin": p.get("ui", ""), "uiparameters": "", "attachments": 0, "attachmentsrequired": 0, "maxfilesize": 0,
            "filenamesregex": "", "filenamesexplain": "", "displayfeedback": p.get("mostra", banc.get("mostra", 1)),
            "giveupallowed": 0, "prototypeextra": "",
        }
        fitxers = {n: (cami.parent / f).read_bytes() for n, f in (p.get("fitxers") or {}).items()}
        if tipus == "sql_docent" and llavor:
            fitxers["oculta.sql"] = oculta(llavor)
        parts.append(pregunta(nom, a_html(p["enunciat"]), camps, proves, fitxers, p.get("etiquetes", [])))
        proves_mestre.append({"nom": nom, "dolentes": [{"codi": d["codi"], "nota": d.get("nota", 0), "motiu": d["motiu"]}
                                                       for d in p["dolentes"]]})
    return quiz(parts), proves_mestre


def fes_cataleg(carpeta):
    linies = ["# A · Catàleg del banc", "", "Aquesta pàgina es genera sola a partir de les preguntes.", ""]
    for cami in (carpeta / f"{n}.yml" for n in ("python", "bash", "sql", "powershell")):
        banc = yaml.safe_load(cami.read_text(encoding="utf-8"))
        linies += [f"## {banc['categoria']}", "", f"Tipus `{banc['tipus']}` · [descarrega]"
                   f"(../descarregues/2-{cami.stem}.xml){{ download }} · [codi]"
                   f"(https://github.com/diegogonzalez48/CodeRunner-Docent/blob/main/banc/{cami.name})", "",
                   "| Codi | Pregunta | Temes | Respostes equivocades que ha de suspendre |", "| --- | --- | --- | --- |"]
        for i, p in enumerate(banc["preguntes"], 1):
            linies.append(f"| {banc['prefix']}{i:02} | {p['nom']} | {', '.join(p.get('etiquetes', []))} | "
                          f"{'; '.join(d['motiu'] for d in p['dolentes'])} |")
        linies.append("")
    (ARREL / "docs" / "annexos" / "cataleg.md").write_text("\n".join(linies), encoding="utf-8")


def oculta(llavor):
    dades = subprocess.run([sys.executable, str(DADES / "genera.py"), str(llavor)], check=True, capture_output=True).stdout
    return (DADES / "esquema.sql").read_bytes() + b"\n" + dades


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--banc", type=pathlib.Path, default=ARREL / "banc")
    a.add_argument("--desti", type=pathlib.Path, default=ARREL / "docs" / "descarregues")
    a.add_argument("--arrel", default="CodeRunner-Docent")
    a.add_argument("--llavor")
    o = a.parse_args()
    o.desti.mkdir(parents=True, exist_ok=True)
    if o.banc.resolve() == (ARREL / "banc").resolve():
        (DADES / "exemple.sql").write_bytes((DADES / "esquema.sql").read_bytes() + b"\n" + (DADES / "dades.sql").read_bytes())
        (DADES / "oculta.sql").write_bytes(oculta("practica"))
        (o.desti / "1-tipus-propis.xml").write_text(fes_tipus(o.arrel), encoding="utf-8")
    tot = []
    for cami in sorted(o.banc.glob("*.yml")):
        xml, proves = fes_banc(cami, o.arrel, o.llavor)
        (o.desti / f"2-{cami.stem}.xml").write_text(xml, encoding="utf-8")
        tot += proves
        print(f"{cami.stem}: {len(proves)} preguntes")
    if o.banc.resolve() == (ARREL / "banc").resolve():
        fes_cataleg(o.banc)
    atacs = yaml.safe_load((ARREL / "proves" / "atacs.yml").read_text(encoding="utf-8"))
    (ARREL / "proves" / ".dolentes.json").write_text(json.dumps({"preguntes": tot, "atacs": atacs}, ensure_ascii=False, indent=1),
                                                     encoding="utf-8")


if __name__ == "__main__":
    main()
