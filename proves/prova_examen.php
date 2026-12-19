<?php
// Comprova el que el curs diu dels exàmens: penalitzacions, entregar sense prémer Check, botó amagat i preguntes a l'atzar.
// S'executa després de prova_banc.php o prepara_captures.php, en un Moodle de proves.
define('CLI_SCRIPT', true);
$op = getopt('', ['moodle:']);
require($op['moodle'] . '/config.php');
global $CFG, $DB;
require_once($CFG->libdir . '/questionlib.php');
\core\session\manager::set_user(get_admin());
$id = fn($nom) => (int) $DB->get_field_sql("SELECT max(id) FROM {question} WHERE qtype = 'coderunner' AND name LIKE ?", [$nom . ' %']);
$bona = fn($q) => $q->answer;
$dolenta = fn($q) => 'echo malament';

// $passos: llista de [resposta, boto]; botó: 'submit' (Check), 'precheck' o '' (només desar).
$fes = function ($nom, $passos, $canvis = []) use ($id) {
    $q = question_bank::load_question($id($nom), false);
    foreach ($canvis as $k => $v) {
        $q->$k = $v;
    }
    $u = question_engine::make_questions_usage_by_activity('mod_quiz', context_system::instance());
    $u->set_preferred_behaviour('deferredfeedback');
    $s = $u->add_question($q, 10);
    $u->start_all_questions();
    foreach ($passos as [$f, $boto]) {
        $dades = ['answer' => $f($q)];
        if ($boto) {
            $dades['-' . $boto] = 1;
        }
        $u->process_action($s, $dades);
    }
    $u->finish_question($s);
    return round($u->get_question_mark($s) ?? -1, 2);
};
$fallades = 0;
$mira = function ($que, $nota, $prevista) use (&$fallades) {
    $be = abs($nota - $prevista) < 0.01;
    $fallades += $be ? 0 : 1;
    printf("%s %-66s nota %5.2f (prevista %.2f)\n", $be ? 'ok   ' : 'FALLA', $que, $nota, $prevista);
};
$mira('bona a la primera', $fes('BA01', [[$bona, 'submit']]), 10);
$mira('una de dolenta i una de bona, amb «0, 10, 20, ...»', $fes('BA01', [[$dolenta, 'submit'], [$bona, 'submit']]), 10);
$mira('dues de dolentes i una de bona, amb «0, 10, 20, ...»', $fes('BA01', [[$dolenta, 'submit'], [fn() => 'echo no', 'submit'], [$bona, 'submit']]), 9);
$mira('una de dolenta i una de bona, amb «25»', $fes('BA01', [[$dolenta, 'submit'], [$bona, 'submit']], ['penaltyregime' => '25']), 7.5);
$mira('la mateixa dolenta repetida dues vegades, i la bona', $fes('BA01', [[$dolenta, 'submit'], [$dolenta, 'submit'], [$bona, 'submit']]), 10);
$mira('tres Precheck i la bona: el Precheck no resta', $fes('BA01', [[$dolenta, 'precheck'], [fn() => 'echo x', 'precheck'], [$bona, 'precheck'], [$bona, 'submit']]), 10);
$mira('escrita i desada, sense prémer mai Check', $fes('BA01', [[$bona, '']]), 10);
$mira('bona amb Check, després l\'espatlla i no torna a comprovar', $fes('BA01', [[$bona, 'submit'], [$dolenta, '']]), 10);
$mira('botó Check amagat: es corregeix en entregar', $fes('BA01', [[$bona, '']], ['hidecheck' => 1]), 10);
$mira('botó Check amagat i resposta dolenta', $fes('BA01', [[$dolenta, '']], ['hidecheck' => 1]), 0);
$abans = get_config('qtype_coderunner', 'jobe_host');
set_config('jobe_host', 'localhost:1', 'qtype_coderunner');
$caigut = function ($q) use ($abans, $bona) {
    static $n = 0;
    if ($n++ > 0) {
        set_config('jobe_host', $abans, 'qtype_coderunner');
    }
    return $bona($q) . str_repeat(' ', $n);
};
$mira('Jobe caigut en el primer intent i bo en el segon, amb «25»', $fes('BA01', [[$caigut, 'submit'], [$caigut, 'submit']], ['penaltyregime' => '25']), 10);
set_config('jobe_host', $abans, 'qtype_coderunner');
$mira('nota parcial: 4 punts de 10', $fes('PY06', [[fn() => "def problemes(c):\n    return ['curta'] if len(c) < 12 else []", 'submit']]), 4);

// Preguntes diferents per a cada alumne: la mateixa persona sempre veu la mateixa variant.
$variants = [];
for ($i = 1; $i <= 12; $i++) {
    $q = question_bank::load_question($id('PY09'), false);
    $q->student = (object) ['id' => $i];
    $sal = function () use ($id, $i) {
        global $USER;
        $abans = $USER;
        $USER = (object) array_merge((array) $abans, ['id' => $i]);
        $q = question_bank::load_question($id('PY09'), false);
        $q->start_attempt(null);
        $USER = $abans;
        preg_match('/(\d+) posicions/', strip_tags($q->questiontext), $m);
        return $m[1];
    };
    $a = $sal();
    $b = $sal();
    if ($a !== $b) {
        $fallades++;
        echo "FALLA l'alumne $i veu dues variants: $a i $b\n";
    }
    $variants[$a] = ($variants[$a] ?? 0) + 1;
}
printf("%s 12 alumnes, %d variants de PY09\n", count($variants) > 2 ? 'ok   ' : 'FALLA', count($variants));
exit($fallades ? 1 : 0);
