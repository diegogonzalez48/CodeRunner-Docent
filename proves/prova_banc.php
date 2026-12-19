<?php
// Importa els fitxers XML en un curs nou i comprova cada pregunta en un Moodle de proves:
//   - la solució ha de donar el 100 %;
//   - cada resposta dolenta ha de donar la nota prevista a banc/*.yml.
// Ús (només en un Moodle de proves):
//   php prova_banc.php --moodle=/var/www/html --xml=CARPETA --dolentes=FITXER.json [--sense=powershell]

define('CLI_SCRIPT', true);
$op = getopt('', ['moodle:', 'xml:', 'dolentes:', 'sense:', 'nomes:', 'sense-atacs']);
require($op['moodle'] . '/config.php');
global $CFG, $DB, $USER;
require_once($CFG->libdir . '/questionlib.php');
require_once($CFG->dirroot . '/course/lib.php');
require_once($CFG->dirroot . '/question/format.php');
require_once($CFG->dirroot . '/question/format/xml/format.php');
require_once($CFG->dirroot . '/question/editlib.php');
\core\session\manager::set_user(get_admin());

$curt = 'prova-' . time();
$curs = create_course((object) ['fullname' => 'Prova del banc', 'shortname' => $curt, 'category' => 1]);
if (class_exists('\core_question\local\bank\question_bank_helper')) {     // Moodle 5: el banc és una activitat.
    $banc = \core_question\local\bank\question_bank_helper::create_default_open_instance($curs, 'Banc de proves');
    $context = \context_module::instance($banc->id);
} else {                                                                  // Moodle 4: el banc és del curs.
    $context = \context_course::instance($curs->id);
    question_make_default_categories([$context]);
}
$categoria = question_get_default_category($context->id, true);
$contextos = class_exists('\core_question\local\bank\question_edit_contexts')
    ? new \core_question\local\bank\question_edit_contexts($context) : new question_edit_contexts($context);

$fitxers = glob($op['xml'] . '/*.xml');
sort($fitxers);
foreach ($fitxers as $fitxer) {
    $f = new qformat_xml();
    $f->setCategory($categoria);
    $f->setContexts($contextos->having_one_edit_tab_cap('import'));
    $f->setCourse($curs);
    $f->setFilename($fitxer);
    $f->setRealfilename(basename($fitxer));
    $f->setMatchgrades('error');
    $f->setCatfromfile(1);
    $f->setContextfromfile(0);
    $f->setStoponerror(1);
    ob_start();
    $be = $f->importpreprocess() && $f->importprocess() && $f->importpostprocess();
    $text = trim(strip_tags(ob_get_clean()));
    echo ($be ? 'ok    ' : 'FALLA ') . 'importa ' . basename($fitxer) . "\n";
    if (!$be) {
        echo $text, "\n";
        exit(1);
    }
}

$dolentes = [];
$casos = json_decode(file_get_contents($op['dolentes']), true);
foreach ($casos['preguntes'] as $d) {
    $dolentes[$d['nom']] = $d['dolentes'];
}
$atacs = $casos['atacs'];
$sense = array_filter(explode(',', $op['sense'] ?? ''));
$total = $fallades = $saltades = 0;

$respon = function ($id, $codi, $precheck = false) {
    $q = question_bank::load_question($id);
    $q->start_attempt(null);
    $codi = $codi === null ? $q->answer : ($q->twigall ? $q->twig_expand($codi) : $codi);
    [$nota, , $dades] = $q->grade_response(['answer' => $codi], $precheck, false, false);
    return [$nota, $dades['_testoutcome']];
};
$ensenya = function ($resultat) {
    $o = @unserialize($resultat);
    $parts = [$o->errormessage ?? '', strip_tags($o->prologuehtml ?? ''), strip_tags($o->instructorhtml ?? '')];
    foreach ($o->testresults ?? [] as $r) {
        $parts[] = is_array($r) ? strip_tags(json_encode($r, JSON_UNESCAPED_UNICODE)) : json_encode([$r->expected ?? '', $r->got ?? ''], JSON_UNESCAPED_UNICODE);
    }
    return '        ' . str_replace("\n", "\n        ", mb_substr(implode("\n", array_filter($parts)), 0, 1500)) . "\n";
};

$preguntes = $DB->get_records_sql(
    "SELECT q.id, q.name, o.coderunnertype, o.precheck FROM {question} q
       JOIN {question_versions} v ON v.questionid = q.id
       JOIN {question_bank_entries} e ON e.id = v.questionbankentryid
       JOIN {question_categories} c ON c.id = e.questioncategoryid
       JOIN {question_coderunner_options} o ON o.questionid = q.id
      WHERE c.contextid = ? AND o.prototypetype = 0 ORDER BY q.name", [$context->id]);
foreach ($preguntes as $p) {
    if (isset($op['nomes']) && strpos($p->name, $op['nomes']) !== 0) {
        continue;
    }
    foreach ($sense as $s) {
        if (strpos($p->coderunnertype, $s) === 0) {
            $saltades++;
            continue 2;
        }
    }
    $inici = microtime(true);
    $casos = [['codi' => null, 'nota' => 1, 'motiu' => 'solució']];
    if ($p->precheck) {
        $casos[] = ['codi' => null, 'nota' => 1, 'motiu' => 'solució, amb Precheck', 'pre' => true];
    }
    foreach (array_merge($casos, $dolentes[$p->name] ?? []) as $c) {
        $total++;
        try {
            [$nota, $resultat] = $respon($p->id, $c['codi'], $c['pre'] ?? false);
            $be = abs($nota - $c['nota']) < 0.001 && !@unserialize($resultat)->run_failed();
        } catch (\Throwable $e) {
            $nota = -1;
            $be = false;
            $resultat = serialize((object) ['errormessage' => $e->getMessage()]);
        }
        if (!$be) {
            $fallades++;
            printf("FALLA %s [%s]: nota %.2f, prevista %.2f\n%s", $p->name, $c['motiu'], $nota, $c['nota'], $ensenya($resultat));
        }
    }
    foreach (isset($op['sense-atacs']) ? [] : $atacs as $a) {
        if (strpos($p->name, $a['pregunta'] . ' ') !== 0) {
            continue;
        }
        $total++;
        [$nota, $resultat] = $respon($p->id, $a['codi']);
        $trobat = strpos($resultat, 'TROBAT') !== false;
        $be = abs($nota - $a['nota']) < 0.001 && $trobat === $a['trobat']
            && (!empty($a['pot_fallar']) || !@unserialize($resultat)->run_failed());
        $fallades += $be ? 0 : 1;
        printf("%s atac a %s [%s]: nota %.2f, %s\n%s", $be ? 'ok   ' : 'FALLA', $a['pregunta'], $a['motiu'], $nota,
            $trobat ? 'se\'n surt' : 'no se\'n surt', $be ? '' : $ensenya($resultat));
    }
    printf("      %-58s %5.2f s\n", $p->name, microtime(true) - $inici);
}
printf("%d comprovacions, %d fallades, %d preguntes saltades\n", $total, $fallades, $saltades);
exit($fallades ? 1 : 0);
