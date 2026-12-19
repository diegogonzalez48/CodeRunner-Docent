-- esquema.sql — base de dades de l'empresa fictícia empresa.lab
-- El mateix fitxer funciona a PostgreSQL 18, MariaDB 11.8 i SQLite.
CREATE TABLE departaments (
    id          INTEGER PRIMARY KEY,
    nom         VARCHAR(40)  NOT NULL UNIQUE,
    pressupost  NUMERIC(10,2) NOT NULL CHECK (pressupost >= 0)
);

CREATE TABLE empleats (
    id              INTEGER PRIMARY KEY,
    nom             VARCHAR(60)  NOT NULL,
    usuari          VARCHAR(30)  NOT NULL UNIQUE,
    departament_id  INTEGER,                        -- NULL: encara no en té
    cap_id          INTEGER,                        -- NULL: no té cap per sobre
    sou             NUMERIC(8,2) NOT NULL CHECK (sou > 0),
    data_alta       DATE         NOT NULL,
    FOREIGN KEY (departament_id) REFERENCES departaments (id),
    FOREIGN KEY (cap_id) REFERENCES empleats (id)
);

CREATE TABLE equips (
    id          INTEGER PRIMARY KEY,
    nom         VARCHAR(20) NOT NULL UNIQUE,
    tipus       VARCHAR(20) NOT NULL CHECK (tipus IN ('portatil', 'sobretaula', 'servidor')),
    empleat_id  INTEGER,                            -- NULL: no és de ningú
    FOREIGN KEY (empleat_id) REFERENCES empleats (id)
);

CREATE TABLE tiquets (
    id          INTEGER PRIMARY KEY,
    empleat_id  INTEGER      NOT NULL,
    assumpte    VARCHAR(80)  NOT NULL,
    prioritat   INTEGER      NOT NULL CHECK (prioritat BETWEEN 1 AND 5),
    estat       VARCHAR(10)  NOT NULL CHECK (estat IN ('obert', 'en_curs', 'tancat')),
    creat_el    TIMESTAMP    NOT NULL,
    tancat_el   TIMESTAMP    NULL,
    FOREIGN KEY (empleat_id) REFERENCES empleats (id)
);

CREATE TABLE accessos (
    id         INTEGER PRIMARY KEY,
    usuari     VARCHAR(30) NOT NULL,                -- el que s'ha escrit: pot no existir
    ip         VARCHAR(45) NOT NULL,
    moment     TIMESTAMP   NOT NULL,
    resultat   VARCHAR(5)  NOT NULL CHECK (resultat IN ('ok', 'error'))
);

INSERT INTO departaments (id, nom, pressupost) VALUES
    (1, 'Qualitat', 29000),
    (2, 'Logística', 19000),
    (3, 'Sistemes', 54000),
    (4, 'Finances', 64000),
    (5, 'Màrqueting', 25000);

INSERT INTO empleats (id, nom, usuari, departament_id, cap_id, sou, data_alta) VALUES
    (1, 'Marc Camps', 'marc.camps', 1, NULL, 2000, '2020-06-03'),
    (2, 'Pau O''Connor', 'pau.oconnor', 3, 1, 1950, '2024-05-25'),
    (3, 'Omar Rius', 'omar.rius', 4, 2, 2350, '2026-06-13'),
    (4, 'Carla Riba', 'carla.riba', 3, 2, 2950, '2019-05-11'),
    (5, 'Hugo Haddad', 'hugo.haddad', 1, 4, 2950, '2019-05-26'),
    (6, 'Fatou Riba', 'fatou.riba', 4, 1, 1500, '2018-10-08'),
    (7, 'Irene Bosch', 'irene.bosch', 2, 2, 2550, '2023-07-03'),
    (8, 'Mireia Chen', 'mireia.chen', 2, 4, 1650, '2024-06-06'),
    (9, 'Jana Pons', 'jana.pons', 4, 1, 2600, '2017-10-17'),
    (10, 'Laia Chen', 'laia.chen', NULL, 5, 2100, '2025-08-24'),
    (11, 'Júlia Rius', 'julia.rius', NULL, 1, 2550, '2019-12-19');

INSERT INTO equips (id, nom, tipus, empleat_id) VALUES
    (1, 'EQ-001', 'sobretaula', 3),
    (2, 'EQ-002', 'portatil', 3),
    (3, 'EQ-003', 'portatil', 9),
    (4, 'EQ-004', 'portatil', 7),
    (5, 'EQ-005', 'portatil', 10),
    (6, 'EQ-006', 'sobretaula', 7),
    (7, 'EQ-007', 'sobretaula', 3),
    (8, 'SRV-01', 'servidor', NULL);

INSERT INTO tiquets (id, empleat_id, assumpte, prioritat, estat, creat_el, tancat_el) VALUES
    (1, 2, 'No va el Wi-Fi', 5, 'tancat', '2026-10-15 14:24:00', '2026-10-16 19:07:00'),
    (2, 1, 'Alta d''usuari', 5, 'en_curs', '2026-11-20 03:30:00', NULL),
    (3, 1, 'No va el Wi-Fi', 2, 'tancat', '2026-10-13 21:42:00', '2026-10-16 10:38:00'),
    (4, 2, 'Alta d''usuari', 1, 'obert', '2026-11-20 03:57:00', NULL),
    (5, 1, 'Pantalla negra', 3, 'obert', '2026-11-11 07:40:00', NULL),
    (6, 7, 'No va el Wi-Fi', 3, 'tancat', '2026-10-27 05:34:00', '2026-10-30 15:50:00'),
    (7, 5, 'Correu sospitós', 4, 'tancat', '2026-12-05 22:11:00', '2026-12-07 14:19:00'),
    (8, 2, 'Pantalla negra', 5, 'en_curs', '2026-10-07 04:34:00', NULL),
    (9, 4, 'Canvi de tòner', 4, 'obert', '2026-10-29 15:24:00', NULL),
    (10, 1, 'Disc ple', 3, 'tancat', '2026-11-22 09:31:00', '2026-11-23 08:26:00'),
    (11, 6, 'Correu sospitós', 4, 'tancat', '2026-11-28 14:34:00', '2026-11-29 09:33:00'),
    (12, 2, 'Alta d''usuari', 3, 'obert', '2026-11-11 14:50:00', NULL),
    (13, 9, 'Canvi de tòner', 3, 'en_curs', '2026-10-22 09:05:00', NULL),
    (14, 5, 'Disc ple', 4, 'en_curs', '2026-10-31 02:07:00', NULL),
    (15, 8, 'Disc ple', 3, 'obert', '2026-11-05 08:05:00', NULL),
    (16, 2, 'Disc ple', 3, 'tancat', '2026-11-20 06:48:00', '2026-11-20 13:31:00'),
    (17, 6, 'No va el Wi-Fi', 2, 'obert', '2026-10-30 12:10:00', NULL),
    (18, 4, 'Correu sospitós', 2, 'en_curs', '2026-10-29 14:50:00', NULL),
    (19, 9, 'Disc ple', 1, 'obert', '2026-12-04 08:41:00', NULL);

INSERT INTO accessos (id, usuari, ip, moment, resultat) VALUES
    (1, 'jana.pons', '203.0.113.9', '2026-12-18 08:08:12', 'ok'),
    (2, 'jana.pons', '192.168.150.22', '2026-12-18 08:21:19', 'ok'),
    (3, 'jana.pons', '192.168.150.26', '2026-12-18 08:24:33', 'ok'),
    (4, 'root', '192.168.150.23', '2026-12-18 08:34:09', 'ok'),
    (5, 'carla.riba', '203.0.113.9', '2026-12-18 08:38:57', 'error'),
    (6, 'irene.bosch', '192.168.150.24', '2026-12-18 08:45:35', 'ok'),
    (7, 'hugo.haddad', '192.168.150.27', '2026-12-18 08:54:00', 'ok'),
    (8, 'root', '192.168.150.27', '2026-12-18 08:54:57', 'ok'),
    (9, 'root', '192.168.150.28', '2026-12-18 09:04:17', 'ok'),
    (10, 'pau.oconnor', '198.51.100.44', '2026-12-18 09:16:50', 'ok'),
    (11, 'julia.rius', '192.168.150.24', '2026-12-18 09:28:58', 'ok'),
    (12, 'omar.rius', '192.168.150.27', '2026-12-18 09:41:25', 'ok'),
    (13, 'julia.rius', '192.168.150.22', '2026-12-18 09:46:57', 'ok'),
    (14, 'irene.bosch', '198.51.100.44', '2026-12-18 09:47:23', 'error'),
    (15, 'carla.riba', '192.168.150.27', '2026-12-18 09:53:25', 'ok'),
    (16, 'mireia.chen', '192.168.150.25', '2026-12-18 09:56:17', 'ok'),
    (17, 'carla.riba', '192.168.150.29', '2026-12-18 10:10:04', 'ok'),
    (18, 'jana.pons', '198.51.100.44', '2026-12-18 10:16:09', 'error'),
    (19, 'marc.camps', '192.168.150.24', '2026-12-18 10:25:32', 'ok'),
    (20, 'mireia.chen', '198.51.100.44', '2026-12-18 10:38:48', 'error'),
    (21, 'hugo.haddad', '203.0.113.9', '2026-12-18 10:44:27', 'error'),
    (22, 'root', '192.168.150.21', '2026-12-18 10:56:43', 'ok'),
    (23, 'laia.chen', '203.0.113.9', '2026-12-18 11:00:59', 'ok'),
    (24, 'laia.chen', '198.51.100.44', '2026-12-18 11:04:37', 'error'),
    (25, 'laia.chen', '192.168.150.29', '2026-12-18 11:14:14', 'ok'),
    (26, 'root', '192.168.150.21', '2026-12-18 11:22:14', 'ok'),
    (27, 'carla.riba', '198.51.100.44', '2026-12-18 11:33:54', 'error'),
    (28, 'root', '192.168.150.23', '2026-12-18 11:43:05', 'ok'),
    (29, 'laia.chen', '198.51.100.44', '2026-12-18 11:54:46', 'error'),
    (30, 'julia.rius', '203.0.113.9', '2026-12-18 12:01:24', 'error'),
    (31, 'omar.rius', '192.168.150.22', '2026-12-18 12:03:21', 'ok'),
    (32, 'laia.chen', '198.51.100.44', '2026-12-18 12:16:34', 'error'),
    (33, 'laia.chen', '198.51.100.44', '2026-12-18 12:20:24', 'ok'),
    (34, 'omar.rius', '192.168.150.26', '2026-12-18 12:28:56', 'ok'),
    (35, 'carla.riba', '198.51.100.44', '2026-12-18 12:33:00', 'error'),
    (36, 'mireia.chen', '192.168.150.26', '2026-12-18 12:45:03', 'ok'),
    (37, 'pau.oconnor', '192.168.150.29', '2026-12-18 12:46:24', 'ok'),
    (38, 'laia.chen', '203.0.113.9', '2026-12-18 12:53:54', 'error'),
    (39, 'marc.camps', '198.51.100.44', '2026-12-18 13:06:42', 'error'),
    (40, 'irene.bosch', '192.168.150.25', '2026-12-18 13:10:09', 'ok');

