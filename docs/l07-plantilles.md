# L7 · Plantilles

!!! abstract "En 1 minut"
    Una **plantilla** és el programa que s'envia a Jobe, amb forats on van la resposta i les proves. Si l'entens, pots corregir qualsevol cosa
    que es pugui executar.

## Veure-la

En una pregunta, marca **Personalitza**. La del tipus `python3` és, resumida:

```twig
{{ STUDENT_ANSWER }}

{% for TEST in TESTCASES %}
{{ TEST.testcode }}
print(SEPARATOR)
{% endfor %}
```

Primer, la resposta de l'alumne. Després, les proves, una darrere l'altra. Els `{{ }}` s'omplen amb **Twig**, un llenguatge de plantilles.

| Forat | Què conté |
| --- | --- |
| `STUDENT_ANSWER` | El que ha escrit l'alumne |
| `TEST.testcode`, `TEST.stdin`, `TEST.expected`, `TEST.extra` | Els camps del cas de prova |
| `QUESTION.answer` | La teva solució |
| `QUESTION.parameters` | Els paràmetres de la plantilla |
| `IS_PRECHECK` | 1 si ha premut «Precomprovació» |

Per veure el programa complet que s'envia, marca **Depuració de la plantilla** i previsualitza. **Desmarca-ho després:** l'alumnat també ho
veuria.

## Una plantilla, dues maneres

| | Una execució per prova | Combinada |
| --- | --- | --- |
| **Variable** | `TEST` | `TESTCASES`, totes alhora |
| **Velocitat** | Lenta: cada prova és un viatge a Jobe | Ràpida: un sol viatge |
| **Per a** | Començar | Exàmens amb molta gent |

## Corregir amb codi propi

Amb el qualificador **TemplateGrader**, la plantilla posa la nota ella mateixa. Ha d'escriure un JSON:

```python
import json
resposta = """{{ STUDENT_ANSWER | e('py') }}"""
linies = resposta.strip().split("\n")
nota = 1 if len(linies) == 5 else 0
print(json.dumps({"fraction": nota, "got": f"Has escrit {len(linies)} línies"}))
```

`fraction` va de 0 a 1. Si la plantilla és combinada, també pot tornar una taula pròpia (`testresults`) i text abans i després.

!!! danger "🔒 Seguretat: el `e('py')` no és opcional"
    Sense el filtre, una resposta que contingui `"""` tanca la cadena, i la resta s'executa **dins del teu corrector**. L'alumne es podria posar la
    nota que volgués. Amb `| json_encode | e('py')` i `json.loads`, com fan els tipus del curs, no hi ha cap text que se n'escapi.

## Fer-ne un tipus

Personalitzar una pregunta en fa una còpia que ja no s'actualitza. Si la vols fer servir més d'un cop, fes-ne un **tipus**:

1. A la personalització avançada, *Prototipatge → Fes servir com a prototipus*: sí.
2. Posa-li un nom de tipus, per exemple `bash_docent`, i anomena la pregunta `PROTOTYPE_bash_docent`.
3. Guarda'l en una categoria a part.

A partir d'aquí, surt a la llista de tipus. Si arregles el tipus, s'arreglen totes les preguntes que en surten.

## Comprova què has après

??? question "Quan val la pena fer una plantilla pròpia?"
    Quan comparar text no és prou: si hi ha més d'una resposta bona, si cal preparar fitxers o si l'eina no és un llenguatge de Jobe. Abans,
    mira si ho resol un paràmetre dels tipus que ja tens.
