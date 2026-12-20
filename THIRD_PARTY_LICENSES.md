# Drittkomponenten / Third-party components

Stand 20.12.2026 · 1.1.0-beta.2. Für das Projekt gilt die [MIT-Lizenz](LICENSE). Die nachstehend aufgeführten externen Komponenten behalten ihre eigenen Lizenzen. External tools and libraries retain their own licenses. They are referenced rather than bundled in the reviewed source tree.

| Komponente und Nachweis | Lizenz laut Quelle | Verwendung im Projekt |
|---|---|---|
| [Python 3.14](https://docs.python.org/3.14/license.html) | PSF License Version 2 und weitere komponentenspezifische Hinweise | Interpreter und Standardbibliothek, u. a. asyncio, tty, termios, fcntl, json, unittest |
| [Home Assistant Core 2026.12.3](https://github.com/home-assistant/core/blob/2026.12.3/LICENSE.md) | Apache-2.0 | Laufzeit-API und Testziel |
| [Voluptuous](https://pypi.org/project/voluptuous/) | BSD-3-Clause | Config-Flow-Schema im HA-Prozess |
| [pytest](https://docs.pytest.org/en/stable/license.html) und [pytest-homeassistant-custom-component](https://pypi.org/project/pytest-homeassistant-custom-component/) | MIT laut jeweiligem Projekt | Extern installierte Testwerkzeuge. Das Community-Plugin gewinnt Testteile aus HA Core. Deren Herkunft und Hinweise gelten weiter. |
| [pytest-asyncio](https://github.com/pytest-dev/pytest-asyncio) | Apache-2.0 | Asynchrone Tests im Ubuntu-Job |
| [Checkout](https://github.com/actions/checkout) und [Setup Python](https://github.com/actions/setup-python) | MIT | GitHub-Workflow, jeweils v7 |
| [Hassfest](https://github.com/home-assistant/actions) | Apache-2.0 | Externe Action über master |
| [HACS Action](https://github.com/hacs/action) | MIT | Externe Action über main |

## Reichweite und Pflichten

Die genannten Laufzeiten, Pakete, Action-Implementierungen und Container werden nicht als Quell- oder Binärkopien mitgeliefert. Im geprüften Nutzungsmodell ergibt sich aus diesen Referenzen kein erkennbares Hindernis für MIT auf den nachweislich freigegebenen Projektanteilen. Der Befund deckt keine komplette neu aufgelöste Python-Umgebung oder Container-Lieferkette ab. Das Plugin ist als Versionsbereich definiert, Action-Referenzen sind beweglich. Vor einer Bündelung die konkreten Versionen und ihre Lizenzdateien prüfen.

- Bei übernommenen MIT-Kopien oder wesentlichen Teilen Copyright- und Erlaubnisvermerk erhalten. Bei BSD-3-Clause die Bedingungen, Hinweise und Haftungsausschlüsse nach Vertriebsform beachten. Keine Unterstützung durch die Urheber suggerieren.
- Bei Apache-2.0-Weitergabe den [Abschnitt 4](https://www.apache.org/licenses/LICENSE-2.0#redistribution) beachten. Lizenz mitgeben, relevante Hinweise bewahren, geänderte Dateien kennzeichnen und einschlägige NOTICE-Angaben übernehmen, falls vorhanden. Eine eigene MIT-Datei ersetzt diese Pflichten nicht.
- Keine eindeutige eingebettete Fremdbibliothek oder übernommene NOTICE-Datei festgestellt. Deshalb wird kein fiktiver NOTICE-Text erstellt. Bei später belegten Kopien die Originalhinweise ergänzen oder die Teile vor Freigabe entfernen.
- Die [Buddy-Produktseite](https://www.smongle.at/produkt/buddy/) ist Quelle für Schnittstellenfakten. Hersteller-JSON-Beispiel, Fotos und Logos sind nicht als Ressourcen eingebunden. Für technische Angaben wurde kein Recht an der Marke, Firmware oder dem Cloud-Dienst angenommen.
