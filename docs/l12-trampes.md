# L12 · Què pot intentar un alumne

!!! abstract "En 1 minut"
    Jobe executa el que li envien. Per això cal pensar què pot llegir aquest codi, què pot espatllar i on es pot connectar. En una classe de
    ciberseguretat, algú ho provarà.

## Trampes que no necessiten saber-ne

| Trampa | Què ho atura |
| --- | --- |
| Copiar els resultats que es veuen: `return 8` | Casos ocults |
| Moltes condicions, una per cas: `if n == 4: return 8` | Casos ocults amb valors diferents |
| Provar fins que surti | Penalització |
| Demanar-ho a un company | Variants |

## Trampes tècniques, provades

Cada fila s'executa de debò als dos Moodle, a cada canvi d'aquest curs:

| Intent | Tipus | Resultat |
| --- | --- | --- |
| Buscar les proves ocultes als fitxers del Jobe | `bash_docent`, `powershell_docent` | **No se'n surt** |
| Llegir-les de la memòria o de `/proc` del programa que corregeix | `bash_docent` | **No se'n surt** |
| Escriure ell mateix el JSON amb un 10 | `bash_docent` | **No se'n surt** |
| `.shell`, `ATTACH`, `load_extension()` | `sql_docent` | **No se'n surt** |
| Una consulta infinita o un text de 900 MB | `sql_docent` | **No se'n surt**: es talla |
| Llegir el codi de les proves ocultes | `python3`, el de fàbrica | **Se'n surt** |

### El cas de Python

El tipus `python3` de fàbrica posa la resposta i les proves al mateix fitxer. Un alumne pot fer `open(__file__).read()`, imprimir-lo i veure el **codi** dels
casos ocults. **No** hi veurà els resultats esperats, que no surten del Moodle, però sabrà quins casos es miren.

| Situació | Què faig |
| --- | --- |
| Practicar | Res. Qui arriba aquí ja ha après alguna cosa |
| Examen | Casos ocults on saber l'entrada no doni la resposta, i mirar si algun intent conté `__file__` |

### Com s'ho fan els tipus d'aquest curs

El corrector porta les proves a dins, i la resposta s'executa al mateix servidor. Per això, abans d'engegar-la:

1. esborra el seu propi fitxer **i la còpia compilada** que Python deixa a `__pycache__`;
2. demana al sistema que no deixi llegir la seva memòria;
3. executa la resposta a part, i només en recull el text.

```python
--8<-- "tipus/comu.py:proteccio"
```

El detall de `__pycache__` no estava previst. El va trobar la prova d'atac, i és un bon motiu per fer-ne. **Sense el punt 2, l'atac a la memòria
funcionava.**

## El que ha d'aturar el servidor

CodeRunner no pot impedir que el codi faci servir la xarxa. Això és feina del tallafocs del Jobe:

| Perill | Barrera |
| --- | --- |
| Buscar la resposta a internet o enviar l'enunciat fora | **Sortida tancada** al tallafocs |
| Atacar altres equips del centre des del Jobe | Sortida tancada, també cap a la xarxa interna |
| Que algú de fora hi executi codi | Entrada només des de la IP del Moodle |
| Omplir el disc, la memòria o els processos | Els límits de Jobe |

Prova-ho tu mateix amb una pregunta d'un sol ús. La resposta ha de ser «tancat»:

```bash
timeout 3 bash -c ': < /dev/tcp/1.1.1.1/443' 2>/dev/null && echo obert || echo tancat
```

## Que ho provin, però amb permís

En un grup de ciberseguretat, trencar el corrector és un gran exercici. Fes-ho en un **Jobe de laboratori**, no en el del centre, amb regles escrites i
demanant un informe al final: què ha provat, què ha trobat i com ho arreglaria.

## Comprova què has après

??? question "Per què és important que un script de l'alumne no pugui tocar la sortida del corrector?"
    Perquè la nota viatja com un text per aquella sortida. Si hi pogués escriure, es podria posar un 10.
