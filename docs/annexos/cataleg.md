# A · Catàleg del banc

Aquesta pàgina es genera sola a partir de les preguntes.

## Python

Tipus `python3` · [descarrega](../descarregues/2-python.xml){ download } · [codi](https://github.com/diegogonzalez48/CodeRunner-Docent/blob/main/banc/python.yml)

| Codi | Pregunta | Temes | Respostes equivocades que ha de suspendre |
| --- | --- | --- | --- |
| PY01 | Doble | funcions, inicial | imprimeix en lloc de retornar; copia el resultat de l'exemple |
| PY02 | Port vàlid | condicions, xarxes | es deixa els extrems |
| PY03 | Programa que llegeix del teclat | entrada, programa | el text de input() també surt al resultat |
| PY04 | Comptar errors d'un registre | bucles, textos, registres | no té en compte les minúscules; compta paraules i no línies |
| PY05 | Adreça privada | xarxes, biblioteques | la xarxa 172 no és tota privada i no valida |
| PY06 | Contrasenya forta (nota parcial) | condicions, seguretat, nota-parcial | només en mira un: 4 punts de 10 |
| PY07 | Arregla el codi | depurar, bucles | no treu els repetits |
| PY08 | Omple els forats | forats, fitxers | compta les línies buides |
| PY09 | Xifratge de Cèsar (diferent per a cada alumne) | aleatòria, xifratge | no torna a la a ni respecta els espais |
| PY10 | Intents fallits per IP (fitxer adjunt) | fitxers, diccionaris, registres | escriu el resultat de l'exemple |

## Bash

Tipus `bash_docent` · [descarrega](../descarregues/2-bash.xml){ download } · [codi](https://github.com/diegogonzalez48/CodeRunner-Docent/blob/main/banc/bash.yml)

| Codi | Pregunta | Temes | Respostes equivocades que ha de suspendre |
| --- | --- | --- | --- |
| BA01 | Saluda | arguments, inicial | sense cometes es perd l'espai doble |
| BA02 | Comprovar els arguments | arguments, codis-de-sortida | l'avís surt per la sortida normal |
| BA03 | Comptar línies d'un registre | grep, registres, ordre | escriu el resultat de l'exemple; compta aparicions i no línies |
| BA04 | Sumar el que arriba per l'entrada | bucles, entrada | resultat bo, però sense el bucle que es demana |
| BA05 | Fitxers amb espais al nom | bucles, fitxers, cometes | falla amb espais i quan no n'hi ha cap |
| BA06 | Funció que valida una IPv4 | funcions, validar, xarxes | no tanca l'expressió ni mira el 255 |
| BA07 | Les IP que més fallen | tuberies, registres, nota-parcial | amb «invalid user» la columna és una altra |
| BA08 | Permisos perillosos | find, permisos, seguretat | només troba un permís exacte |
| BA09 | Còpia comprovada | fitxers, seguretat, codis-de-sortida | trepitja el destí |
| BA10 | Ports en ús (diferent per a cada alumne) | aleatòria, awk, xarxes | també troba el port acabat en 0 |

## SQL

Tipus `sql_docent` · [descarrega](../descarregues/2-sql.xml){ download } · [codi](https://github.com/diegogonzalez48/CodeRunner-Docent/blob/main/banc/sql.yml)

| Codi | Pregunta | Temes | Respostes equivocades que ha de suspendre |
| --- | --- | --- | --- |
| SQ01 | Sous alts | select, inicial | no ordena; només serveix per a les dades d'exemple |
| SQ02 | Qui no té departament | select, null | res no és igual a NULL |
| SQ03 | Cada empleat amb el seu departament | join, null | es perden els que no en tenen; barreja totes les files |
| SQ04 | Empleats per departament | group-by, join | el departament buit surt amb un 1; bones dades, mal nom de columna: mitja nota |
| SQ05 | Qui obre més tiquets | group-by, having | es deixa els que en tenen dos |
| SQ06 | El sou més alt | subconsultes | si hi ha empat, només en surt un |
| SQ07 | Tancar tiquets antics | update | canvia la data dels que ja eren tancats; sense WHERE |
| SQ08 | Esborrar els accessos d'una xarxa | delete | també esborra els errors |
| SQ09 | Vista sense dades privades | vistes, seguretat | ensenya el sou |
| SQ10 | IP sospitoses (diferent per a cada alumne) | aleatòria, group-by, registres | compta també els accessos bons |

## PowerShell

Tipus `powershell_docent` · [descarrega](../descarregues/2-powershell.xml){ download } · [codi](https://github.com/diegogonzalez48/CodeRunner-Docent/blob/main/banc/powershell.yml)

| Codi | Pregunta | Temes | Respostes equivocades que ha de suspendre |
| --- | --- | --- | --- |
| PS01 | Funció amb paràmetre | funcions, inicial | escriu a la pantalla, però no torna res |
| PS02 | Validar un paràmetre | funcions, validar, xarxes | el límit no és el que es demana |
| PS03 | Filtrar objectes | objectes, canalització | sense process només veu l'últim |
| PS04 | Llegir un CSV | fitxers, csv | depèn de l'ordre de les columnes |
| PS05 | Capturar un error | errors | sense -ErrorAction Stop el catch no s'activa |
| PS06 | Errors per IP | registres, expressions-regulars | la columna canvia amb «invalid user» |
| PS07 | Comprovar l'empremta d'un fitxer | fitxers, seguretat | distingeix majúscules |
| PS08 | Processos grans (diferent per a cada alumne) | aleatòria, objectes | inclou el límit |
