# L8 · Bash i PowerShell

!!! abstract "En 1 minut"
    CodeRunner no porta cap tipus per a Bash ni per a PowerShell. Els d'aquest curs, `bash_docent` i `powershell_docent`, executen **cada prova en
    una carpeta nova**, que tu pots preparar abans.

## Una pregunta de Bash

| Camp del cas de prova | Què hi va | Exemple |
| --- | --- | --- |
| **Dades addicionals** | Ordres que preparen la carpeta | `touch 'el meu web.conf' nota.txt` |
| **Cas de prova** | L'ordre que s'executa. La resposta és a `resposta.sh` | `bash resposta.sh dades.txt; echo "codi $?"` |
| **Entrada estàndard** | El que es llegeix amb `read` | |
| **Resultat esperat** | El que ha de sortir | `OK` i, a sota, `codi 0` |

| Vull comprovar | Cas de prova |
| --- | --- |
| Un script amb arguments | `bash resposta.sh Anna` |
| Una ordre sola | Buit a **tots** els casos: s'executa `bash resposta.sh` |
| Una funció | `source ./resposta.sh; es_ipv4 10.0.0.256 && echo sí || echo no` |
| El codi de sortida | `bash resposta.sh; echo "codi $?"` |
| Que l'error surt per on toca | `bash resposta.sh 2>&1 >/dev/null` |
| Què ha quedat a la carpeta | `bash resposta.sh; ls -1` |

Aquesta és la **BA05**. Fixa't en els tres casos ocults: un espai, cap fitxer i un nom que comença per guió.

```yaml
--8<-- "banc/bash.yml:espais"
```

### Paràmetres

| Paràmetre | Exemple |
| --- | --- |
| `requereix` | `{"requereix": {"while": "Cal un bucle while."}}` |
| `prohibeix` | `{"prohibeix": {"\\beval\\b": "No facis servir eval."}}` |
| `temps` | `{"temps": 10}`, segons per prova (5 per defecte) |

Els comentaris no compten: escriure `# while` no serveix per passar.

## PowerShell

Funciona igual, amb `resposta.ps1` i el cas de prova en PowerShell:

```powershell
. ./resposta.ps1; Test-Port -Port 443
```

- **Escriure no és retornar.** `Write-Host` surt per pantalla, però no torna cap objecte. Per comprovar-ho, posa un cas que faci servir el
  valor: `(Get-Salutacio -Nom 'Anna').Length`.
- **És PowerShell 7 a Linux.** No hi ha serveis de Windows, registre ni Active Directory. Dona les dades en un CSV, un JSON o uns objectes fets
  al cas de prova.
- **Va més a poc a poc.** Cada prova engega PowerShell de nou. Al servidor de proves, una pregunta de Bash tarda unes dècimes i una de PowerShell,
  de dos a tres segons. Posa-hi **tres proves com a màxim** si és per a un examen.

### Posar PowerShell al Jobe

Aquest curs fa servir la **7.6, que és LTS** i té suport fins al 14 de novembre de 2028. Al dipòsit de Microsoft per a Ubuntu 26.04 hi ha la 7.7, que no ho és;
per això s'instal·la el paquet de la 7.6:

```bash
VERSIO=7.6.11
wget "https://github.com/PowerShell/PowerShell/releases/download/v$VERSIO/powershell_$VERSIO-1.deb_amd64.deb"
sha256sum "powershell_$VERSIO-1.deb_amd64.deb"      # compara'l amb el de la pàgina de la versió
sudo apt install "./powershell_$VERSIO-1.deb_amd64.deb"
pwsh --version
```

Mira abans quina és l'última 7.6 a la [pàgina de versions](https://github.com/PowerShell/PowerShell/releases). Si el tallafocs del Jobe talla la
sortida, baixa el fitxer en un altre equip i copia'l. Com que no ve de cap dipòsit, **no s'actualitza sol**: apunta-t'ho al calendari.

Els límits de memòria ja són al tipus (`powershell_docent` no en posa, perquè .NET reserva molta memòria que després no gasta). No has de
tocar la configuració de Jobe.

## Comprova què has après

??? question "Vull comprovar que un script no modifica el fitxer original. Com ho faig?"
    Amb el cas `bash resposta.sh a.txt >/dev/null; cat a.txt`, i el contingut original com a resultat esperat.
