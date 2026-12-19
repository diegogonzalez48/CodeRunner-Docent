# C · Resolució de problemes

## A l'alumne li surt un error

| Missatge | Causa | Solució |
| --- | --- | --- |
| *Broken question (missing or duplicate prototype…)* | El tipus no hi és, hi és dues vegades o, al Moodle 5 acabat d'instal·lar, encara no ha passat el `cron` | Importa'l, esborra el repetit o espera uns minuts |
| *Jobe server request failed … 500 … tempnam()* | Ubuntu 26.04 i Jobe sense l'arranjament | `sudo ./install` i `sudo systemctl restart apache2` ([L13](../l13-servidor.md#ubuntu-2604-i-apache)) |
| *El servidor Jobe està sobrecarregat* | Més feines de les que hi caben | Esperar i tornar-hi. Si es repeteix, [L13](../l13-servidor.md#quant-aguanta) |
| No es pot connectar amb el servidor | Jobe apagat, IP equivocada, tallafocs, o Moodle que no vol connectar-se a una IP interna | Vegeu a sota |
| *S'ha denegat l'accés al servidor de la zona de proves* | La clau d'accés del Moodle no és la del Jobe | Posa la mateixa als dos costats, o buida-la si no en fas servir |
| «Aquest servidor no té PowerShell» | Falta `pwsh` | [L8](../l08-bash-powershell.md#posar-powershell-al-jobe) |
| *S'ha excedit el límit de temps d'execució* | Bucle infinit, o massa proves | Revisa el codi; redueix proves |

## El Moodle no arriba al Jobe

Des del **servidor del Moodle**:

```bash
curl -m 10 http://IP_DEL_JOBE/jobe/index.php/restapi/languages
```

| Resultat | On és el problema |
| --- | --- |
| Surt la llista de llenguatges | Al Moodle: mira «Servidor Jobe» i la seguretat de `cURL` |
| Es queda esperant | Al tallafocs |
| *Connection refused* | Apache està aturat al Jobe |

La seguretat de `cURL` és a *Administració del lloc → Seguretat → Seguretat HTTP*. Moodle hi bloqueja algunes xarxes internes i només deixa els ports 80 i 443. Si el
Jobe en fa servir un altre, s'hi ha d'afegir. No buidis tota la llista: treu-ne només el que calgui.

## La pregunta no va com espero

| Símptoma | Prova |
| --- | --- |
| La meva solució falla | Marca **Depuració de la plantilla**, previsualitza i mira el programa que s'envia |
| Els resultats semblen iguals però surt vermell | Espais dobles, línies buides al mig, o majúscules. Prem «Mostra les diferències» |
| En canviar el tipus, una pregunta no canvia | Té «Personalitza» marcat: és una còpia |
| Els accents surten malament en Python | Obre els fitxers amb `encoding="utf-8"` |
