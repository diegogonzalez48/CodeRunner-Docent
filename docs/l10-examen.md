# L10 · Preparar un examen

!!! abstract "En 1 minut"
    Preguntes a l'atzar d'un banc **privat**, precomprovació sempre, penalització suau i **un assaig amb tota la classe** uns dies abans.

## Quin model vull?

| | A · Amb «Comprova» | B · Sense resultats |
| --- | --- | --- |
| **L'alumne veu** | Si passa les proves, i pot arreglar-ho | Només si hi ha errors de sintaxi |
| **S'assembla a** | Treballar de debò, provant | Un examen de paper |
| **Es corregeix** | A poc a poc, durant l'examen | Tot de cop, en entregar |
| **Com es fa** | El normal de CodeRunner | Marca **Amaga la comprovació** a cada pregunta |

**Recomanat: A**, amb penalització `0, 25`. Els errors petits no ho fan perdre tot, i la càrrega del servidor queda repartida. Al model B, el moment
delicat és l'últim minut, quan entrega tothom.

## Les preguntes, en un repositori privat

Les del banc públic són per practicar: les solucions són a internet. Per a l'examen:

1. Crea un repositori **privat** amb les teves preguntes, escrites en el mateix format que les d'aquest banc.
2. Fes-ne l'XML amb una llavor nova per a les dades ocultes de SQL:

    ```bash
    python3 eines/construeix.py --banc ../privat/examen --desti ../privat/examen/xml --llavor "$(openssl rand -hex 16)"
    ```

3. Importa'l en un banc on l'alumnat no tingui cap permís.
4. Passa l'eina que [comprova tot el banc](l03-banc.md#comprovar-tot-un-banc-de-cop).

Si prefereixes fer-les al formulari del Moodle, també val. El format de text té l'avantatge que es pot revisar, comparar i tornar a fer servir l'any
següent.

## Configurar el qüestionari

Dins de la configuració del qüestionari:

| Apartat | Opció | Valor |
| --- | --- | --- |
| Temporització | Límit de temps | El de l'examen, i un marge per qui hi tingui dret |
| | Quan el temps s'exhaureix | Els intents oberts es trameten automàticament |
| Qualificació | Intents permesos | 1 |
| Format | Pàgina nova | Cada pregunta |
| Comportament | Com es comporten les preguntes | Mode adaptatiu. CodeRunner el fa servir sempre, triïs el que triïs |
| Restriccions | Demana una contrasenya | Una, que dones a l'aula |
| | Restringeix a certes adreces IP | Les de l'aula |

### Opcions de revisió

Aquí és on més gent s'equivoca. Per defecte, **hi ha marcada «Resposta correcta»**, que ensenya la teva solució:

![Opcions de revisió del qüestionari](assets/captures/examen-revisio.png)

| | Mentre es fa | Just després i més tard | Un cop tancat |
| --- | --- | --- | --- |
| Si és correcte | Sí (model A) | No | Sí |
| Notes | Sí (model A) | No | Sí |
| Retroacció específica (la taula) | Sí (model A) | No | Sí |
| **Resposta correcta** | **No** | **No** | Si no penses tornar a fer servir la pregunta |

!!! warning "«Imposa'n la visualització» passa per damunt d'això"
    A cada pregunta de CodeRunner hi ha un camp **Retroacció**. Si diu *Imposa'n la visualització*, la taula es veu sempre. Per a un examen, posa-hi
    **Definida pel qüestionari**. Al format de text és `mostra: 0`.

## Evitar còpies

| Mesura | Com |
| --- | --- |
| Variants | Una pregunta a l'atzar per categoria ([L6](l06-atzar.md)) |
| Navegador tancat | Moodle es pot connectar amb **Safe Exam Browser**. Funciona a Windows i macOS, però **no a Linux** |
| Xarxa | El tallafocs de l'aula, obert només cap al Moodle |
| Una pregunta de paraula | «Explica'm la línia 4», a qui et sembli, en acabar |

Cap d'aquestes mesures no ho resol tot sola. L'última és la més barata i la que més funciona.

## L'assaig

Uns dies abans, amb **tota la classe alhora**:

1. Un qüestionari amb la mateixa configuració i dues preguntes fàcils.
2. Que tothom premi «Comprova» **quan comptis fins a tres**.
3. Que tothom entregui al mateix temps.
4. Mira si algú ha vist un missatge de servidor ocupat i quant ha tardat.

De fàbrica, Jobe executa **16 feines alhora**, i les que no hi caben esperen fins a **10 segons** abans de rebre un error. Amb Python, Bash i SQL, cada feina
dura dècimes; amb PowerShell, segons.

## La llista del dia abans

- [ ] El banc sencer passa la comprovació.
- [ ] He fet l'examen jo, amb un usuari d'alumne, dins del temps.
- [ ] Les opcions de revisió no ensenyen la resposta.
- [ ] Les adaptacions de temps són posades, per usuari, a *Excepcions*.
- [ ] Ningú no actualitza ni el Moodle ni el Jobe aquesta setmana.
- [ ] Tinc un pla si cau el servidor: els enunciats en PDF i els fitxers entregats en una tasca.

## Comprova què has après

??? question "Un alumne té dret a un 25 % més de temps. On es posa?"
    Al qüestionari, a *Excepcions d'usuari*, amb un límit de temps propi. No cal fer cap altre qüestionari.
