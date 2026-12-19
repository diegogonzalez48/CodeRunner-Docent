# L2 · Els casos de prova

!!! abstract "En 1 minut"
    La nota només val el que valen les proves. Una bona pregunta en té d'**exemple**, de **visibles** i d'**ocultes**, i les ocultes busquen
    els casos que la gent oblida.

## Els camps

| Camp | Per a què |
| --- | --- |
| **Cas de prova** | El codi que fa servir la resposta, per exemple `print(doble(4))` |
| **Entrada estàndard** | El que s'escriuria al teclat. En un programa sencer, el cas de prova es deixa buit |
| **Resultat esperat** | El text exacte que ha de sortir. Els espais del final de línia no compten |
| **Dades addicionals de la plantilla** | Les fan servir els tipus propis. Als d'aquest curs, prepara la carpeta |
| **Fes servir com a exemple** | Surt a l'enunciat, a la taula «Per exemple» |
| **Mostra** | *Mostra*, *Amaga*, o amagar segons si passa o falla |
| **Amaga la resta si falla** | A partir d'aquesta prova, no s'ensenya res més |
| **Puntuació** | Quant val. Només compta si **no** hi ha «Qualificació tot o res» |

**Tots o cap:** si un cas té codi de prova, l'han de tenir tots. No es poden barrejar casos amb codi i casos només amb entrada.

## Quines proves hi poso?

| Tipus de cas | Port vàlid (1 a 65535) | Fitxers `.conf` |
| --- | --- | --- |
| **Normal** | 443 | `web.conf` |
| **Els extrems** | 1 i 65535 | Cap fitxer |
| **Just fora** | 0 i 65536 | `nota.txt` |
| **Buit** | — | Carpeta buida |
| **Estrany però possible** | el text `'22'` | Un nom amb espais o que comença per `-` |

Aquesta és la pregunta **PY02** del banc:

```yaml
--8<-- "banc/python.yml:port"
```

Les línies `dolentes` són respostes equivocades que han de suspendre. **Escriu-ne sempre una o dues:** si cap prova no les atrapa, la pregunta
encara no està acabada.

## Tot o res, o nota parcial?

| | Tot o res | Nota parcial |
| --- | --- | --- |
| **Quan** | Una funció amb un sol objectiu | Una tasca amb parts independents |
| **Risc** | Un detall ho fa perdre tot | Una resposta que no fa res pot treure punts |

Amb nota parcial, mira **quant treu una resposta buida o constant**. A la pregunta de les contrasenyes (**PY06**), només mirar la llargada dona
4 punts de 10:

![Nota parcial d'un alumne](assets/captures/alumne-PY06-1.png)

## 🔒 Seguretat

!!! danger "Oculta no vol dir secreta"
    Els casos ocults no surten a la pantalla, però en alguns tipus el seu **codi** viatja a Jobe amb la resposta. A [L12](l12-trampes.md) es
    veu què pot llegir un alumne i què no.

## Comprova què has après

??? question "Una funció que sempre retorna `False` passa 3 proves de 5. Quin és el problema?"
    Amb nota parcial, treu un 6 sense haver fet res. Posa-hi «tot o res» o dona més pes als casos que han de ser `True`.

## Repte

Agafa un exercici teu i escriu-ne cinc casos: normal, extrem, just fora, buit i estrany. Després escriu la resposta equivocada que faria un
alumne despistat i comprova que la suspens.
