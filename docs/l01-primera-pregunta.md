# L1 · La primera pregunta

!!! abstract "En 1 minut"
    Una pregunta necessita quatre coses: un **tipus**, un **enunciat**, uns **casos de prova** i una **resposta** teva que els passi tots.

## Crear-la

=== "Moodle 5.3"
    Al curs, *Més → Bancs de preguntes*. Entra en un banc, o crea'n un, i prem **Crea una pregunta nova… → CodeRunner**.

=== "Moodle 4.5"
    Al curs, *Més → Banc de preguntes → Crea una pregunta nova… → CodeRunner*.

1. **Tipus de pregunta:** `python3`.
2. **Nom de la pregunta:** `Doble`. L'alumnat no el veu durant el qüestionari.
3. **Text de la pregunta:**

    > Escriu una funció `doble(n)` que **retorni** el doble de `n`.

4. **Resposta**, una solució teva:

    ```python
    def doble(n):
        return n * 2
    ```

5. **Casos de prova:**

    | Cas de prova | Resultat esperat | Fes servir com a exemple | Mostra |
    | --- | --- | --- | --- |
    | `print(doble(4))` | `8` | Sí | Mostra |
    | `print(doble(0))` | `0` | No | Mostra |
    | `print(doble(-3))` | `-6` | No | Amaga |

6. Marca **Valida en desar** i desa.

Amb «Valida en desar», CodeRunner corregeix la teva resposta abans de guardar. Si no passa les proves, t'ho diu i et deixa arreglar-ho.
**No ho desmarquis mai:** és la manera més barata de no posar una pregunta trencada en un examen.

![Els casos de prova al formulari](assets/captures/edita-proves.png)

## Provar-la com un alumne

A la llista del banc, *Edita → Previsualitza*. Prova-hi **tres** respostes, no una:

1. La teva solució: ha de sortir tot en verd.
2. Una que sigui gairebé bona. Aquí, `print(n * 2)` en lloc de `return n * 2`.
3. Una de tramposa: `return 8`, que encerta només l'exemple.

Si la segona o la tercera passen, falten proves.

## Errors típics

| Símptoma | Causa | Solució |
| --- | --- | --- |
| Surt `None` a la taula | La funció imprimeix i el cas també fa `print` | És un error de l'alumne: digues clarament a l'enunciat **retorna** o **escriu** |
| Cap resposta no passa | Hi ha un missatge dins de `input("…")`, que també surt | Digues a l'enunciat que no hi hagi cap text de més |
| *missing or duplicate prototype* | Falta el tipus de pregunta, o hi és dues vegades | Vegeu [Problemes](annexos/problemes.md) |

## Comprova què has après

??? question "Per què el tercer cas és ocult?"
    Perquè qui copiï els resultats visibles no en tingui prou. L'alumne sap que n'hi ha d'ocults, però no veu quins són.
