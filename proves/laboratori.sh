#!/usr/bin/env bash
# laboratori.sh VERSIÓ — munta un Jobe i un Moodle d'un sol ús i hi prova tot el banc.
# Només per a una màquina d'un sol ús amb Ubuntu 26.04 i Docker (els servidors de GitHub): instal·la Apache i Jobe al sistema.
set -euo pipefail
cd "$(dirname "$0")/.."
REPO=$PWD
VERSIO=${1:?"Ús: proves/laboratori.sh 4.5|5.3"}
JOBE=${JOBE_COMMIT:?} CR=${CODERUNNER_COMMIT:?} QB=${QBEHAVIOUR_COMMIT:?}
case $VERSIO in
    4.5) ETIQUETA=v4.5.17 PUBLIC=. PHP=8.3 ;;
    5.3) ETIQUETA=v5.3.2 PUBLIC=public PHP=8.4 ;;
    *) echo "Versió desconeguda" >&2; exit 2 ;;
esac
LAB=${LAB:-/tmp/lab}
mkdir -p "$LAB"
baixa() { git init -q "$3"; git -C "$3" fetch -q --depth 1 "https://github.com/$1" "$2"; git -C "$3" checkout -q FETCH_HEAD; }

echo "== Jobe, instal·lat com al servidor del centre"
sudo apt-get update -qq
sudo apt-get install -y -q apache2 php libapache2-mod-php php-cli php-mbstring php-intl acl sudo build-essential python3 sqlite3 >/dev/null
sudo systemctl restart apache2
baixa trampgeek/jobe "$JOBE" "$LAB/jobe"
sudo rm -rf /var/www/html/jobe
sudo cp -r "$LAB/jobe" /var/www/html/jobe
sudo setfacl -b -k /home            # els servidors de GitHub hi tenen permisos heretats que un servidor normal no té
(cd /var/www/html/jobe && sudo ./install)
sudo systemctl restart apache2
systemctl show apache2 -p ProtectHome -p MemoryDenyWriteExecute -p ReadWritePaths
pwsh --version || true
apt-cache madison powershell | head -n 12 || true
sudo sh -c 'cd /var/www/html/jobe && python3 testsubmit.py python3 c 2>&1 | grep passed'

echo "== Moodle $ETIQUETA"
baixa moodle/moodle "$ETIQUETA" "$LAB/moodle"
[[ $PUBLIC == public ]] && (cd "$LAB/moodle" && composer install --no-dev --no-interaction --ignore-platform-reqs -q)
ARREL=$LAB/moodle/$PUBLIC
baixa trampgeek/moodle-qtype_coderunner "$CR" "$ARREL/question/type/coderunner"
baixa trampgeek/moodle-qbehaviour_adaptive_adapted_for_coderunner "$QB" "$ARREL/question/behaviour/adaptive_adapted_for_coderunner"
docker network create lab >/dev/null
docker run -d --name bd --network lab -e POSTGRES_USER=moodle -e POSTGRES_PASSWORD=lab -e POSTGRES_DB=moodle postgres:17 >/dev/null
docker run -d --name moodle --network lab -p 127.0.0.1:8000:80 --add-host jobe:host-gateway \
    -e APACHE_DOCUMENT_ROOT="/var/www/html/$PUBLIC" -e PHP_INI-max_input_vars=5000 \
    -v "$LAB/moodle:/var/www/html" -v "$REPO:/repo:ro" "moodlehq/moodle-php-apache:$PHP" >/dev/null
m() { docker exec -u www-data moodle "$@"; }
docker exec moodle chown -R www-data /var/www/html /var/www/moodledata
until docker exec bd pg_isready -q -U moodle -h localhost; do sleep 1; done
m mkdir -p /var/www/moodledata/lang
m bash -c "cd /var/www/moodledata/lang && curl -fsSL -o ca.zip https://download.moodle.org/download.php/direct/langpack/$VERSIO/ca.zip && php -r '\$z = new ZipArchive; \$z->open(\"ca.zip\"); \$z->extractTo(\".\");'"
m php -d max_input_vars=5000 admin/cli/install.php --non-interactive --agree-license --lang=en --wwwroot=http://localhost:8000 \
    --dataroot=/var/www/moodledata --dbtype=pgsql --dbhost=bd --dbname=moodle --dbuser=moodle --dbpass=lab \
    --fullname="Aula de proves" --shortname=aula --adminuser=admin --adminpass=Lab-local-1 --adminemail=admin@example.com | tail -n 1
cfg() { m php admin/cli/cfg.php "$@"; }
cfg --component=qtype_coderunner --name=jobe_host --set=jobe
cfg --component=qtype_coderunner --name=jobe_apikey --set=
cfg --name=curlsecurityblockedhosts --set=
cfg --name=lang --set=ca
m php admin/cli/adhoc_task.php --execute 2>&1 | grep -i coderunner || true

echo "== Banc de preguntes"
SENSE=()
command -v pwsh || SENSE=(--sense=powershell)
m php /repo/proves/prova_banc.php --moodle=/var/www/html --xml=/repo/docs/descarregues --dolentes=/repo/proves/.dolentes.json "${SENSE[@]}"

echo "== Exàmens: penalitzacions, entregar sense Check i preguntes a l'atzar"
m php /repo/proves/prova_examen.php --moodle=/var/www/html

if [[ -n ${CAPTURES:-} ]]; then
    echo "== Captures"
    DADES=$(m php /repo/proves/prepara_captures.php --moodle=/var/www/html --xml=/repo/docs/descarregues | tail -n 1)
    python3 proves/captures.py http://localhost:8000 "$DADES" "$CAPTURES/${VERSIO/./}"
fi
