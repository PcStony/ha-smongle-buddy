# AS-TECHX · Lokale Entwicklungsprüfung

## Herkunft und Grenzen

Ausgangspunkt war der vollständige lokale Ausgabeordner smongle_buddy des Projekts vom 13.10.2026, Manifest 1.0.1. Die im Bestandsbericht vom 20.12.2026 geprüfte zusätzliche sensor.py-Kopie vom 24.10. war bytegleich. Kein Nachweis der produktiv installierten Version. Der Generator las lokal __init__.py, protocol.py und sensor.py. Die übrigen Komponenten entstanden anhand des Bestandsberichts und der zuvor geprüften Struktur neu. Die bisherigen Testszenarien wurden mit künstlichen Daten neu formuliert.

Die Originaldateien blieben außerhalb des Schreibziels. Kein HA-Zugriff, kein serieller Zugriff, kein Neustart, keine YAML- oder Dashboardänderungen, kein Git-Repository und kein Upload. Testumgebung und Hilfsskripte liegen außerhalb des Pakets. Der Produktivzustand wurde nicht zum Vergleich abgefragt.

## Prüfung 1.1.0-beta.2

21 Offline-Tests bestanden. Alle 15 Intervalle wurden mit virtueller Zeit auf reguläre Pakete, anfängliche Stille, fehlende Pakete, Grenzwerte, Duplikate und Wiederanlauf geprüft. Simulierte Systemaufrufe prüfen Baudrate, Datenbits, Parität, Stoppbit, Fehler beim Rücklesen und erneutes Öffnen. Das Messalter wird auch im getrennten Zustand weitergeführt. Die Felddefinitionen wurden mit dem vorherigen ZIP verglichen.

Unter Windows wurde der zusätzliche Linux-Test übersprungen. Keine lokale Linux-Laufzeit verfügbar. Unter Linux im Projektordner separat `python -I -B tests/test_linux_pty.py -v` ausführen. Der Test verwendet nur ein eigenes Pseudoterminal und prüft zweimaliges Öffnen mit Leserechten, Exklusivsperren, Raw-Modus, Rücklesen und synthetischen Empfang. Er ist auch im lokalen Workflow vorgesehen. Eine PTY-Prüfung würde keinen Nachweis für physische USB-Treiber ersetzen.

Offen bleiben Linux-Lauf, reale Treiberkompatibilität, HA-Dialog und Registry, Langzeitstatistik, HACS und Hassfest. Bei 15 Minuten wird ein stiller Ausfall erst nach gut 31 Minuten erkannt. Das ist der Preis für die Toleranz eines verlorenen Pakets. Bei einer erkannten USB-Trennung gibt es keine Wartefrist.

## Frühere Nachweise aus Beta 1

16 Offline-Tests in isolierter Python-3.14-Umgebung bestanden. Abgedeckt sind Fragmentierung, mehrere Formate, Größe und Timeout, ungültige Pakete, fehlende Werte, Einheiten, Duplikate, Rücksprung, Tages- und saisonale Uhrwechsel, EOF, simulierte Trennung und Wiederverbindung, Konfigurationslogik, bisherige IDs, EG-Auswahl, Portfilter, Übersetzungsschlüssel und Diagnosefilter. Der Lasttest durchlief 20.000 synthetische Objekte im Parser. Kein Dauertest des HA-Prozesses. Eine Warnung wegen des simulierten belegten Ports ist erwartet. Im ersten Lauf scheiterten zwei Fälle an einem doppelten Argument des Testgenerators. Nach Korrektur und drei Zusatzfällen war der Lauf erfolgreich.

Python-Syntax und JSON lokal geprüft. Die 25 Feldbeschreibungen wurden textuell mit der Vorlage verglichen. HA, Voluptuous, Event Loop am echten TTY und Registry werden durch diese Tests nicht validiert. Der doppelte Eintrag wird im Test über eine simulierte HA-Abbruchfunktion behandelt. Die Uhrwechseltests prüfen Zeitfolgen ohne Zeitzonendatenbank. Keine Messung realer Last oder statistischer Kontinuität.

## Freigabestatus

Noch nicht veröffentlichungsreif. HACS und Hassfest sind als Workflow vorbereitet, lokal mangels Toolchain und Repository nicht ausgeführt. YAML und Actions nicht durch echte Runner geprüft. Vorab Manifest-URLs durch freigegebene Ziele ersetzen, Codeowners eintragen, eigenes freigegebenes Icon und öffentliche Metadaten ergänzen. Workflow-Versionen prüfen und auf geprüfte Commits festlegen. Beta-Versionserkennung, unterstützte HA-Versionen, Optionen, übersetzte Texte und HACS-Download später praktisch prüfen.

## Isolierter Abnahmetest nach gesonderter Freigabe

1. Wegwerfbare Linux-HA-Testinstanz ohne Produktivzugang, Backups oder USB-Durchreichung verwenden. Mit synthetischem virtuellen TTY unter unterstütztem Testpfad arbeiten. Keine produktiven Daten kopieren.
2. Frische Einrichtung mit und ohne EG testen. Prüfen, dass 16 bzw. 21 Entitäten standardmäßig aktiv sind. Portwechsel, Reload, Neustartaktion, Entfernen und erneutes Einrichten auf verwaiste Reader prüfen.
3. Separat bereinigte 1.0.1-Testinstallation mit künstlichem YAML-Import, Eintrag, geänderten Entity IDs und künstlichen Langzeitstatistiken vorbereiten. Snapshot anlegen. Nur Komponentencode austauschen, Eintrag nicht löschen.
4. Gerätezahl, Zuordnung, 25 Unique IDs, selbst gewählte Entity IDs, Statistik-IDs, Einheiten und Summen vor und nach Upgrade vergleichen. YAML erneut importieren. Bei Duplikaten, Historienbruch oder unerwartetem Zählerreset Test abbrechen und Test-Snapshot wiederherstellen.
5. Mindestens 48 Stunden simulierten Betrieb mit Wiederanschluss, ungültigen Paketen, Rücksprüngen und Zählerrücksetzungen prüfen. Speicher, Recorder-Wachstum, Event-Loop-Warnungen sowie Diagnose- und Logausgaben prüfen. Erst danach über Veröffentlichung entscheiden.

## Dateien

- `.github/workflows/checks.yml`
- `.gitignore`
- `CHANGELOG.md`
- [LICENSE](LICENSE) · MIT, Copyright (c) 2026 AS-TECHX
- `README.md`
- `REVIEW.md`
- `SENSORS.md`
- `USB.md`
- `custom_components/smongle_buddy/__init__.py`
- `custom_components/smongle_buddy/config_flow.py`
- `custom_components/smongle_buddy/diagnostics.py`
- `custom_components/smongle_buddy/fields.py`
- `custom_components/smongle_buddy/manifest.json`
- `custom_components/smongle_buddy/ports.py`
- `custom_components/smongle_buddy/protocol.py`
- `custom_components/smongle_buddy/reader.py`
- `custom_components/smongle_buddy/sensor.py`
- `custom_components/smongle_buddy/serial_settings.py`
- `custom_components/smongle_buddy/services.yaml`
- `custom_components/smongle_buddy/strings.json`
- `custom_components/smongle_buddy/translations/de.json`
- `custom_components/smongle_buddy/translations/en.json`
- `hacs.json`
- `tests/test_linux_pty.py`
- `tests/test_offline.py`
