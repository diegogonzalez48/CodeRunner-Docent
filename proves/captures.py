#!/usr/bin/env python3
"""Fa les captures del web en un Moodle de proves. Ús: captures.py URL DADES.json CARPETA"""
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

URL, DADES, DESTI = sys.argv[1], json.loads(sys.argv[2]), pathlib.Path(sys.argv[3])
DESTI.mkdir(parents=True, exist_ok=True)
CLAU = "Lab-local-1"      # contrasenya del Moodle d'un sol ús
RESPOSTES = {
    "PY06": ['COMUNES = {"password", "123456789012", "contrasenya1", "administrador"}\n\ndef problemes(contrasenya):\n    return ["curta"] if len(contrasenya) < 12 else []'],
    "BA05": ["for f in $(ls *.conf); do\n    mv $f $f.bak\ndone", 'for f in *.conf; do\n    [[ -e $f ]] || continue\n    mv -- "$f" "$f.bak"\ndone'],
    "SQ06": ["SELECT nom FROM empleats ORDER BY sou DESC LIMIT 1;"],
}


def entra(nav, usuari):
    p = nav.new_context(viewport={"width": 1280, "height": 2600}, locale="ca-ES").new_page()
    p.goto(f"{URL}/login/index.php")
    p.fill("#username", usuari)
    p.fill("#password", CLAU)
    p.click("#loginbtn")
    p.wait_for_load_state("networkidle")
    p.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');"
                      "s.textContent='[data-region=\"user-tour\"],.modal-backdrop,.navbar.fixed-top,.stickyfooter,#page-footer,.btn-footer-popover,[data-flexitour],.toast-wrapper{display:none!important}';document.head.append(s)})")
    return p


def retalla(p, selector, nom, alt=None):
    p.keyboard.press("Escape")
    caixa = p.locator(selector).first
    caixa.scroll_into_view_if_needed()
    p.wait_for_timeout(400)
    b = caixa.bounding_box()
    p.screenshot(path=DESTI / f"{nom}.png", full_page=False,
                 clip={"x": b["x"], "y": b["y"], "width": b["width"], "height": min(b["height"], alt or 1400)})
    print(nom)


def escriu(p, codi):
    p.evaluate("""codi => { const e = document.querySelector('.ace_editor'); ace.edit(e).setValue(codi, -1); }""", codi)


with sync_playwright() as pw:
    nav = pw.chromium.launch()
    d = entra(nav, "admin")
    d.goto(f"{URL}/admin/settings.php?section=qtypesettingcoderunner")
    d.wait_for_load_state("networkidle")
    retalla(d, "#adminsettings", "ajustos", 760)

    cont = f"cmid={DADES['banc']}" if DADES["banc"] else f"courseid={DADES['curs']}"
    d.goto(f"{URL}/question/bank/importquestions/import.php?{cont}")
    retalla(d, "form.mform", "importa")
    d.goto(f"{URL}/question/edit.php?{cont}&cat={DADES['categoria']}")
    d.wait_for_load_state("networkidle")
    retalla(d, "#region-main", "banc")
    d.goto(f"{URL}/question/bank/editquestion/question.php?{cont}&id={DADES['preguntes']['PY06']}&returnurl=/")
    d.wait_for_load_state("networkidle")
    d.wait_for_timeout(1500)
    for sel, nom in (("#id_questiontypeheader", "edita-tipus"), ("#id_testcasehdr", "edita-proves")):
        if d.locator(sel).count():
            if d.locator(f"{sel} a[aria-expanded=false]").count():
                d.locator(f"{sel} a[aria-expanded=false]").first.click()
                d.wait_for_timeout(600)
            retalla(d, sel, nom, 820)
        else:
            print("no hi és", sel, d.eval_on_selector_all("fieldset[id]", "x => x.map(e => e.id)"))

    a = entra(nav, DADES["alumne"])
    a.goto(f"{URL}/mod/quiz/view.php?id={DADES['quiz']}")
    a.locator("form[action*=startattempt] button, form[action*=startattempt] input[type=submit]").first.click()
    a.wait_for_load_state("networkidle")
    for pregunta, respostes in RESPOSTES.items():
        for i, codi in enumerate(respostes):
            a.wait_for_selector(".ace_editor")
            a.wait_for_timeout(800)
            escriu(a, codi)
            a.locator("[name$='_-submit']").first.click()
            a.wait_for_load_state("networkidle")
            a.wait_for_timeout(1200)
            retalla(a, ".que.coderunner", f"alumne-{pregunta}-{i + 1}")
        a.locator("[name=next]").first.click()
        a.wait_for_load_state("networkidle")
    a.goto(f"{URL}/mod/quiz/view.php?id={DADES['quiz']}")
    d.goto(f"{URL}/course/modedit.php?update={DADES['quiz']}&return=0")
    d.wait_for_load_state("networkidle")
    for sel, nom in (("#id_interactionhdr", "examen-comportament"), ("#id_reviewoptionshdr", "examen-revisio")):
        if d.locator(f"{sel} a[aria-expanded=false]").count():
            d.locator(f"{sel} a[aria-expanded=false]").first.click()
            d.wait_for_timeout(600)
        retalla(d, sel, nom)
    nav.close()
