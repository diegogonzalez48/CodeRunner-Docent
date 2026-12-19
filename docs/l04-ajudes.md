# L4 · Ajudes i penalitzacions

!!! abstract "En 1 minut"
    CodeRunner sempre deixa tornar-ho a provar. Tu decideixes **què es veu** després de cada intent i **quant costa**.

## Dos botons

| Botó | Què fa | Resta nota? |
| --- | --- | --- |
| **Precomprovació** | Una revisió petita, sense nota | Mai |
| **Comprova** | Passa totes les proves i posa nota | Sí, si falla i hi ha penalització |

La precomprovació es tria a «Botons de tramesa»:

| Opció | Què revisa | Va bé per a |
| --- | --- | --- |
| *Buit* | Que el codi no tingui errors de sintaxi | Bash, PowerShell, SQL |
| *Exemples* | Les proves d'exemple | Python |
| *Seleccionades* | Les que marquis una per una | Casos especials |

Dona-la **sempre**, també als exàmens. Qui s'ha deixat un parèntesi no ha de perdre punts pel parèntesi.

![Tipus, botons i puntuació al formulari](assets/captures/edita-tipus.png)

## Les penalitzacions, amb nombres

El «Règim de penalització» és el tant per cent que es resta després de cada error. Això és el que passa en una pregunta de 10 punts, provat
als dos Moodle:

| Règim | Què fa l'alumne | Nota |
| --- | --- | --- |
| `0, 10, 20, ...` | Bona a la primera | **10** |
| `0, 10, 20, ...` | Una d'equivocada i la bona | **10** |
| `0, 10, 20, ...` | Dues d'equivocades i la bona | **9** |
| `25` | Una d'equivocada i la bona | **7,5** |
| Qualsevol | Prem dues vegades amb la **mateixa** resposta dolenta | Només compta una |
| Qualsevol | Tres precomprovacions i la bona | **10** |

| Per a | Règim recomanat |
| --- | --- |
| Practicar a classe | `0` |
| Entregues | `0, 10, 20, ...`: el primer error és gratis |
| Examen | `0, 25` o `0, 10, 20, ...` |

## Pistes que ajuden

La taula ja diu què s'esperava i què ha sortit. Quan falla una prova **oculta**, els tipus d'aquest curs ho diuen sense ensenyar-la:

![L'exemple passa, però falla una prova oculta](assets/captures/alumne-BA05-1.png)

I quan l'alumne ho arregla:

![Tot en verd](assets/captures/alumne-BA05-2.png)

Altres llocs on posar una pista:

- **L'enunciat:** «El nom pot tenir espais» ja diu on mirar.
- **Retroacció general:** l'explicació llarga, que es veu en acabar.
- **Amaga la resta si falla**, perquè l'alumne es concentri en el primer error.

## Demanar una manera de fer-ho

De vegades vols un bucle i no una altra cosa. Els tipus d'aquest curs tenen els paràmetres `requereix` i `prohibeix`, que s'escriuen a
«Paràmetres de la plantilla»:

```json
{"requereix": {"while\\s+(IFS=\\S*\\s+)?read": "L'enunciat demana un bucle «while read»."}}
```

A l'esquerra hi ha una expressió regular i a la dreta, el missatge. Fes-ho servir poc, i **digues-ho a l'enunciat**. És una revisió del text
del codi: no entén el programa.

## Comprova què has après

??? question "Un alumne escriu la resposta bona, no prem mai «Comprova» i entrega. Quina nota treu?"
    La completa. En entregar, Moodle corregeix el que hi hagi desat.

??? question "Un alumne té la pregunta en verd i després l'espatlla sense tornar a comprovar. Perd la nota?"
    No: li queda la millor nota que ja tenia.
