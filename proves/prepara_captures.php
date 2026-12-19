<?php
// Prepara un curs d'exemple amb el banc i un examen, per fer-ne captures. Només en un Moodle de proves.
define('CLI_SCRIPT', true);
$op = getopt('', ['moodle:', 'xml:']);
require($op['moodle'] . '/config.php');
global $CFG, $DB;
require_once($CFG->libdir . '/questionlib.php');
require_once($CFG->dirroot . '/course/lib.php');
require_once($CFG->dirroot . '/question/format.php');
require_once($CFG->dirroot . '/question/format/xml/format.php');
require_once($CFG->dirroot . '/question/editlib.php');
require_once($CFG->dirroot . '/mod/quiz/locallib.php');
require_once($CFG->libdir . '/phpunit/classes/util.php');
\core\session\manager::set_user(get_admin());
$DB->set_field('user', 'lang', 'ca', ['username' => 'admin']);
foreach (['firstname' => 'Docent', 'lastname' => 'de proves'] as $k => $v) {
    $DB->set_field('user', $k, $v, ['username' => 'admin']);
}

$curs = create_course((object) ['fullname' => 'ASIX · Programació i scripts', 'shortname' => 'demo' . time(), 'category' => 1, 'format' => 'topics', 'numsections' => 1]);
$nou = class_exists('\core_question\local\bank\question_bank_helper');
if ($nou) {
    $banc = \core_question\local\bank\question_bank_helper::create_default_open_instance($curs, 'Banc de CodeRunner');
    $context = \context_module::instance($banc->id);
} else {
    $context = \context_course::instance($curs->id);
    question_make_default_categories([$context]);
}
$contextos = class_exists('\core_question\local\bank\question_edit_contexts')
    ? new \core_question\local\bank\question_edit_contexts($context) : new question_edit_contexts($context);
$fitxers = glob($op['xml'] . '/*.xml');
sort($fitxers);
foreach ($fitxers as $fitxer) {
    $f = new qformat_xml();
    $f->setCategory(question_get_default_category($context->id, true));
    $f->setContexts($contextos->having_one_edit_tab_cap('import'));
    $f->setCourse($curs);
    $f->setFilename($fitxer);
    $f->setRealfilename(basename($fitxer));
    $f->setMatchgrades('error');
    $f->setCatfromfile(1);
    $f->setContextfromfile(0);
    $f->setStoponerror(1);
    ob_start();
    $f->importpreprocess() && $f->importprocess() && $f->importpostprocess();
    ob_end_clean();
}

$g = phpunit_util::get_data_generator();
$quiz = $g->get_plugin_generator('mod_quiz')->create_instance(['course' => $curs->id, 'name' => 'Pràctica: un de cada',
    'grade' => 10, 'sumgrades' => 4, 'questionsperpage' => 1, 'attempts' => 0, 'preferredbehaviour' => 'adaptive']);
$quiz = $DB->get_record('quiz', ['id' => $quiz->id]);
$ids = [];
foreach (['PY06', 'BA05', 'SQ06', 'BA07'] as $p) {
    $q = $DB->get_record_sql("SELECT q.id FROM {question} q JOIN {question_versions} v ON v.questionid = q.id
        JOIN {question_bank_entries} e ON e.id = v.questionbankentryid JOIN {question_categories} c ON c.id = e.questioncategoryid
        WHERE c.contextid = ? AND q.name LIKE ?", [$context->id, "$p %"]);
    quiz_add_quiz_question($q->id, $quiz);
    $ids[$p] = (int) $q->id;
}
$alumne = $g->create_user(['username' => 'alumne' . time(), 'password' => 'Lab-local-1', 'firstname' => 'Laia', 'lastname' => 'Camps', 'lang' => 'ca', 'email' => 'laia' . time() . '@example.com']);
$g->enrol_user($alumne->id, $curs->id, 'student');
$cm = get_coursemodule_from_instance('quiz', $quiz->id);
$cat = $DB->get_field('question_categories', 'id', ['contextid' => $context->id, 'name' => 'Bash']);
echo json_encode(['categoria' => "$cat,$context->id", 'curs' => (int) $curs->id, 'banc' => $nou ? (int) $banc->id : 0, 'quiz' => (int) $cm->id, 'alumne' => $alumne->username,
    'preguntes' => $ids, 'nou' => $nou]), "\n";
