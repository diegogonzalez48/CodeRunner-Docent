# L6 · Diferent per a cada alumne

!!! abstract "En 1 minut"
    Hi ha dues maneres: posar **variants** en una categoria i que el qüestionari en triï una, o fer que **la mateixa pregunta** canviï els
    nombres. La primera és més fàcil i és la recomanada per a exàmens.

## Variants a l'atzar

1. Crea una categoria per exercici: `Examen/E1 · Bash`.
2. Posa-hi dues o tres preguntes de dificultat semblant.
3. Al qüestionari, *Afegeix → una pregunta aleatòria* i tria la categoria.

## Nombres que canvien

La pregunta **PY09** demana xifrar un text avançant un nombre de lletres diferent per a cada persona. A «Paràmetres de la plantilla»:

```twig
{{- set_random_seed(STUDENT.id) -}}
{ "salt": {{ 3 + random(9) }} }
```

I al formulari:

| Camp | Valor |
| --- | --- |
| **Preprocessador** | Twig |
| **Aplica Twig a tot** | Marcat |
| **Eleva els paràmetres de la plantilla** | Marcat |

Després, `{{ salt }}` es pot fer servir a l'enunciat, a les proves i a la resposta.

| Expressió | Dona |
| --- | --- |
| `random(9)` | Un nombre de 0 a 9, **els dos inclosos** |
| `random([22, 80, 443])` | Un de la llista |
| `set_random_seed(STUDENT.id)` | Que la mateixa persona vegi sempre el mateix |

Amb la primera línia, tornar a obrir la pregunta no en canvia les dades. Provat amb 12 alumnes: 7 variants, i cap alumne en va veure dues.

!!! tip "Escriu la primera línia al final"
    Mentre fas la pregunta, deixa-la sense la llavor i previsualitza-la unes quantes vegades, per veure diverses variants.

## Errors típics

| Símptoma | Causa | Solució |
| --- | --- | --- |
| Error de Twig en una pregunta de Bash | `${#var}` conté `{#`, que per a Twig és un comentari | `{% verbatim %}…{% endverbatim %}` al voltant, o variants a l'atzar |
| Notes a zero després de requalificar | Has canviat els paràmetres amb el qüestionari començat | **No els toquis** un cop algú ha començat: canviarien les dades de la seva pregunta |
| Uns alumnes s'han queixat que els ha tocat la difícil | Les variants no són iguals | Prova-les totes tu mateix, amb el rellotge a la mà |

## 🔒 Seguretat

!!! danger "`random` no és secret"
    La variant depèn de l'identificador de l'alumne. Va bé perquè dues persones de costat no tinguin la mateixa resposta, però no per
    amagar res.

## Comprova què has après

??? question "Vull un port a l'atzar entre 8000 i 8099. Com ho escric?"
    `8000 + random(99)`: de 0 a 99, els dos inclosos.
