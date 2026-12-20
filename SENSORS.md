# Sensoren / Sensors

P = persönlicher Zählpunkt, G = Gemeinschaft (optional), D = Diagnose. * kennzeichnet standardmäßig deaktivierte Entitäten. Die Schlüssel sind keine festen Entity IDs.

| Nr. | Gruppe | Schlüssel | Deutsch | English | Einheit | Statistik |
|---:|---|---|---|---|---|---|
| 1 | P | `home_live_w` | Leistung am Zählpunkt | Meter point power | W | measurement |
| 2 | P | `home_l1_voltage_v` | Spannung L1 | Voltage L1 | V | measurement |
| 3 | P | `home_l2_voltage_v` | Spannung L2 | Voltage L2 | V | measurement |
| 4 | P | `home_l3_voltage_v` | Spannung L3 | Voltage L3 | V | measurement |
| 5 | P | `home_l1_current_a` | Strom L1 | Current L1 | A | measurement |
| 6 | P | `home_l2_current_a` | Strom L2 | Current L2 | A | measurement |
| 7 | P | `home_l3_current_a` | Strom L3 | Current L3 | A | measurement |
| 8 | P | `home_counter_import_wh` | Zählerstand Bezug | Import meter | kWh | total_increasing |
| 9 | P | `home_counter_export_wh` | Zählerstand Einspeisung | Export meter | kWh | total_increasing |
| 10 | P | `home_today_energy_import_wh` | Bezug heute | Import today | kWh | total_increasing |
| 11 | P | `home_today_energy_export_wh` | Einspeisung heute | Export today | kWh | total_increasing |
| 12 | G* | `eg_name` | Gemeinschaft Name | Community name | Text | – |
| 13 | G | `eg_live_w` | Gemeinschaft Leistung (Rohwert) | Community power (raw) | W | – |
| 14 | G | `eg_today_export_percent` | Gemeinschaft Exportanteil heute | Community export share today | % | – |
| 15 | G | `eg_today_import_percent` | Gemeinschaft Importanteil heute | Community import share today | % | – |
| 16 | G | `eg_today_energy_export_wh` | Gemeinschaft Export heute | Community export today | kWh | – |
| 17 | G | `eg_today_energy_import_wh` | Gemeinschaft Import heute | Community import today | kWh | – |
| 18 | G* | `eg_today_export_15min_wh` | Gemeinschaft Export Viertelstunden | Community export intervals | Wh (raw_wh) | – |
| 19 | G* | `eg_today_import_15min_wh` | Gemeinschaft Import Viertelstunden | Community import intervals | Wh (raw_wh) | – |
| 20 | D | `status` | Gerätestatus | Device status | Text | – |
| 21 | D* | `last_update` | Quellzeit (Rohwert) | Source time (raw) | Text | – |
| 22 | D | `buddy_rssi_dbm` | Buddy Signalstärke | Buddy signal | dBm | measurement |
| 23 | D | `smongle_rssi_dbm` | Smongle Signalstärke | Smongle signal | dBm | measurement |
| 24 | D | `received` | Letzter Paketempfang | Last packet received | UTC | – |
| 25 | D | `connection` | Verbindung | Connection | Text | – |

Energiezähler werden durch 1000 geteilt. Intervallreihen bleiben in Wh, maximal 200 numerische Einträge, Zustand uninterpreted. Die letzten zwei Entitäten erzeugt der Reader lokal. EG-Werte dienen nicht der persönlichen Energiestatistik.
