# L0 · Com funciona

!!! abstract "En 1 minut"
    El **Moodle** ensenya la pregunta i guarda la nota. **CodeRunner** és el connector que munta un petit programa amb la resposta i les
    proves. **Jobe** és un altre servidor, que executa aquest programa i en torna el resultat.

## El camí d'una resposta

| Pas | On | Què passa |
| --- | --- | --- |
| 1 | Navegador | L'alumne escriu el codi i prem **Comprova** |
| 2 | Moodle (CodeRunner) | Ajunta la resposta i els casos de prova en un sol programa, amb una **plantilla** |
| 3 | Jobe | L'executa amb un usuari sense permisos i amb límits de temps i memòria |
| 4 | Moodle (CodeRunner) | Compara el que ha sortit amb el que s'esperava i posa la nota |
| 5 | Navegador | L'alumne veu la taula de resultats |

Per això calen **dos servidors**. El codi de l'alumnat no s'executa mai a la màquina on hi ha les notes.

## Comprova la teva instal·lació

**1 · El Moodle fa servir el teu Jobe.** A *Administració del lloc → Connectors → Tipus de preguntes → CodeRunner*, mira **Servidor Jobe**:

![Ajustos de CodeRunner al Moodle](assets/captures/ajustos.png)

Hi ha d'haver el nom o la IP del teu servidor. El valor per defecte, `jobe2.cosc.canterbury.ac.nz`, és un servidor de proves de Nova Zelanda.

!!! danger "🔒 Seguretat: no deixis el servidor per defecte"
    Amb el valor de fàbrica, el codi de l'alumnat surt del centre cada vegada que algú prem **Comprova**. A més, aquell servidor és per fer
    proves i pot dir que no en ple examen.

**2 · Jobe respon i executa.** Al servidor de Jobe:

```bash
cd /var/www/html/jobe
python3 testsubmit.py
```

Ha d'acabar amb `0 failed`. La primera vegada és lent, perquè prova tots els compiladors.

**3 · Les eines hi són.** Python és l'únic llenguatge de Jobe que fa servir aquest curs. La resta s'engeguen des de Python:

```bash
command -v python3 bash sqlite3 pwsh
```

| Falta | Solució |
| --- | --- |
| `sqlite3` | `sudo apt install sqlite3`. Només cal per al tipus SQL de fàbrica; el d'aquest curs no el necessita |
| `pwsh` | Vegeu [L8](l08-bash-powershell.md#posar-powershell-al-jobe) |

**4 · El circuit sencer.** Fes la pregunta de la [lliçó següent](l01-primera-pregunta.md).

## Comprova què has après

??? question "Si s'apaga Jobe, es perden les respostes?"
    No. Les respostes i les notes són al Moodle. Mentre Jobe no hi sigui, l'alumne pot escriure i desar, però no comprovar.

??? question "Puc instal·lar Jobe a la mateixa màquina que el Moodle?"
    No és recomanable: executaria codi d'altres al costat de les notes i les dades personals.
