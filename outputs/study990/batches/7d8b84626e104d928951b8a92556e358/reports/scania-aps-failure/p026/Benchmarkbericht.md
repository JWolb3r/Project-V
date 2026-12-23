# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79742 | 0.98475 |
| 2 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81712 | 0.98575 |
| 3 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81685 | 0.98613 |
| 4 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.78943 | 0.98425 |
| 5 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82021 | 0.98625 |
| 6 | scania-aps-failure | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.74144 | 0.98169 |
| 7 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80729 | 0.98556 |
| 8 | scania-aps-failure | logistic | 42 | central | identity / 1 | 0.87715 | 0.98975 |
| 9 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80216 | 0.98525 |
| 10 | scania-aps-failure | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77331 | 0.98356 |
| 11 | scania-aps-failure | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.77898 | 0.98400 |
| 12 | scania-aps-failure | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.82244 | 0.98625 |
| 13 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.81283 | 0.98600 |
| 14 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.79143 | 0.98450 |
| 15 | scania-aps-failure | logistic | 456 | central | identity / 1 | 0.88479 | 0.99025 |
| 16 | scania-aps-failure | logistic | 123 | central | identity / 1 | 0.87854 | 0.98975 |
| 17 | scania-aps-failure | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.80303 | 0.98513 |
| 18 | scania-aps-failure | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.75388 | 0.98269 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 8 | paired | -0.07973 | -0.00500 |
| 2 | – | 15 | paired | -0.06767 | -0.00450 |
| 3 | – | 8 | paired | -0.06030 | -0.00362 |
| 4 | – | 16 | paired | -0.08911 | -0.00550 |
| 5 | – | 16 | paired | -0.05833 | -0.00350 |
| 6 | – | 8 | paired | -0.13571 | -0.00806 |
| 7 | – | 8 | paired | -0.06986 | -0.00419 |
| 9 | – | 16 | paired | -0.07638 | -0.00450 |
| 10 | – | 16 | paired | -0.10523 | -0.00619 |
| 11 | – | 16 | paired | -0.09956 | -0.00575 |
| 12 | – | 8 | paired | -0.05470 | -0.00350 |
| 13 | – | 15 | paired | -0.07197 | -0.00425 |
| 14 | – | 15 | paired | -0.09336 | -0.00575 |
| 17 | – | 15 | paired | -0.08177 | -0.00512 |
| 18 | – | 15 | paired | -0.13091 | -0.00756 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08027 | -0.00492 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09695 | -0.00575 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.07385 | -0.00448 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.06812 | -0.00421 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.10568 | -0.00631 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.4414 | 0.1155 | – | 4210688 | – |
| 2 | – | – | 0.5958 | 0.0946 | – | 3100672 | – |
| 3 | – | – | 0.3944 | 0.1059 | – | 4743168 | – |
| 4 | – | – | 0.5149 | 0.0949 | – | 5591040 | – |
| 5 | – | – | 0.3572 | 0.0887 | – | 3584000 | – |
| 6 | – | – | 0.4562 | 0.0926 | – | 23470080 | – |
| 7 | – | – | 0.5597 | 0.1201 | – | 4947968 | – |
| 8 | – | – | 4.8381 | 0.1978 | – | – | – |
| 9 | – | – | 0.3360 | 0.1507 | – | 4603904 | – |
| 10 | – | – | 0.4890 | 0.1141 | – | 4399104 | – |
| 11 | – | – | 0.6220 | 0.1174 | – | 24768512 | – |
| 12 | – | – | 0.5579 | 0.0942 | – | 4485120 | – |
| 13 | – | – | 0.4188 | 0.0911 | – | 3788800 | – |
| 14 | – | – | 0.4717 | 0.0935 | – | 3588096 | – |
| 15 | – | – | 3.8980 | 0.3179 | – | – | – |
| 16 | – | – | 3.9907 | 0.2586 | – | – | – |
| 17 | – | – | 0.3264 | 0.1308 | – | 21458944 | – |
| 18 | – | – | 0.4031 | 0.1989 | – | 1961984 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
