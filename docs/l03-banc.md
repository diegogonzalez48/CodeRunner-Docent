# L3 · El banc del curs

!!! abstract "En 1 minut"
    Importa primer els **tipus propis** i després els llenguatges que vulguis. Queden en categories, a punt per posar-les en un qüestionari.

## Descarregar

| Ordre | Fitxer | Contingut | Cal al Jobe |
| --- | --- | --- | --- |
| **1r** | [1-tipus-propis.xml](descarregues/1-tipus-propis.xml){ download } | Els tipus de Bash, SQL i PowerShell | — |
| 2n | [2-python.xml](descarregues/2-python.xml){ download } | 10 preguntes | `python3` |
| 2n | [2-bash.xml](descarregues/2-bash.xml){ download } | 10 preguntes | `bash` |
| 2n | [2-sql.xml](descarregues/2-sql.xml){ download } | 10 preguntes | Res més: fa servir el SQLite de Python |
| 2n | [2-powershell.xml](descarregues/2-powershell.xml){ download } | 8 preguntes | `pwsh` ([com posar-lo](l08-bash-powershell.md#posar-powershell-al-jobe)) |

A l'[annex A](annexos/cataleg.md) hi ha la llista completa.

## Importar

=== "Moodle 5.3"
    1. Al curs, *Més → Bancs de preguntes* i crea un banc, per exemple «CodeRunner».
    2. Entra-hi i, al desplegable de dalt, tria **Importa**.
    3. **Format XML de Moodle**, tria el fitxer i prem **Importa**.

=== "Moodle 4.5"
    1. Al curs, *Més → Banc de preguntes* i, al desplegable, **Importa**.
    2. **Format XML de Moodle**, tria el fitxer i prem **Importa**.

![La pantalla d'importar](assets/captures/importa.png)

Deixa «Agafa la categoria del fitxer» marcat. Les preguntes queden a la categoria `CodeRunner-Docent`, amb una subcategoria per llenguatge:

![El banc, un cop importat](assets/captures/banc.png)

!!! warning "Importa els tipus només una vegada"
    Si un tipus hi és dues vegades, totes les seves preguntes deixen de funcionar amb l'error *missing or duplicate prototype*. Per actualitzar-lo,
    esborra primer l'antic.

## Qui veu els tipus propis?

| | On busca CodeRunner |
| --- | --- |
| **Moodle 5.3** | A tots els bancs **del curs** i als bancs compartits del sistema |
| **Moodle 4.5** | Al curs i a les categories de nivell superior |

La manera senzilla és importar els tipus a cada curs on els facis servir. Si ho han de fer molts docents, que l'administrador els posi al
banc del sistema.

## Organitzar un banc propi

- **Una categoria per exercici d'examen**, amb variants de dificultat semblant. Així el qüestionari en pot triar una a l'atzar.
- **Noms amb codi:** `BA05 · Fitxers amb espais al nom`.
- **Etiquetes** per tema: `bucles`, `registres`, `xarxes`.
- **Exporta'l** en XML de Moodle de tant en tant. Amb els tipus inclosos: sense el tipus, la pregunta no serveix.

## Comprovar tot un banc de cop

CodeRunner porta una eina que executa la teva solució de cada pregunta i diu quines fallen. Fes-la servir **abans de cada examen** i **després
d'actualitzar Jobe**:

```text
https://EL-TEU-MOODLE/question/type/coderunner/bulktestindex.php
```

## Comprova què has après

??? question "He importat `2-bash.xml` i les preguntes diuen que falta el prototipus. Què ha passat?"
    No hi ha el tipus `bash_docent`. Importa `1-tipus-propis.xml` al mateix curs.
