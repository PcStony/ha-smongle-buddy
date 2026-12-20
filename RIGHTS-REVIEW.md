# Lizenz- und Veröffentlichungsfreigabe · Smongle Buddy

Prüfstand 20.12.2026 · 1.1.0-beta.2 · **Entscheidung: Veröffentlichung zurückgestellt**

**Herkunft nach Auskunft des Projektinhabers geklärt.** Version 1.0.1 entstand privat im Auftrag des Projektinhabers gemeinsam mit ChatGPT Work für dessen eigenes Home-Assistant-System. Die folgenden Beta-Versionen wurden mit OpenAI Codex weiterentwickelt. Der Projektinhaber hat den öffentlichen Copyright-Namen AS-TECHX und das Jahr 2026 ausdrücklich bestätigt.

Die [MIT-Lizenz](LICENSE) trägt den Vermerk „Copyright (c) 2026 AS-TECHX“. Die Prüfung ersetzt keine verbindliche Rechtsberatung.

## 1. Umfang und Beweiswert

Die 29 Ausgangsdateien stimmen vor den Dokumentationsänderungen bytegenau mit dem Phase-3B-Archiv überein. SHA-256 des Archivs: `3dd60eb0ba5a6bf866c044b8c998d04cc22ca7a81b1fb0bff2d56ccb5925fb94`. Untersucht wurden Dateiliste einschließlich versteckter Dateien, Texte und Lizenzmarker, Python-Importe einschließlich lokaler Funktionsimporte, Abhängigkeiten, Workflow-Referenzen, eingebettete Bilder und lokale Quellübereinstimmungen. Aus fehlenden Treffern lässt sich keine Originalität ableiten. Es gab keinen vollständigen Abgleich mit fremden Quellcodebeständen und keine Übermittlung des Codes an externe Scanner.

| Vollständiger Ausgangsbestand nach Gruppen | Feststellung |
|---|---|
| Komponente: __init__.py, protocol.py, reader.py, sensor.py, fields.py, config_flow.py | Alle mit lokalen Übereinstimmungen zu 1.0.1. Ursprungsrechte offen. |
| Komponente: ports.py, serial_settings.py, diagnostics.py | Im dokumentierten Entwicklungsverlauf hinzugekommen. Keine gesonderte Drittanbieterkennzeichnung. Rechte an neuen Beiträgen mitprüfen. |
| manifest.json, services.yaml, strings.json, translations/de.json und en.json | Integrationsmetadaten, Aktionsbeschreibung und lokalisierte Texte. Keine Lizenzvergabe durch die Namens- oder Herstellerfelder. |
| tests/test_offline.py, tests/test_linux_pty.py, tests/ha/test_core.py, tests/ha/requirements.txt | Synthetische Fälle, Legacy-Schema und gängige Test-APIs. Keine vendorte Testbibliothek. Herkunft eventuell verwendeter Vorlagen offen. |
| .github/workflows/checks.yml, .gitignore, hacs.json | Übliche Workflow- und Konfigurationsmuster mit externen Action-Verweisen. Kein lokal eingebundener Action-Quellbaum. |
| README.md, USB.md, SENSORS.md, CHANGELOG.md, REVIEW.md, PHASE3.md, PHASE3B.md, LICENSE-PENDING.md | Projektberichte, eigene Ablaufdarstellungen, Verweise auf technische Dokumentation. Lizenzhinweise behandeln eine künftige Entscheidung. Kein Projektlizenztext, keine eingebetteten Herstellerbilder, keine eigenständige Bilddatei. |

Neu sind dieser Bericht und die [Drittkomponentenübersicht](THIRD_PARTY_LICENSES.md). Der damalige Lizenzentwurf wurde inzwischen durch die endgültige Datei LICENSE ersetzt. Der Archiv-Hash bezieht sich nur auf den Eingangsstand.

## 2. Herkunft und Rechtekette

Lokale Quelle ist der Ausgabeordner des Entwicklungsprojekts vom 13.10.2026. manifest.json nennt 1.0.1. Dessen sieben Quelldateien (__init__.py, config_flow.py, protocol.py, sensor.py, manifest.json, services.yaml und strings.json) sind jeweils bytegleich mit den Einträgen in Smongle-Buddy-Integration.zip. Beide Bestände enthalten keinen erkennbaren Lizenztext. Keine lokale Git-Historie in den Komponentenordnern. SHA-256 der früheren sensor.py: `4b25e82c79502b09bd53b1f38311dee2f079ab202a5a10f33ddd41f4ea58dd89`.

Der zeilenweise Vergleich zeigt folgende längste identische Blöcke einschließlich Leerzeilen. Die Angaben sind Indizien für die Herkunft, keine urheberrechtlichen Schwellenwerte.

| Vorlage | Beta 2 | Zeilen am Stück |
|---|---|---:|
| sensor.py | sensor.py | 39 |
| sensor.py | reader.py | 28 |
| sensor.py | fields.py | 23 |
| protocol.py | protocol.py | 13 |
| __init__.py | __init__.py | 13 |
| config_flow.py | config_flow.py | 4 |

Die Übereinstimmungen sind durch die bestätigte Weiterentwicklung aus 1.0.1 erklärbar. Die kurzen Übereinstimmungen im Config Flow können zudem üblicher API-Code sein. Die Übernahme aus der eigenen Vorversion liefert keinen eigenständigen Hinweis auf externen Fremdcode.

### Ergänzende Prüfung nach Herkunftsbestätigung

Erneut geprüft wurden die 31 damaligen Projektdateien und alle sieben Quelldateien der Vorlage. Gegenüber dem geprüften Phase-3B-Archiv änderten sich bis dahin ausschließlich README, LICENSE-PENDING, RIGHTS-REVIEW und THIRD_PARTY_LICENSES. Python-Importe wurden über den Syntaxbaum erfasst. Die erneute Suche außerhalb der Markdown-Dokumente nach Lizenz-, Autoren- und Kopiervermerken, Snippet-Hinweisen und URLs lieferte lediglich Manifest-URLs. Es gibt keinen konkreten Hinweis auf eingebettete fremde Implementierungen, eine zusätzliche NOTICE-Pflicht oder eine Pflicht zur Offenlegung unter einer anderen Lizenz. Die externen Bibliotheken und Werkzeuge bleiben ihren jeweiligen [Lizenzbedingungen](THIRD_PARTY_LICENSES.md) unterstellt. Kein vollständiger Ähnlichkeitsabgleich mit sämtlichen öffentlichen und privaten Quellen wurde vorgenommen.

Die [OpenAI-Bedingungen für Privatnutzer im europäischen Geltungsbereich](https://openai.com/policies/eu-terms-of-use/) und das [Services Agreement, Abschnitt 4](https://openai.com/policies/services-agreement/) ordnen etwaige OpenAI-Rechte am Output im jeweils zulässigen Umfang dem Nutzer bzw. Vertragskunden zu. Die Produktbezeichnung „ChatGPT Work“ allein belegt keine bestimmte Vertragsform. Maßgeblich sind Vertragskunde und anwendbare Fassung zum Entwicklungszeitpunkt. Die [Service Terms, Abschnitt 4](https://openai.com/policies/service-terms/) weisen ausdrücklich auf mögliche Fremdlizenzen für generierten Code hin. Eine pauschale Pflicht zur Nennung der Werkzeuge als Rechteinhaber wurde nicht festgestellt. Die Auskunft begründet keine Garantie der Einzigartigkeit oder Schutzfähigkeit jedes generierten Teils.

## 3. Entscheidungen vor jeder externen Weitergabe

| Offen | Vom Projektinhaber zu dokumentieren |
|---|---|
| Weitere Beiträge | Die Copyright-Zeile ist bestätigt. Bei Beiträgen anderer Berechtigter die jeweilige Freigabe und vorhandene Hinweise prüfen. |
| Verträge und Rechtsordnung | Privater Auftrag ist bestätigt. Soweit ein abweichender Auftragnehmer oder Kontoinhaber beteiligt war, dessen Vereinbarungen prüfen. Arbeitgeberrechte sind nur bei tatsächlichem Dienstbezug relevant. Soweit österreichisches Recht gilt, insbesondere [UrhG §§ 24 und 40b](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10001848). Dienstlich geschaffene Software kann dem Arbeitgeber umfassende Nutzungsrechte vermitteln. Eine entsprechende Zuordnung für Dokumentation und Auftragsarbeiten separat prüfen. |
| Fremdbeispiele | Bei übernommenen Snippets, Tutorials, Herstellerbeispielen oder Testvorlagen Fundstelle, Version, Lizenz, Umfang, Änderungen und Pflichten nachtragen. Auch ohne erkennbare Kopie können Vorlagen verwendet worden sein. Ungeklärte Teile ersetzen oder ausdrücklich freigeben lassen. |
| MIT-Umfang | Die [MIT-Lizenz](LICENSE) erlaubt auch kommerzielle Nutzung. Bei Weitergabe den Copyright- und Erlaubnisvermerk entsprechend dem [MIT-Text](https://opensource.org/license/mit) erhalten. |
| Produkt und Marke | Zulässigkeit von Projekttitel, Anbieterangabe, Geräteherstellerfeld, künftigem Icon und Repository-Namen klären. Keine Herstellerpartnerschaft behaupten. Bei unklarer Außenwirkung Freigabe einholen oder neutralere Bezeichnung wie „Community-Integration für Smongle Buddy“ wählen. |
| API und Dienst | Die [Produktseite](https://www.smongle.at/produkt/buddy/) beschreibt die Schnittstelle. Die verlinkten [AGB](https://www.smongle.at/allgemeine-geschaeftsbedingungen/) waren während der Prüfung nicht abrufbar. Zum Gerät und Tarif gehörende Vertragsfassung, API-Nutzungsbedingungen, Dokumentations- und Weitergaberechte an Beispielen prüfen. Keine dauerhafte Kostenfreiheit externer Dienste zusagen. |

Zur Marke ist [Art. 14 Abs. 1 Buchstabe c und Abs. 2 der Unionsmarkenverordnung](https://eur-lex.europa.eu/eli/reg/2017/1001/oj/deu) eine Orientierung, soweit einschlägig. Sachliche Verweise zur Identifikation können bei redlichen Gepflogenheiten zulässig sein. Markenregister, territoriale Schutzlage und konkrete Namensfreigabe sind ungeprüft. Ein Unabhängigkeitshinweis allein beseitigt keine Verwechslungsgefahr. Kein Logo, Foto oder Firmwarebestandteil wird durch die MIT-Projektlizenz freigegeben.

## 4. Marketplace und älteres HACS

- **Ab Home Assistant 2026.11** übernimmt der eingebaute Marketplace die Rolle von HACS. Für eine Installation über einen Link braucht das Projekt ein öffentliches GitHub-Repository, unterstützte Struktur und hacs.json. Für das Hinzufügen des Links ist die GitHub-Verbindung im Marketplace erforderlich. Ein privates Test-Repository dient nur der CI. [Marketplace](https://www.home-assistant.io/integrations/marketplace/) · [Umstellung](https://github.com/hacs/documentation/blob/main/source/docs/marketplace.md)
- **Bis 2026.10** ist separates HACS der frühere Weg. Vorhanden sind eine Integration unter custom_components/smongle_buddy, Versionsfeld, fertige Übersetzungen de/en und hacs.json mit name. Das unterstützt beide Layouts. Keine bestätigte ältere Laufzeitkombination. Der einzige geplante Core-Test zielt auf 2026.12.3 und belegt keine ältere HACS-Kompatibilität. [HACS-Struktur](https://www.hacs.xyz/docs/publish/integration/) · [Marketplace-Manifest](https://contributors.home-assistant.io/marketplace/reference/hacs-json/)
- **Kompatibilität belegen.** Auf isolierten Systemen je eine ältere HACS/HA-Kombination und ein Marketplace-System mit einem freigegebenen Release prüfen. Neuinstallation, Update, Erkennung des Versionsformats, Anzeige der Übersetzungen, Optionen, Portwechsel, bestehende IDs und Statistikverlauf dokumentieren. Besonders OptionsFlow.config_entry und asynchrone HA-APIs gegen die Zielversion prüfen. Erst danach Mindestversionen in hacs.json festlegen. homeassistant ist die Core-Untergrenze für Releases. hacs betrifft den separaten Client, der Marketplace vergleicht diesen Wert nicht. Keine pauschale HACS-1.x/2.x-Zusage.
- **Metadaten offen.** Reale URLs für documentation und issue_tracker, bestätigte codeowners, kollisionsfreie Domain und passendes Versionsformat prüfen. Für den Katalog ein selbst geschaffenes oder entsprechend lizenziertes brand/icon.png vorsehen. Keine offiziellen Markenbilder übernehmen. categories wird empfohlen, connectivity ist optional. Eingetragene Werte müssen der aktuellen Liste entsprechen. [Integrationsleitfaden](https://contributors.home-assistant.io/marketplace/guides/integrations/) · [Validierung](https://contributors.home-assistant.io/marketplace/reference/validation/)
- **Katalogaufnahme separat.** Beschreibung, Topics, Issues und README prüfen. Die Erkennung der MIT-Lizenz durch GitHub steht aus. HACS Action ohne übersprungene Prüfungen und Hassfest erfolgreich ausführen. Erst nach Freigabe ein vollständiges GitHub-Release mit passender Version erstellen. Ein Tag allein genügt nicht. Anschließend kann der Eigentümer oder ein wesentlicher Mitwirkender den Eintrag bei hacs/default beantragen. [Katalogverfahren](https://contributors.home-assistant.io/marketplace/guides/catalog/) · [HACS-Lizenzprüfung](https://www.hacs.xyz/docs/publish/include/#check-license)

## 5. Umfang der MIT-Lizenz

Die MIT-Lizenz gilt für die eigenen Projektanteile an Integration, Tests, Konfiguration, Übersetzungen und Dokumentation. Rechte an externen Komponenten und Marken sowie an Hardware, Firmware und Cloud-Diensten bleiben unberührt. Siehe [Drittkomponenten](THIRD_PARTY_LICENSES.md).

## 6. Freigabevermerk

**MIT-Lizenz lokal abgeschlossen. Veröffentlichung und Katalogeinreichung stehen aus.** Die Lizenzentscheidung ersetzt weder die Prüfung der Herstellerbedingungen und Markenverwendung noch technische Validierungen.
