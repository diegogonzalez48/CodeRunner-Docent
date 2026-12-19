# L13 · Cuidar el servidor

!!! abstract "En 1 minut"
    Jobe demana poca feina: actualitzar-lo fora d'exàmens, comprovar-lo després i no posar-hi res més a sobre.

## Un cop al trimestre

Fes-ho sempre **fora de la setmana d'exàmens** i amb una instantània de la màquina virtual abans de començar.

```bash
cd /var/www/html/jobe
grep -m1 '^Version' README.md          # la versió que tens
sudo git pull                          # si el vas instal·lar amb git
sudo ./install
sudo systemctl restart apache2         # a Ubuntu 26.04, recarregar no n'hi ha prou
python3 testsubmit.py                  # ha d'acabar amb 0 failed
```

Després, des del Moodle, passa la [comprovació del banc sencer](l03-banc.md#comprovar-tot-un-banc-de-cop).

| Versió | Per què importa |
| --- | --- |
| Setembre de 2026 | Corregeix forats que deixaven llegir fitxers del servidor i fer-se passar per un altre usuari de Jobe |
| **2.2.24** (novembre de 2026) | Funciona a Ubuntu 26.04, que aïlla Apache més que abans |

## Ubuntu 26.04 i Apache

Ubuntu 26.04 engega Apache amb proteccions noves que fan fallar Jobe: no li deixen escriure a `/home` ni fer servir `sudo`. L'instal·lador ho arregla
amb un fitxer petit, i només obre el que cal:

```bash
cat /etc/systemd/system/apache2.service.d/jobe-sandbox.conf
systemctl show apache2 -p ProtectHome -p ReadWritePaths
```

Si veus l'error `tempnam(): file created in the system's temporary directory`, torna a passar `sudo ./install` i **reinicia** Apache.

Aquest canvi afecta tot el que serveixi aquell Apache. És un altre motiu per no posar res més en aquesta màquina.

## Quant aguanta?

```bash
python3 testsubmit.py --perf --host='IP_DEL_JOBE'
```

Executa'l des del Moodle i **mai durant una classe**: porta el servidor al límit a propòsit. Mesura programes petits en C, i per tant és el millor cas.
L'assaig amb la classe diu més.

| Va just | Què toca |
| --- | --- |
| Errors de servidor ocupat | Més nuclis per a la màquina virtual |
| Només amb PowerShell o Java | Menys proves per pregunta |
| Dos grups fan examen alhora | Un segon Jobe: al Moodle es poden posar dos servidors separats per `;` |

## Si el refaig de zero

El Jobe no guarda res important: les preguntes, les respostes i les notes són al Moodle. Si s'espatlla, es torna a instal·lar. Guarda només una nota amb:

- la versió de Jobe i de PowerShell;
- les regles del tallafocs;
- si fas servir clau d'accés, on és guardada. No la clau.

La còpia de seguretat que importa és **la del Moodle**, i una exportació en XML del banc de preguntes.

## Actualitzar CodeRunner

És un connector del Moodle, i l'actualitza l'administrador. Al Moodle 5, els tipus de fàbrica els instal·la el `cron` uns minuts després. Fins que no ha passat,
totes les preguntes diuen que falta el prototipus: no és cap error.

## Comprova què has après

??? question "Cal fer còpia de seguretat del Jobe cada nit?"
    No. Amb una instantània abans de cada canvi n'hi ha prou. El que no es pot perdre és al Moodle.
