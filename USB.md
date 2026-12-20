# Serieller Empfang / Serial reception

## Erste Hilfe

**Vorläufige Hinweise für die ungetestete Hardwareinstallation.** Prüfe zuerst, an welcher Stelle die Daten ausbleiben.

Laut [Buddy-Produktseite](https://www.smongle.at/produkt/buddy/) ist **Cloud+ (Beta) für ein Jahr im Buddy-Kaufpreis enthalten**. Während der Beta kannst du ein Intervall von **1 bis 15 Minuten** wählen. Die [Herstellerübersicht mit Produktfotos](https://www.smongle.at/buddy/) nennt monatliche API-Gebühren je nach Aktualisierungsrate. Prüfe vor Ablauf des enthaltenen Jahres die dann geltenden Konditionen. Eine dauerhaft kostenlose Nutzung ist nicht zugesichert. HACS schaltet die API nicht frei.

**PUSH über USB.** Der Buddy sendet im gewählten Intervall automatisch JSON über USB-C mit **115200 Baud, 8N1** (8 Datenbits, keine Parität, 1 Stoppbit). Die Integration nutzt bewusst PUSH und benötigt keine aktiven Abfragen. Der optionale PULL-Befehl `api\n` (api gefolgt von einem Zeilenumbruch) liefert zwischen zwei Aktualisierungen nur den letzten Datenstand.

**PUSH-Intervall einstellen.** Wähle bei der Einrichtung oder unter „Konfigurieren“ bei „Erwartetes PUSH-Intervall (Minuten)“ denselben Wert wie beim Anbieter (1 bis 15 Minuten). Diese Einstellung steuert nur die Überwachung in Home Assistant. Sie ändert den Buddy nicht. Auch nach einem Upgrade gilt ohne Auswahl 1 Minute. Bei längeren Intervallen bitte anpassen.

Die Messung bleibt für zwei Intervalle plus 60 Sekunden gültig. Bei 1, 5 und 15 Minuten sind das 3, 11 und 31 Minuten. Ein ausgefallenes Paket wird überbrückt. Nach Ablauf meldet die Integration beim nächsten Prüftakt `stale`. Ein erkannter USB-Abbruch macht die Messwerte sofort unverfügbar.

| Beobachtung | Nächster Schritt |
|---|---|
| Buddy leuchtet, fehlt aber in der Liste | Datenkabel und USB-Port am HA-Rechner prüfen. Danach USB-Zuordnung in VM oder Container prüfen. Die LED bestätigt keine Datenübertragung. |
| `disconnected` | Unter Konfigurieren den Pfad kontrollieren. Zugriffsrechte und Belegung durch andere Programme prüfen. Keinen zweiten seriellen Leser starten. |
| `waiting` bleibt bestehen | Erst aktuelle Werte in App oder Portal prüfen, dann Konto, 2,4-GHz-WLAN, Internet, API-Freischaltung und gewähltes PUSH-Intervall prüfen. |
| `stale` trotz Paketempfang | Der letzte Empfang kann ein Duplikat sein. Zeit der Quelldaten, Internet und gewählte Aktualisierungsrate prüfen. |
| `online`, einzelne Werte fehlen | Fehlende Felder bleiben unverfügbar. Bei EG-Daten zusätzlich die Option und deaktivierte Entitäten prüfen. |
| Keine Energiekurve | Kumulative kWh-Zähler und verfügbare Statistiken prüfen. Nach der Einrichtung kann es dauern, bis Statistikdaten vorliegen. |

Die Integration prüft alle fünf Sekunden den Empfangszustand. Das ist keine Abfrage des Buddy und keine garantierte Aktualisierungsrate.

## English

**Provisional troubleshooting for an untested hardware installation.** Start with the first point where data is missing.

The [Buddy product page](https://www.smongle.at/produkt/buddy/) states that **one year of Cloud+ (Beta) is included in the Buddy purchase price**. During the beta, you can select an interval of **1 to 15 minutes**. The [manufacturer overview with product photos](https://www.smongle.at/buddy/) lists monthly API fees depending on the update rate. Check the terms before the included year ends. Continued free access is not guaranteed. HACS does not activate the API.

**USB PUSH.** The Buddy automatically sends JSON over USB-C at the selected interval using **115200 baud, 8N1** (8 data bits, no parity, 1 stop bit). This integration deliberately uses PUSH and needs no active requests. The optional PULL command `api\n` (api followed by a newline) returns the last available data between updates.

**Set the expected PUSH interval.** During setup or under Configure, match “Expected PUSH interval (minutes)” to the provider setting (1 to 15 minutes). This only controls monitoring in Home Assistant. It does not configure the Buddy. Existing entries default to 1 minute until changed.

Readings stay valid for two intervals plus 60 seconds. For 1, 5 and 15 minutes this gives 3, 11 and 31 minutes. One missed packet is tolerated. The next check after expiry reports `stale`. A detected USB disconnect makes readings unavailable immediately.

| Symptom | What to check |
|---|---|
| Light on, no serial port listed | Check the data cable and HA host port, then VM or container passthrough. Power alone does not confirm data transfer. |
| `disconnected` | Check the path under Configure, permissions and competing software. Avoid opening a second serial reader. The integration retries every five seconds. |
| Persistent `waiting` | The port is open. Check current readings in the app or portal, account pairing, 2.4 GHz Wi-Fi, internet, API activation and automatic output. |
| `stale` despite packet reception | No new source timestamp within the configured freshness window. Duplicates update reception time only. Check the source clock, internet and selected interval. |
| `source_time_reversed` | An older timestamp arrived while data was fresh. Check the device clock and daylight saving change. |
| `online` but some readings missing | Individual fields may be absent. Check the community option and disabled entities as appropriate. |
| Empty Energy chart | Check cumulative kWh meters and statistics availability. Allow time for statistics to accumulate. |

The five-second monitoring loop does not request readings or set the device update rate. The serial reader expects UTF-8 JSON with status ok, a valid YYYYMMDDHHMM timestamp and at least one numeric personal measurement. Each open sets and verifies 115200 baud, 8N1 with flow control off. A mismatch closes the port and triggers a retry. Actual firmware compatibility remains unverified.

[Zurück zur Anleitung / Back to setup](README.md)

## Technische Details

Linux/POSIX mit Event Loop und add_reader. Beim Einrichten werden nur Verzeichnisnamen und Symlink-Ziele aufgelistet, keine Ports zur Identifikation geöffnet. Die Auswahl ist keine Modellerkennung. Manuell akzeptiert werden ttyUSB, ttyACM, ttyS und ttyAMA mit Ziffern sowie einfache by-id/by-path-Namen unter /dev/serial. Andere alte Pfade vor einer Migration prüfen.

Der Reader öffnet den gewählten TTY lesend, nicht blockierend und ohne kontrollierendes Terminal. Er prüft isatty, setzt flock, TIOCEXCL und Raw-Modus. Kein Schreibbefehl. Öffnen und Ändern der Terminalparameter kann je nach Treiber dennoch Steuersignale beeinflussen. Bei jedem Öffnen setzt die Integration mit termios 115200 Baud, 8N1 und deaktiviert die Flusskontrolle. Sie liest die Parameter zurück. Bei Abweichung schließt sie den Port und versucht es erneut. Kompatibilität mit abweichenden Firmwareständen und schreibgeschütztem Descriptor auf Linux ist praktisch zu testen.

UTF-8-JSON-Objekte können fragmentiert, aneinandergereiht, kompakt oder eingerückt eintreffen. Der Scanner zählt Klammern außerhalb von Strings. Grenze 65.536 Byte je Objekt und 20 Sekunden ab Objektbeginn, geprüft bei Eingang und im Überwachungstakt. Nach stark beschädigten Fragmenten kann bis zur Resynchronisation ein Folgepaket verloren gehen.

Erforderlich sind Status ok, ein gültiges Datum YYYYMMDDHHMM und mindestens eine numerische persönliche Messung. Fehlende oder null-Werte werden unverfügbar. Falsche Typen bei persönlichen Werten verwerfen das Paket. Einzelne Diagnosewerte werden beim Anzeigen geprüft. Der Statussensor zeigt daher keine Buddy-Fehlercodes.

| Zustand | Bedeutung und Prüfung |
|---|---|
| waiting | Anschluss offen, gültiges Paket abwarten. Bei Dauerzustand Format und Firmware klären. |
| online | Neue Quellzeit innerhalb der konfigurierten Frist. Keine Garantie für absolute Uhrzeit. |
| stale | Keine neue Quellminute innerhalb der konfigurierten Frist. Empfang, Stromversorgung und Geräteuhr prüfen. |
| disconnected | Pfad, Durchreichung, Berechtigungen und exklusiven Zugriff prüfen. Neuer Versuch im 5-Sekunden-Takt. |
| source_time_reversed | Ältere Quellzeit während der Frischefrist verworfen. Geräteuhr und Zeitumstellung prüfen. |

Der Empfangszeitpunkt ist UTC und zählt auch Duplikate. Diese erneuern keine Messwerte. Die Quelle enthält keine Zeitzone. Nach Ablauf der Frist kann ein älteres Paket eine neue Zeitbasis setzen, nach einer Trennung ebenfalls erst nach Ablauf der Frist. Das hilft bei Uhrenwechseln, kann jedoch verspätete historische Daten zulassen. Wiederholte identische Minuten bleiben veraltet. Kein automatischer Ausgleich bei Zählerrückgängen. Vor Freigabe Auswirkungen auf Statistiken prüfen.

Die Aktion smongle_buddy.restart_reader öffnet den Empfang erneut. Sie ist für den normalen Betrieb unnötig. Die Diagnosedatei enthält nur Zustand und Paketanzahlen. Lokale HA-Einträge enthalten den gewählten Port. HA-eigene Protokolle und Sicherungen separat schützen.

## USB und Messalter / USB and measurement age

Die vorhandene Entität **Verbindung** behält ihre Zustände. Ihre Attribute trennen Port und Datenqualität. The existing **Connection** entity keeps its states and exposes separate attributes.

| Attribut | Deutsch | English |
|---|---|---|
| `usb_connected` | Serieller Port erfolgreich geöffnet, auch bei `waiting` oder `stale` | Serial port open, even when waiting or stale |
| `push_interval_minutes` | Erwarteter Abstand in Minuten | Expected interval in minutes |
| `stale_after_seconds` | Frist = 120 × Minuten + 60 | Timeout in seconds = 120 × minutes + 60 |
| `last_measurement_received` | UTC-Empfang der letzten neuen Messung | UTC receipt of last new reading |
| `measurement_age_seconds` | Alter seit diesem Empfang, bei Sendepause etwa minütlich aktualisiert | Age since receipt, refreshed about once per minute during silence |

Vor der ersten Messung sind beide Zeitangaben leer. Das Alter basiert auf der monotonen Systemuhr und bleibt bei einer USB-Trennung erhalten, solange derselbe Reader läuft. Nach Wiederverbindung muss eine neue Quellminute eintreffen. Das erste Paket darf nach Öffnung bis zur gleichen Frist ausbleiben. Ein neuer Reader nach HA-Neustart oder Konfigurationswechsel beginnt ohne Historie.

Both times are empty until the first reading. Monotonic age survives a USB disconnect within the same reader. A duplicate after reconnect does not restore readings. Initial silence uses the same timeout from opening. A new reader after HA restart or configuration reload starts without history.
