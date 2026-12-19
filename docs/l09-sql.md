# L9 · SQL amb dues bases

!!! abstract "En 1 minut"
    Amb `sql_docent` només escrius l'enunciat i **la teva consulta**. El tipus executa la teva i la de l'alumne en dues bases, una que es veu i una
    d'oculta, i en compara les files.

## Per què dues bases

Amb una sola base, `SELECT nom FROM empleats ORDER BY sou DESC LIMIT 1` sembla una bona manera de trobar el sou més alt. A la base oculta hi
ha un empat, i es veu que no ho és:

![La base d'exemple passa i l'oculta no](assets/captures/alumne-SQ06-1.png)

Tampoc no serveix copiar els resultats que es veuen. La pregunta sencera és això:

```yaml
--8<-- "banc/sql.yml:sou"
```

## Diferències amb el tipus `sql` de fàbrica

| | `sql` de fàbrica | `sql_docent` |
| --- | --- | --- |
| Compara | El text de la sortida | Les files |
| Si l'ordre no es demana | Suspèn si és diferent | L'accepta |
| Bases per pregunta | Una | Dues |
| Resultat esperat | L'escrius tu | Surt de la teva consulta |
| Executa | El programa `sqlite3`, que admet ordres pròpies com `.shell` | Només SQL, dins de Python, sense accés a fitxers |

## Fer-ne una

1. Tipus `sql_docent`, l'enunciat i la teva consulta a **Resposta**.
2. Al primer cas de prova, escriu-hi qualsevol cosa, per exemple `-- dues bases`. Moodle demana que n'hi hagi un, però no es fa servir.
3. A «Paràmetres de la plantilla», el que calgui:

| Paràmetre | Efecte |
| --- | --- |
| `{"ordre": true}` | L'ordre de les files compta |
| `{"noms": true}` | Els noms de les columnes han de ser els mateixos |
| `{"parcial": true}` | Mitja nota si les dades són bones i només falla l'ordre o els noms |
| `{"mira": "SELECT …"}` | Per a `UPDATE`, `DELETE` i `CREATE`: què s'ensenya després |
| `requereix`, `prohibeix` | Com a [L4](l04-ajudes.md#demanar-una-manera-de-fer-ho) |

Amb `mira` es comprova l'**efecte** i no el text. El cas oculte és que no s'hagi tocat res més:

```yaml
--8<-- "banc/sql.yml:tancar"
```

## La base de dades

El tipus porta la base de l'empresa fictícia del curs [SQL segur](https://diegogonzalez48.github.io/SQL-Segur/): `departaments`, `empleats`, `equips`,
`tiquets` i `accessos`. Ensenya'n l'[esquema](https://github.com/diegogonzalez48/CodeRunner-Docent/blob/main/tipus/dades/esquema.sql) a l'enunciat o en
una pàgina del curs: sense saber les taules no es pot respondre.

Per fer servir una altra base en una pregunta, adjunta-hi dos fitxers, `exemple.sql` i `oculta.sql`, amb els `CREATE TABLE` i els `INSERT`.

### Altres dades ocultes per a cada examen

Les dades ocultes del banc són públiques, com tot aquest repositori. Per a un examen, se'n generen unes altres a partir d'una **llavor**:

```bash
python3 tipus/dades/genera.py "una frase que no sàpiga ningú" > dades.sql
cat tipus/dades/esquema.sql dades.sql > oculta.sql
```

El generador hi posa a propòsit el que fa caure les consultes mal fetes: `NULL`, empats, un departament buit, un nom amb apòstrof. A
[L10](l10-examen.md#les-preguntes-en-un-repositori-privat) hi ha un guió que ho fa tot sol.

## Els límits

- És **SQLite**. Per a `SELECT`, canvis, vistes i `GROUP BY` va bé, però no té usuaris ni permisos, i el tractament de dates és diferent del de PostgreSQL i
  MariaDB. Pregunta coses que siguin iguals als tres.
- Rols, permisos per fila, còpies i replicació: examen pràctic en una màquina virtual.
- Una consulta es talla als **3 segons** o a les 5000 files.

## Comprova què has après

??? question "Per què `SELECT e.nom, d.nom FROM empleats e, departaments d` no penja el servidor?"
    Perquè hi ha límit de files i de temps. A més, la resposta que rep l'alumne ja li diu quantes files s'esperaven i quantes n'han sortit.
