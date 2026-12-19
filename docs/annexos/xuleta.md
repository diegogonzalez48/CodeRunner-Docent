# B · Full de referència

## Fer una pregunta

1. Tipus, nom i enunciat, amb un exemple.
2. La teva solució a **Resposta**.
3. Casos: normal, extrem, just fora, buit i estrany. Com a mínim, un d'exemple i dos d'ocults.
4. **Precomprovació** activada.
5. **Valida en desar** marcat.
6. Previsualitza amb una resposta bona, una gairebé bona i una tramposa.

## Com es diu en català

| A la documentació | Al Moodle en català |
| --- | --- |
| *Question type* | Tipus de pregunta |
| *Customise* | Personalitza |
| *Template debugging* | Depuració de la plantilla |
| *Precheck*, *Check* | Precomprovació, Comprova |
| *Hide check* | Amaga la comprovació |
| *Feedback: Force show* | Retroacció: Imposa'n la visualització |
| *All-or-nothing grading* | Qualificació «tot o res» |
| *Penalty regime* | Règim de penalització |
| *Template params* | Paràmetres de la plantilla |
| *Twig all* | Aplica Twig a tot |
| *Hoist template parameters* | Eleva els paràmetres de la plantilla |
| *Use as example* | Fes servir com a exemple |
| *Extra template data* | Dades addicionals de la plantilla |
| *Hide rest if fail* | Amaga la resta si falla |

## Quin tipus faig servir?

| Vull avaluar | Tipus |
| --- | --- |
| Una funció o un programa de Python | `python3` |
| Un script, una funció o una ordre de Bash | `bash_docent` |
| PowerShell 7 | `powershell_docent` |
| Consultes i canvis en SQL | `sql_docent` |
| C, C++, Java, PHP | Els de fàbrica: `c_function`, `cpp_program`, `java_class`, `php`… |
| Rols, serveis, xarxa, còpies | Examen pràctic en màquina virtual |

## El format de text

```yaml
- nom: Nom de la pregunta
  etiquetes: [tema]
  enunciat: |
    Text en Markdown.
  inici: |               # opcional: codi inicial
  parametres: {}         # opcional: requereix, prohibeix, ordre…
  parcial: true          # opcional: nota parcial
  mostra: 0              # opcional: 0, segons el qüestionari; 1, sempre
  penalitzacio: "0, 25"  # opcional
  solucio: |
    …
  proves:
    - {codi: "…", entrada: "…", extra: "…", esperat: "…", visible: exemple, punts: 1}
  dolentes:
    - {codi: "…", nota: 0, motiu: "què hi falla"}
```

`visible` pot ser `exemple`, `mostra`, `oculta` o `oculta-si-falla`.
