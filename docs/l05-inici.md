# L5 · Codi inicial, forats i fitxers

!!! abstract "En 1 minut"
    No cal començar sempre amb la caixa buida. Pots donar un esquelet, un programa amb errors, un text amb forats o un fitxer de dades.

## Codi inicial

El que escriguis a «Contingut precarregat del quadre de resposta» surt a la caixa, i l'alumne té un botó per tornar-hi. Serveix per a tres exercicis:

| Exercici | Què hi poses |
| --- | --- |
| **Completar** | La capçalera de la funció i un comentari |
| **Arreglar** (PY07) | Un programa que sembla bo, amb un o dos errors |
| **Millorar** | Un programa que funciona, però insegur o lent |

Arreglar codi és un dels millors exercicis per a ASIX: s'assembla a la feina de debò i és més difícil de copiar.

## Omplir forats

Amb la interfície **ace_gapfiller**, l'alumne només pot escriure als buits. Cada buit es marca així:

```text
with {[6-10]}(nom, encoding="utf-8") as f:
```

Els nombres són l'amplada inicial i la màxima. La resposta arriba com una llista, i per això cal una petita plantilla que torni a posar cada text
al seu lloc. La pregunta **PY08** ja la porta feta: duplica-la i canvia'n el codi i les proves.

## Fitxers adjunts

| Vull | Com |
| --- | --- |
| Un fitxer igual per a totes les proves | Adjunta'l a «Fitxers de suport». El codi el troba a la seva carpeta (PY10) |
| Un fitxer diferent a cada prova | Als tipus de Bash i PowerShell, crea'l a «Dades addicionals de la plantilla» |
| Que l'alumne se'l pugui baixar | Adjunta'l **també** a l'enunciat |

Per exemple, a Bash, aquestes dades addicionals preparen la carpeta abans de cada prova:

```bash
printf '%s\n' 'sshd: Failed password for root' 'sshd: Accepted password for anna' > auth.log
```

!!! danger "🔒 Seguretat: dades inventades"
    No facis servir registres ni llistes reals en una pregunta. Les IP de `192.0.2.0/24`, `198.51.100.0/24` i `203.0.113.0/24` són reservades per a
    exemples, i els noms es poden inventar.

## Comprova què has après

??? question "Vull que el fitxer tingui unes altres dades a les proves ocultes. Què faig?"
    A Bash i PowerShell, crear-lo a les dades addicionals de cada cas. A Python, crear-lo dins del mateix cas de prova, com fa PY10.
