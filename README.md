# CodeRunner per a docents

**🌐 Web: <https://diegogonzalez48.github.io/CodeRunner-Docent/>**

Curs per fer preguntes i exàmens de programació que **es corregeixen sols** amb Moodle, CodeRunner i Jobe. Porta un banc de **38 preguntes** per importar i tres
tipus de pregunta propis: **Bash**, **PowerShell** i **SQL amb dues bases**.

| Carpeta | Contingut |
| --- | --- |
| [`docs/`](docs/index.md) | Les 14 lliçons i els annexos |
| [`docs/descarregues/`](docs/descarregues) | Els XML per importar al Moodle. Primer, `1-tipus-propis.xml` |
| [`banc/`](banc) | Les preguntes en text, amb la solució i les respostes equivocades que han de suspendre |
| [`tipus/`](tipus) | El codi que corregeix |
| [`proves/`](proves) | Les proves automàtiques |

## Canviar el banc

```bash
pip install -r requirements.txt
python3 eines/construeix.py        # refà els XML i el catàleg
```

## Proves

`proves/laboratori.sh 4.5` (o `5.3`) munta un Jobe, un Moodle i un PostgreSQL d'un sol ús, importa el banc i comprova que:

- cada solució dona un 10, i cada resposta equivocada, la nota prevista;
- una colla de trampes no se'n surten (`proves/atacs.yml`);
- les penalitzacions i les entregues funcionen com diu el curs.

Només s'ha d'executar en una màquina d'un sol ús: instal·la Apache i Jobe al sistema.

**Provat el 19/12/2026** amb Moodle 4.5.17 i 5.3.2, CodeRunner 5.10.11, Jobe 2.2.24 a Ubuntu 26.04 i PowerShell 7.6.11. **No provat:** Safe Exam Browser, la càrrega
d'una classe sencera ni la requalificació des del navegador.

Les preguntes d'examen no són aquí: aquest repositori és públic.

## Manteniment

| Component | Versió | Fi de suport |
| --- | --- | --- |
| Moodle | 4.5 LTS i 5.3 LTS | Octubre de 2027 i octubre de 2029 |
| CodeRunner, Jobe | 5.10.11 i 2.2.24, fixats a `proves.yml` | — (actualització manual) |
| PowerShell | 7.6 LTS | 14/11/2028 |
| Zensical | 0.1.5 (beta, MIT) | — |

- `proves.yml`: a cada canvi i l'1 de cada mes. `auditoria.yml`: `pip-audit`, ShellCheck i enllaços. `captures.yml`: a mà. Dependabot, cada dilluns.

## Llicència

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca)
