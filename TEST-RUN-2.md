# Smongle Buddy 1.1.0-beta.2 · Reparatur und Uploadplan für Lauf 2

**Lauf 2 auf GitHub steht aus. HACS ist nicht bestanden.** Grundlage sind die gemeldeten Ergebnisse von Lauf 1 und der lokale Vergleich mit dem geprüften Uploadarchiv. Kein Zugriff auf das private Repository. Änderungen, die online seit dem ersten Upload erfolgt sind, vor dem Überschreiben abgleichen.

| Job | Lauf 1 laut Projektinhaber | Stand für Lauf 2 |
|---|---|---|
| offline | bestanden | Gleiche 21 Tests, nur Voluptuous-Testersatz für Schema-Import erweitert. Lokal 21 bestanden. |
| linux-pty | bestanden | Testdatei unverändert. Lokal unter Windows übersprungen. |
| home-assistant | Installation gescheitert | Offizielles Plugin, sechs vorgesehene Testfälle einschließlich echter YAML-Validierung und Import. Kein lokaler Core-Lauf. |
| hassfest | Manifestfehler und Schema-Warnung | Schlüssel sortiert, CONFIG_SCHEMA definiert. Erneute Action ausstehend. |
| hacs | privates Repository abgewiesen | Der gesamte Job läuft nur bei öffentlicher Sichtbarkeit. Privat wird er als skipped angezeigt. Kein Ersatzjob, keine unterdrückten Fehler und kein Validierungsnachweis. |

## Fachliche Änderungen

- Core und pytest-homeassistant jeweils 2026.12.3, Python 3.14 ab 3.14.2. Laut [offizieller Paketbeschreibung](https://pypi.org/project/pytest-homeassistant/) müssen die Releases übereinstimmen. Das alte Plugin darf nicht parallel installiert werden. [Core-Release](https://pypi.org/project/homeassistant/2026.12.3/). Der Ubuntu-Job verwendet ein neues venv, pip check und einen expliziten Versionsvergleich. Transitive Abhängigkeiten und reale Ausführung bleiben zu prüfen.
- MockConfigEntry kommt aus pytest_homeassistant.common. Das Plugin aktiviert Custom Integrations von sich aus. pytest.ini konfiguriert asyncio, den Projektpfad und die HA-Testauswahl. Nur das eigenständige respx-Pytest-Plugin wird deaktiviert, damit HA seinen HTTPX-Alias rechtzeitig setzt. Offline-Mocks niemals im selben Prozess laden.
- [Hassfest](https://github.com/home-assistant/core/blob/dev/script/hassfest/manifest.py) erwartet domain und name zuerst, danach alphabetische Reihenfolge. iot_class steht jetzt vor issue_tracker. Kein Manifestwert wurde verändert.
- Das optionale YAML-Objekt smongle_buddy verlangt bei Vorhandensein serial_port nach der bisherigen Pfadregel. push_interval ist optional und akzeptiert ganze Zahlen von 1 bis 15. Ohne Intervall bleibt der Importstandard 1 Minute. Andere HA-Domänen passieren unverändert. Ein reines Config-Entry-Schema würde den gewollten Import ausschließen. Bestehende UI-, Import- und Optionspfade, Sensoren und Unique IDs bleiben erhalten.
- Der [HACS-Job](https://www.hacs.xyz/docs/publish/action/) bleibt vollständig definiert. Auch bei grünem Gesamtlauf bedeutet ein übersprungener Job keine erfolgreiche HACS-Validierung. Bei einer später gesondert beschlossenen öffentlichen Freigabe den echten Lauf prüfen. Keine Sichtbarkeitsänderung für diesen Test erforderlich.

## Uploadplan für das private Repository

1. Im privaten Repository den Zielbranch und die bisherigen Dateien prüfen. Die vorhandenen Remote-Dateien wurden hier nicht ausgelesen. Als Basis dient das lokale GitHub-Paket vor Lauf 1.
2. Das Änderungs-ZIP separat entpacken. Es enthält die nachfolgend genannten zwölf Dateien direkt relativ zur Repository-Wurzel. Das vollständige ZIP ist eine alternative Arbeitskopie. Keine Archive selbst hochladen und keinen zusätzlichen Ordner oberhalb von custom_components anlegen.
3. In der Repository-Wurzel die Dateien aus dem Änderungspaket mit den dortigen Versionen vergleichen. Vorhandene abweichende Änderungen erhalten. Punktdateien sichtbar machen. Bei Verwendung des Web-Uploads die Pfade in der Vorschau kontrollieren. Fehlende versteckte Dateien im Webeditor über ihren genauen Pfad ergänzen. Insbesondere .gitignore ist lokal vorhanden, wurde aber laut Auftrag beim ersten Upload ausgelassen.
4. Folgende Pfade in einer gemeinsamen Änderung übernehmen. Die Punktdateien müssen ebenfalls vorhanden sein.

| Pfad | Zweck |
|---|---|
| .gitignore | Fehlende Ausschlussregeln im Root ergänzen |
| pytest.ini | Neue Testkonfiguration im Root |
| .github/workflows/checks.yml | Versionskontrolle und HACS-Bedingung |
| tests/ha/requirements.txt | Gleiche Versionen von Core und Testplugin |
| tests/ha/test_core.py | Importwechsel und zwei YAML-Tests |
| tests/test_offline.py | Kompatibler Schema-Testersatz |
| custom_components/smongle_buddy/manifest.json | Sortierung |
| custom_components/smongle_buddy/__init__.py | YAML-Schema |
| README.md | Aktueller Prüfstand |
| PHASE3B.md | Historischen Stand kennzeichnen |
| THIRD_PARTY_LICENSES.md | Bisherigen Eintrag durch pytest und offizielles Apache-2.0-Plugin ersetzen |
| TEST-RUN-2.md | Abschlussbericht und Uploadplan |

5. Vor einem eigenen Commit die Vorschau auf alle zwölf Pfade prüfen. Kein Release und keine Änderung der Repository-Sichtbarkeit. Ein Push startet den Workflow. Ein erneuter Start des alten Laufs würde dessen alten Quellstand verwenden.
6. In Actions die neue Commit-ID prüfen. Erwartet sind vier ausgeführte Jobs und ein übersprungener HACS-Job. Beim Core-Job Installationsschritt, pip check, Versionsvergleich, Testermittlung und alle sechs Fälle kontrollieren. Bei Hassfest das Log auch auf verbliebene Warnungen lesen. Fehlschläge nicht mit dem HACS-Skip verwechseln.

## Lokale Prüftiefe

Geprüft werden Syntax der Python- und JSON-Dateien, INI-Konfiguration, Jobbedingungen, Manifestwerte und -reihenfolge, unveränderte Sensor- und Linux-Testdateien, bekannte Geheimnis- und Gerätekennungsmuster sowie die Archiveinträge gegen den Projektstand. Die Workflow-Prüfung ist statisch. Sie ersetzt weder GitHub Actions noch eine vollständige YAML- und Hassfest-Auswertung. Keine Prüfung einer produktiven HA-Instanz, kein echter USB-Empfang.
