# Smongle Buddy · 1.1.0-beta.2

**Unabhängiges Community-Projekt · öffentliche Entwickler-Beta.** Dieses Projekt ist keine offizielle Integration des Smongle-Herstellers oder des Home-Assistant-Projekts. Die Produktnamen beschreiben die Kompatibilität. Eine Unterstützung oder Freigabe durch die genannten Anbieter wird nicht behauptet. Markenrechte bleiben bei den jeweiligen Berechtigten.

**[MIT-Lizenz](LICENSE) · Copyright (c) 2026 AS-TECHX.** Für Hardware und Cloud-Dienste gelten die Bedingungen des Anbieters. [Rechteprüfung](RIGHTS-REVIEW.md) · [Drittkomponenten](THIRD_PARTY_LICENSES.md)

[Deutsch](#deutsch) · [English](#english) · [USB-Hilfe / Troubleshooting](USB.md)

## Deutsch

**Vorläufige Anleitung für 1.1.0-beta.2.** Der gesamte Ablauf mit Marketplace oder HACS und echter Hardware wurde noch nicht praktisch getestet. Der Quellcode wird als Entwickler-Beta bereitgestellt: [GitHub](https://github.com/PcStony/ha-smongle-buddy). Eine Aufnahme in den Marketplace- oder HACS-Katalog wird nicht behauptet. Menütexte können je nach Version abweichen.

### Vor dem Kauf oder einer Freischaltung

Für eigene Zählerdaten brauchst du **zwei Geräte**. Der normale **Smongle** liest die Daten am kompatiblen Smart Meter. Der zusätzliche **Smongle Buddy** empfängt die bereitgestellten Daten per WLAN und stellt die serielle USB-Schnittstelle für den Home-Assistant-Rechner bereit.

Laut [Buddy-Produktseite](https://www.smongle.at/produkt/buddy/) ist **Cloud+ (Beta) für ein Jahr im Buddy-Kaufpreis enthalten**. Während der Beta kannst du ein Intervall von **1 bis 15 Minuten** wählen. Die [Herstellerübersicht mit Produktfotos](https://www.smongle.at/buddy/) nennt monatliche API-Gebühren je nach Aktualisierungsrate. Prüfe vor Ablauf des enthaltenen Jahres die dann geltenden Konditionen. Eine dauerhaft kostenlose Nutzung ist nicht zugesichert. Die Installation schaltet die API nicht frei.

**PUSH über USB.** Der Buddy sendet im gewählten Intervall automatisch JSON über USB-C mit **115200 Baud, 8N1** (8 Datenbits, keine Parität, 1 Stoppbit). Die Integration nutzt bewusst PUSH und benötigt keine aktiven Abfragen. Der optionale PULL-Befehl `api\n` (api gefolgt von einem Zeilenumbruch) liefert zwischen zwei Aktualisierungen nur den letzten Datenstand.

**PUSH-Intervall einstellen.** Wähle bei der Einrichtung oder unter „Konfigurieren“ bei „Erwartetes PUSH-Intervall (Minuten)“ denselben Wert wie beim Anbieter (1 bis 15 Minuten). Diese Einstellung steuert nur die Überwachung in Home Assistant. Sie ändert den Buddy nicht. Auch nach einem Upgrade gilt ohne Auswahl 1 Minute. Bei längeren Intervallen bitte anpassen.

Die Messung bleibt für zwei Intervalle plus 60 Sekunden gültig. Bei 1, 5 und 15 Minuten sind das 3, 11 und 31 Minuten. Ein ausgefallenes Paket wird überbrückt. Nach Ablauf meldet die Integration beim nächsten Prüftakt `stale`. Ein erkannter USB-Abbruch macht die Messwerte sofort unverfügbar.

### Anschlussdiagramm / Connection diagram

```text
Smart Meter
    │ Zählerschnittstelle / meter interface
    ▼
Smongle
    │ WLAN + Internet / Wi-Fi + internet
    ▼
Smongle-Server / Smongle servers
    │ Internet + 2,4-GHz-WLAN / 2.4 GHz Wi-Fi
    ▼
Smongle Buddy
    │ USB-C-Datenkabel / USB-C data cable
    ▼
HA-Rechner / HA host
    │ ggf. USB-Durchreichung / USB passthrough if needed
    ▼
Home Assistant → Sensoren / sensors → Energie / Energy
```

Die Pfeile zeigen den Datenweg. **Lokal ist der letzte Abschnitt über USB.** Der Buddy ruft Daten über das Internet von den Herstellerservern ab. Bei einem Internetausfall können neue Messwerte ausbleiben, auch wenn Home Assistant den Buddy weiterhin erkennt.

### Geräte vorbereiten

1. **Smongle prüfen.** Richte das Lesegerät nach Herstelleranleitung am kompatiblen Zähler und im WLAN ein. Prüfe in der App oder im Portal, ob aktuelle persönliche Zählerdaten vorliegen. Fehlen sie dort, kläre zuerst die Zähleranbindung.
2. **Buddy zuordnen.** Versorge ihn über USB-C mit 5 V. Verbinde ihn über die App oder das E.GON-Portal mit einem 2,4-GHz-WLAN mit Internetzugang. Ordne ihn im Kundenkonto über seine Seriennummer zu und prüfe die API-Freischaltung. Halte die Seriennummer privat.
3. **Rechner vorbereiten.** Du brauchst eine laufende Home-Assistant-Installation, Zugriff auf die Einstellungen und einen freien USB-Datenanschluss. Verbinde den Buddy per USB-C-Datenkabel mit dem Rechner, auf dem Home Assistant läuft. Ein Ladegerät allein oder ein reines Ladekabel versorgt den Buddy nur mit Strom.
4. **USB sichtbar machen.** Bei direkter Installation prüfe, ob das System den seriellen Anschluss erkennt. Bei einer virtuellen Maschine weise das USB-Gerät der HA-VM zu. Bei einem Container muss der Gerätepfad im Container mit den erforderlichen Rechten verfügbar sein. Wähle später den dort sichtbaren Pfad.

### Einrichtung der Entwickler-Beta

1. **Installationsweg wählen.** Repository: https://github.com/PcStony/ha-smongle-buddy. Die folgenden Installationswege sind noch nicht praktisch bestätigt.
   - **Home Assistant ab 2026.11.** Unter [Einstellungen → Marketplace](https://www.home-assistant.io/integrations/marketplace/) über „Add from link“ die oben genannte GitHub-URL hinzufügen. Dafür GitHub im Marketplace verbinden. Integration auswählen und installieren.
   - **Home Assistant bis 2026.10 mit separatem HACS.** Nur für später bestätigte Versionspaare. In HACS unter ⋮ → Benutzerdefinierte Repositories die öffentliche URL als Integration hinzufügen und herunterladen. Ältere HACS-Versionen wurden nicht praktisch geprüft.
   - Bei Aufforderung Home Assistant neu starten. Öffnet sich der Einrichtungsdialog direkt, mit Schritt 3 fortfahren.
2. **Integration.** Öffne Einstellungen → Geräte & Dienste → Integration hinzufügen → Smongle Buddy. Pro HA-Instanz ist ein Buddy vorgesehen.
3. **USB.** Wähle den Anschluss des Buddy. Die Liste kann andere Geräte enthalten. Bevorzuge einen stabilen Pfad unter `/dev/serial/by-id/`. Falls du den Pfad manuell eingibst, hat er Vorrang. Lass das manuelle Feld sonst leer.
4. **Persönliche Sensoren.** Lass die Gemeinschaftsdaten zunächst ausgeschaltet und schließe die Einrichtung ab. Öffne das Gerät. Die elf persönlichen Sensoren entstehen automatisch, ohne YAML oder MQTT. Prüfe zuerst **Verbindung** (`online`), **Letzter Paketempfang** und **Zählerstand Bezug**. Bei fehlenden Werten hilft die [Fehlersuche](USB.md).
5. **Energiegemeinschaft (EG).** Aktiviere bei Bedarf „Gemeinschaftsdaten aktivieren“ im Dialog oder später über Konfigurieren. Dort kannst du auch den Port ändern. Die Integration lädt den Eintrag neu. Die Viertelstundenwerte zeigen die erfassten Bezugs- und Einspeisemengen der Energiegemeinschaft insgesamt, nicht unmittelbar die persönliche Zuteilung. Laut Smongle lässt sich bei vollständiger Smongle-Abdeckung (100 % der EG-Mitglieder) die individuelle 15-Minuten-Zuteilung anhand der Protokolldaten absolut und prozentuell nachvollziehen bzw. berechnen. Diese Integration berechnet derzeit keine eigene persönliche Zuteilung.
6. **Energiedashboard.** Öffne die Konfiguration des Energie-Dashboards. Füge unter Stromnetz für den Netzbezug **Zählerstand Bezug** und bei vorhandener Einspeisung für die Rückgabe ins Netz **Zählerstand Einspeisung** hinzu. Speichere die Auswahl. Beide Zähler liefern kWh. Lass Tageswerte, Watt-Leistung und EG-Werte hier weg. Prüfe vor dem Hinzufügen, ob derselbe Zählpunkt schon über eine andere Quelle erfasst wird.

[HACS-Anleitung](https://www.hacs.xyz/docs/faq/custom_repositories/) · [Home Assistant zum Stromnetz](https://www.home-assistant.io/docs/energy/electricity-grid/)

## Daten richtig lesen

[Alle 25 Sensoren](SENSORS.md) · [USB und Fehlerdiagnose](USB.md) · [Änderungen](CHANGELOG.md)

**Klarstellung nach Rückmeldung von Smongle (21.12.2026):** Die EG-Viertelstundenwerte spiegeln Bezug und Einspeisung der erfassten Energiegemeinschaft insgesamt wider. Die Gemeinschaftssummen allein sind nicht mit der persönlichen Zuteilung gleichzusetzen. Sind **100 % der EG-Mitglieder mit Smongle erfasst**, lassen sich laut Hersteller aus den Protokolldaten individuelle 15-Minuten-Zuteilungen sowohl absolut als auch in Prozent erkennen bzw. berechnen. Unsere Integration stellt diese persönliche Berechnung derzeit nicht gesondert bereit. Eine persönliche EG-Abrechnung sollte deshalb nicht allein aus den angezeigten Gemeinschaftssummen abgeleitet werden. Für die Interpretation einzelner Leistungswerte ist außerdem die Vorzeichenkonvention des Geräts zu beachten.

Neue UI-Einträge ohne EG umfassen 17 Entitätsdefinitionen. Davon sind 16 standardmäßig aktiviert. Mit EG sind es 25 beziehungsweise 21. Freiwillig aktivierte Rohdaten können in Recorder, Backups oder Exporten landen. Alte Einträge ohne EG-Option sowie YAML-Importe behalten das bisherige Angebot aller Sensoren. Bestehende Registry-Einstellungen können die Standardwerte übersteuern.

## English

**Independent community project, public development beta.** This is unofficial software. Product names identify compatibility. No endorsement by the Smongle manufacturer or Home Assistant is claimed. Trademarks remain with their respective holders. Licensed under the [MIT License](LICENSE). Copyright (c) 2026 AS-TECHX. Hardware and cloud services are subject to separate provider terms. See [rights review](RIGHTS-REVIEW.md) and [third-party components](THIRD_PARTY_LICENSES.md).

**Provisional guide for 1.1.0-beta.2.** Source code is provided as a development beta on [GitHub](https://github.com/PcStony/ha-smongle-buddy). No Marketplace or HACS catalog listing is claimed. The full installation with Marketplace or HACS and physical hardware has not been tested. Menu labels may vary. One Buddy is supported per HA instance.

### Check before buying or subscribing

You need **two devices** for personal readings. The regular **Smongle** reads a compatible smart meter. The additional **Smongle Buddy** retrieves data over Wi-Fi and provides a serial USB connection to the computer running Home Assistant.

The [Buddy product page](https://www.smongle.at/produkt/buddy/) states that **one year of Cloud+ (Beta) is included in the Buddy purchase price**. During the beta, you can select an interval of **1 to 15 minutes**. The [manufacturer overview with product photos](https://www.smongle.at/buddy/) lists monthly API fees depending on the update rate. Check the terms before the included year ends. Continued free access is not guaranteed. Installation does not activate the API.

**USB PUSH.** The Buddy automatically sends JSON over USB-C at the selected interval using **115200 baud, 8N1** (8 data bits, no parity, 1 stop bit). This integration deliberately uses PUSH and needs no active requests. The optional PULL command `api\n` (api followed by a newline) returns the last available data between updates.

**Set the expected PUSH interval.** During setup or under Configure, match “Expected PUSH interval (minutes)” to the provider setting (1 to 15 minutes). This only controls monitoring in Home Assistant. It does not configure the Buddy. Existing entries default to 1 minute until changed.

Readings stay valid for two intervals plus 60 seconds. For 1, 5 and 15 minutes this gives 3, 11 and 31 minutes. One missed packet is tolerated. The next check after expiry reports `stale`. A detected USB disconnect makes readings unavailable immediately.

See the [bilingual connection diagram](#anschlussdiagramm--connection-diagram). The meter reader supplies data through the manufacturer's servers. The Buddy needs internet access to retrieve it. Only the final USB connection is local. Fresh readings may stop during an internet outage even if the USB device remains visible.

### Prepare the hardware

1. Set up the regular Smongle at the compatible meter and connect it to Wi-Fi following the manufacturer's instructions. Check for recent personal meter readings in the app or portal before proceeding.
2. Power the Buddy via USB-C (5 V). Use the app or E.GON portal to connect it to 2.4 GHz Wi-Fi with internet access. Link its serial number privately to your account and check local API activation.
3. You need a working Home Assistant installation, access to settings and a free USB data port. Connect the Buddy to the HA host using a USB-C **data** cable. A charger or charge-only cable supplies power alone.
4. Check that the host detects a serial port. For a virtual machine, assign the USB device to the HA guest. For a container, expose the device with appropriate permissions. Use the path visible inside the guest or container.

### Install the development beta

1. **Choose the installation route.** Repository: https://github.com/PcStony/ha-smongle-buddy. The following installation routes have not yet been verified in practice.
   - **Home Assistant 2026.11 or later.** Open [Settings → Marketplace](https://www.home-assistant.io/integrations/marketplace/). Connect GitHub and use Add from link with the repository URL above. Select the integration and install it.
   - **Home Assistant up to 2026.10 with standalone HACS.** Only for version pairs confirmed later. Under ⋮ → Custom repositories, add the public URL as an Integration and download it. Older HACS versions are untested.
   - Restart if prompted. If setup opens automatically, continue with step 3.
2. Choose Settings → Devices & services → Add integration → Smongle Buddy.
3. Select the correct serial port. Other devices may appear. Prefer a stable path under `/dev/serial/by-id/`. Leave the manual field empty unless you need to override the selection.
4. Leave community data off initially and finish setup. Open the device. All eleven personal sensors are created automatically without YAML or MQTT. Check **Connection** (`online`), **Last packet received** and **Import meter**. See [USB troubleshooting](USB.md#english) if readings are missing.
5. Optionally select **Enable community data** during setup or later under Configure. Changing the port or community setting reloads the entry. Community quarter-hour values show aggregate import and export for the monitored energy community; they are not themselves a personal allocation. According to Smongle, if 100% of community members are covered by Smongle, individual 15-minute allocations can be identified or calculated from the protocol data, both as absolute amounts and percentages. This integration does not currently calculate personal allocations as separate entities.
6. Open Energy dashboard configuration. Under Electricity grid, select **Import meter** for grid consumption and **Export meter** for return to grid if applicable. Save. Use the cumulative kWh meters only. Exclude daily totals, W readings and community values. Avoid counting a meter already tracked by another source.

New entries enable 16 sensors by default or 21 with community data. Community name, both interval series and raw source time start disabled. Older entries and YAML imports may retain different settings. Keep raw states, logs, serial paths and backups private.

[Sensor list](SENSORS.md) · [HACS instructions](https://www.hacs.xyz/docs/faq/custom_repositories/) · [Home Assistant electricity grid](https://www.home-assistant.io/docs/energy/electricity-grid/)

## Ubuntu und Home Assistant

[Testlauf 2 und Uploadplan](TEST-RUN-2.md) · [Ursprünglicher Prüfplan](PHASE3B.md). GitHub Actions [Testlauf #8](https://github.com/PcStony/ha-smongle-buddy/actions) (Commit `30044d7`, 20.12.2026): **Offline, Linux-PTY, Home Assistant (2026.12.3), Hassfest und HACS erfolgreich.** HACS meldete lediglich einen Hinweis zum optionalen Feld `categories`. Der abschließende Hardwaretest steht aus. Die Rechteprüfung dokumentiert weiterhin offene Hersteller-, Marken- und API-Bedingungen; eine Herstellerfreigabe wird nicht behauptet.

GitHub Actions run #8 (commit `30044d7`, 2026-12-20): **offline, Linux PTY, Home Assistant (2026.12.3), Hassfest and HACS checks all passed.** HACS reported only an advisory about the optional `categories` field. Final hardware testing is pending. The rights review records unresolved manufacturer, trademark and API terms; no manufacturer approval is claimed.

Run the Core tests with `python -m pytest -c pytest.ini -v tests/ha` in a fresh test environment. Keep mocked offline tests in a separate process. Public HACS validation passed in GitHub Actions run #8.

## Lokale Tests

Im Projektordner mit Python 3.14 eine eigene Umgebung mit `python -m venv --without-pip .venv` erstellen. Mit deren Python `python -I -B tests/test_offline.py` als separaten Prozess ausführen. Die Tests ersetzen HA und Betriebssystemmodule im Testprozess. Sie benötigen keine Hardware, kein Netzwerk und keine Pakete. Nicht im Prozess einer laufenden HA-Instanz importieren.
