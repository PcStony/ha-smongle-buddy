# Phase 3 – Praxistest Smongle Buddy 1.1.0-beta.2

**Ergebnis: Testumgebung fehlt. Keine Freigabe für eine öffentliche Version empfohlen.** Die Vorprüfung liefert weder einen Nachweis für Inkompatibilität noch einen erfolgreichen Linux- oder Home-Assistant-Test.

## Ausgeführt

- Versionsfeld des lokalen Manifests geprüft. Es enthält 1.1.0-beta.2.
- Projekt einschließlich versteckter Dateien nach virtueller Umgebung, VM-Abbildern, lokalen Installationspaketen und Containerdefinitionen durchsucht. Keine geeignete Umgebung gefunden.
- Lokale Werkzeugverfügbarkeit geprüft. wsl.exe --list --quiet meldete, dass WSL nicht installiert ist (Exitcode 1). Docker, Podman, nerdctl, QEMU, VBoxManage, vmrun und Get-VM waren in der Sitzung nicht als Befehle verfügbar. Das schließt anderswo installierte Software nicht aus.
- Das verfügbare Python 3.14.10 läuft unter Windows. Im isolierten Python-Suchpfad waren homeassistant und voluptuous nicht auffindbar. Keine lokal ausführbaren HACS- oder Hassfest-Prüfwerkzeuge gefunden.
- USB.md zum Messalter und zur Gültigkeit gelesen. Die Begriffe werden über Frist, Empfang und Duplikate erklärt. Ein gemeinsames Beispiel würde die verstreuten Aussagen für Einsteiger verständlicher machen.

## Beispiel zur Messwertgültigkeit

Bei fünf Minuten PUSH-Intervall beträgt die Frist elf Minuten. Sechs Minuten nach Empfang der letzten neuen Messung ist sie sechs Minuten alt und bei durchgehend offenem Anschluss noch gültig. Ein Duplikat aktualisiert den Paketempfang, setzt das Messalter aber nicht zurück. Nach mehr als elf Minuten ohne neue Messung meldet der nächste Prüftakt stale, auch wenn USB noch verbunden ist. Ein erkannter USB-Abbruch macht die Werte sofort unverfügbar. Das Alter zählt ab lokalem Empfang einer neuen Messung und belegt nicht deren tatsächliches Alter am Zähler. Dies ist eine Illustration der Dokumentation, kein Messergebnis.

## Nicht ausgeführt

| Prüfung | Fehlender Nachweis |
|---|---|
| Linux-Pseudoterminal | Linux-Kernel, Öffnen und erneutes Öffnen, Exklusivsperren, 115200 Baud und 8N1 am virtuellen TTY |
| Home Assistant | Geeignete Core-Version, virtuelle Geräteauswahl, Config Flow, Optionen und tatsächliche Entitätserstellung mit und ohne EG |
| Laufzeit | PUSH von 1 bis 15 Minuten, Paketverlust, Fristablauf, getrennte USB-Anzeige und Wiederverbindung im echten HA-Ereignisablauf |
| Upgrade 1.0.1 auf Beta 2 | Synthetischer Altbestand, YAML-Import, Geräte-, Entitäts- und Statistik-IDs, Einheiten, historische Summen und Duplikate vor und nach Update |
| HACS und Hassfest | Ausführung und Validierungsprotokolle |

In Phase 3 wurden keine Testfälle gestartet. Die 21 früheren Offline-Tests aus Phase 2 wurden nicht wiederholt und ersetzen diese Nachweise nicht. Es liegt kein Laufzeitfehler der Integration aus dieser Phase vor, da die Ausführung bereits vor dem Start blockiert war.

## Voraussetzung zur Fortsetzung

Eine ausdrücklich freigegebene isolierte Linux-Umgebung mit Python, PTY-Unterstützung, passender Home-Assistant-Core-Testinstallation und rein synthetischem Recorder-Bestand bereitstellen. Vor dem HA-Test die Zuordnung des virtuellen TTY zu einem vom Portfilter unterstützten Testpfad klären. Keine echten USB-Geräte durchreichen. Anschließend die offenen Prüfungen einschließlich der Validierungswerkzeuge separat protokollieren.

Gemäß Stoppvorgabe keine Installation, keine Systemkonfiguration, keine Verbindung zu Home Assistant oder Buddy und keine Veröffentlichung. Nur dieser Bericht wurde ergänzt. Quellcode, Tests und bestehendes ZIP blieben unverändert.
