# Phase 3B · Privates Testpaket für 1.1.0-beta.2

> Historischer Plan vor Lauf 1. Für den aktuellen Stand gilt [Testlauf 2](TEST-RUN-2.md). Das alte Plugin und die früheren Startanweisungen unten gehören zum damaligen Versuch. HACS ist im privaten Repository übersprungen.

**Stand vor dem ersten GitHub-Lauf.** Das Paket ist zur Erprobung vorgesehen. Es gibt keine Freigabe zur Veröffentlichung. Die Komponenten-Dateien unter custom_components bleiben gegenüber dem Beta-2-Archiv unverändert. PHASE3.md und REVIEW.md beschreiben frühere Prüfstände.

## Lokaler Befund

Unter Windows liefen 21 Offline-Tests erfolgreich in einem eigenen Python-Prozess. Die beiden absichtlich simulierten Verbindungsfehler erzeugten Warnungen. Der separate Linux-Test meldete einen Skip. Kein HA-Core-Lauf, kein Ubuntu-Lauf, kein HACS oder Hassfest und keine Installation auf dem Laptop. Die lokale Syntaxprüfung ersetzt keinen GitHub-Workflow-Lauf.

## Fünf voneinander unabhängige Jobs

| Job | Was ein erfolgreicher Lauf belegen soll |
|---|---|
| offline | 21 bestehende Tests mit simulierten Modulen, u. a. alle 15 Intervalle, Paketfehler, Ausfälle, Identitäten und 20.000 synthetische Nachrichten |
| linux-pty | Echtes Ubuntu-Pseudoterminal zweimal lesend öffnen, Exklusivsperren, 115200 Baud und 8N1 zurücklesen, je zwei fragmentiert gelesene JSON-PUSH-Nachrichten dekodieren, keine Rücksendung beobachten |
| home-assistant | Temporäres venv, Core 2026.12.3, eigene Testinstanzen aus dem Community-Testplugin. Drei Config-Flow-Fälle für 1, 5 und 15 Minuten, EG aus/an, 17 bzw. 25 Registry-Einträge und 16 bzw. 21 aktivierte Sensoren, Wechsel auf 7 Minuten, einmaliger PTY-Wechsel bei 15 Minuten sowie ein Altbestandsfall |
| hassfest | Offizielle Struktur- und Metadatenprüfung der Custom Component |
| hacs | Offizielle Repository-Prüfung mit Kategorie integration, ohne ausgeschlossene Regeln und ohne PR-Kommentar |

**Trennung der Tests.** Die Offline-Suite ersetzt Module im Prozess. Darum kein pauschales pytest über alle Tests starten. Der HA-Job führt ausschließlich `python -m pytest -v --asyncio-mode=auto tests/ha` aus. Die Auswahl im Dialog erhält nur einen erfundenen Port. Der Test ersetzt die Portliste und leitet das Öffnen ausschließlich an das selbst erzeugte PTY weiter. Die echte USB-Auflistung und physische Adapter sind damit nicht getestet. Der virtuelle Sender schreibt nur synthetische Pakete. Die Intervalle werden im HA-Test konfiguriert und deren Fristen kontrolliert. Der Ablauf aller 15 Wartezeiten wird nur offline mit simulierter Zeit geprüft.

**Migrationsgrenze.** Der Test erzeugt einen Eintrag der Version 1 ohne neue Optionen, ein Gerät und 25 zuvor benannte Sensoren aus einem unabhängig festgelegten 1.0.1-Schema. Nach dem Laden von Beta 2 vergleicht er Registry-IDs, Entity IDs, Unique IDs und Gerätezuordnung. Ein erneuter Import muss abbrechen. Bei beiden Gesamtzählern werden kWh, Wert und total_increasing geprüft. Das ist keine echte Ausführung des alten Codes und keine Übernahme einer Recorder-Datenbank. Ein Zweiversionstest mit künstlicher Datenbank, Statistik-IDs, historischen Summen und Zählerwechseln bleibt offen.

## Späterer privater Probelauf nach Freigabe

1. Nur den Inhalt des geprüften Projektordners als Repository-Wurzel verwenden. Der versteckte Ordner `.github` muss direkt auf oberster Ebene liegen. Keine lokalen Arbeitsordner, Backups oder Altarchive hinzufügen.
2. Vor dem ersten Push Sichtbarkeit privat, zulässige Actions, Abrechnung und Rechte kontrollieren. Push und Pull Request starten den Workflow automatisch. Nach Aufnahme im Standardbranch ist auch ein manueller Start möglich. Keine eigenen Secrets, PATs, HA-URLs oder selbst gehosteten Runner erforderlich.
3. In Actions die fünf Jobs einzeln beurteilen. Bei einem Abbruch der Paketauflösung zuerst den Installationsschritt prüfen. Die zu Core passende Plugin-Version wird von pip aufgelöst. Die tatsächlich gewählten Versionen stehen im Jobprotokoll. Nach dem ersten erfolgreichen Lauf die getestete Abhängigkeitskombination festschreiben. Ein Fehler vor pytest liefert keinen Testnachweis.
4. Bei einem privaten Repository können Zugriff, externe Metadaten oder Organisationsrichtlinien die Validatoren blockieren. Fehler dokumentieren und keine Regeln abschalten, Zugriffsrechte ausweiten oder Sichtbarkeit ändern, um eine grüne Anzeige zu erreichen. Die fünf Ergebnisse und den geprüften Commit festhalten. Kein Job erzeugt ein Release oder veröffentlicht Artefakte.

## Offene Angaben und Rechte

- Im Manifest sind documentation und issue_tracker noch Platzhalter unter example.invalid. codeowners ist leer. Erst mit freigegebenen Adressen und bestätigten Verantwortlichen ersetzen.
- Repository-Beschreibung, Topics, Issues, unterstützte HA-Mindestversion, HACS-Metadaten und eigenes freigegebenes Branding einschließlich Icon prüfen. Mit Validatorfehlern ist bis zur Vervollständigung zu rechnen.
- Nachtrag zum früheren Prüfstand. Die [MIT-Lizenz](LICENSE) ist lokal abgeschlossen. Marken- und Drittanbieterrechte bleiben separat zu prüfen. Siehe [Rechteprüfung](RIGHTS-REVIEW.md).
- Nur Lesezugriff auf Repository-Inhalte vorgesehen. HACS verwendet den automatischen GitHub-Token. Die Actions verwenden Versions-Tags bzw. offizielle Branches und sind damit veränderlich. Für eine verbindliche Freigabe überprüfte Commit-SHAs und den Stand der Abhängigkeiten dokumentieren.

## Quellen der Vorbereitung

- [GitHub Ubuntu-Runner](https://docs.github.com/en/actions/reference/runners/github-hosted-runners), [Checkout](https://github.com/actions/checkout), [Setup Python](https://github.com/actions/setup-python)
- [Home Assistant Core auf PyPI](https://pypi.org/project/homeassistant/2026.12.3/), [HA-Testdokumentation](https://developers.home-assistant.io/docs/development_testing/), [Community-Testplugin](https://pypi.org/project/pytest-homeassistant-custom-component/)
- [Hassfest für Custom Components](https://developers.home-assistant.io/blog/2020/04/16/hassfest/), [HACS Action](https://www.hacs.xyz/docs/publish/action/), [HACS-Metadaten](https://www.hacs.xyz/docs/publish/integration/)
