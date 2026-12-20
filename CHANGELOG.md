# 1.1.0-beta.2

- Erwartetes PUSH-Intervall in Einrichtung und Optionen, optional als ganzzahliges `push_interval` beim ersten YAML-Import. Bestehende Einträge ohne Angabe behalten die bisherige 180-Sekunden-Grenze.
- Frist von zwei Intervallen plus einer Minute, auch beim Warten auf das erste Paket. Separater USB-Status und Messalter als Attribute. Keine Datenfreigabe durch Duplikate nach USB-Trennung.
- 115200 Baud und 8N1 bei jedem Öffnen setzen und prüfen. Automatischer Neuversuch bei Konfigurationsfehler.
- Linux-PTY-Test und erweiterte synthetische Tests. Keine Änderung an Sensor-IDs, Einheiten oder Statistikklassen.

# 1.1.0-beta.1 gegenüber 1.0.1

- Unveränderte Domain, Config-Entry-Version 1, Gerätekennung, Entitäts-IDs auf Unique-ID-Ebene, Feldreihenfolge, Einheiten, Skalierungen und Statistikklassen. Keine Registry-Schreibmigration. Anzeigenamen jetzt übersetzt, automatisch erzeugte Objekt-IDs bei Neuinstallation können abweichen.
- USB-Auswahlliste mit Aliaspriorität, manueller Eingabe, Pfadprüfung, Optionsdialog und Reload. Persönlichen Standardpfad entfernt. YAML-Import und Einzelgerät beibehalten.
- Reader und Feldtabelle ausgelagert. Lesender TTY-Zugriff, Prüfung des Anschlusses, Aufräumen bei Öffnungsfehlern, Abmelden des Stop-Listeners und Schutz gegen Neustart nach Stop. Exklusivität, 5-Sekunden-Takt, Paketgrenzen und Neustartaktion erhalten.
- JSON-Scanner ersetzt Zeilenrahmung. Verschachtelung, Escapes und kompakte Pakete unterstützt. Zahlenbetrag unter 1e100. Teilpakete mit mindestens einer persönlichen Messung erlaubt. Fehlende Werte werden nicht fortgeschrieben.
- Zeitbasis nach Trennung zurückgesetzt, Rücksprung nach Ablauf der Frischefrist zulässig. Keine bestätigte Zeitzonenkonvertierung.
- Neue UI-Einträge mit optionaler EG. Bei deaktivierter EG landen keine EG-Felder im gespeicherten Reader-Zustand. EG-Name, Intervallreihen und Quellzeit standardmäßig deaktiviert. Gemeinschaftskennzeichnung präzisiert. Diagnoseexport auf Zähler und Zustand begrenzt.
- Deutsche und englische Texte, Servicebeschreibung, neues Manifest mit Platzhalteradressen, HACS-Metadaten, Offline-Tests, Workflow, Dokumentation und Ausschlussliste. Keine privaten Vorlagen, alten Testdaten oder Cachedateien übernommen.
