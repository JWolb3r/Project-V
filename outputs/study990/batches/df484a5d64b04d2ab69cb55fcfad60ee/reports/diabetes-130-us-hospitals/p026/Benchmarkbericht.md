# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34581 | 0.56636 |
| 2 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.34511 | 0.56830 |
| 3 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30752 | 0.55002 |
| 4 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.33322 | 0.55703 |
| 5 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.26863 | 0.53680 |
| 6 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.35320 | 0.56929 |
| 8 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.32051 | 0.54658 |
| 9 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 10 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29298 | 0.54419 |
| 11 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30718 | 0.54578 |
| 12 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28517 | 0.54370 |
| 13 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.28568 | 0.54160 |
| 14 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.25849 | 0.54385 |
| 15 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30331 | 0.55535 |
| 16 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.29840 | 0.54909 |
| 17 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 0.30034 | 0.55084 |
| 18 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.05392 | -0.01757 |
| 2 | – | 18 | paired | -0.05376 | -0.01729 |
| 3 | – | 6 | paired | -0.09221 | -0.03391 |
| 4 | – | 6 | paired | -0.06650 | -0.02690 |
| 5 | – | 9 | paired | -0.13095 | -0.04859 |
| 7 | – | 9 | paired | -0.04638 | -0.01610 |
| 8 | – | 18 | paired | -0.07836 | -0.03902 |
| 10 | – | 9 | paired | -0.10661 | -0.04120 |
| 11 | – | 6 | paired | -0.09255 | -0.03815 |
| 12 | – | 9 | paired | -0.11441 | -0.04169 |
| 13 | – | 18 | paired | -0.11319 | -0.04399 |
| 14 | – | 6 | paired | -0.14123 | -0.04008 |
| 15 | – | 18 | paired | -0.09556 | -0.03025 |
| 16 | – | 18 | paired | -0.10047 | -0.03650 |
| 17 | – | 9 | paired | -0.09925 | -0.03455 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08374 | -0.03093 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08223 | -0.03276 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.11610 | -0.03926 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.09579 | -0.03432 |
| logistic | party_local | central | CORRELATION_DISPERSION / 5 / raw_feature_group / UNCONTROLLED | 3/3 | -0.08393 | -0.03133 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 9.2445 | 0.2030 | – | 14057472 | – |
| 2 | – | – | 5.9749 | 0.1946 | – | 13541376 | – |
| 3 | – | – | 10.5391 | 0.2424 | – | 13553664 | – |
| 4 | – | – | 13.6944 | 0.2295 | – | 14315520 | – |
| 5 | – | – | 2.8859 | 0.1793 | – | 13209600 | – |
| 6 | – | – | 102.0660 | 0.6642 | – | – | – |
| 7 | – | – | 10.5273 | 0.2250 | – | 11800576 | – |
| 8 | – | – | 11.5088 | 0.2130 | – | 13869056 | – |
| 9 | – | – | 102.7226 | 0.5742 | – | – | – |
| 10 | – | – | 13.1259 | 0.2349 | – | 14462976 | – |
| 11 | – | – | 3.5928 | 0.2097 | – | 87183360 | – |
| 12 | – | – | 3.7267 | 0.2038 | – | 13795328 | – |
| 13 | – | – | 2.8274 | 0.1547 | – | 14860288 | – |
| 14 | – | – | 5.1580 | 0.1704 | – | 12550144 | – |
| 15 | – | – | 10.6084 | 0.2090 | – | 96944128 | – |
| 16 | – | – | 8.5165 | 0.4220 | – | 13275136 | – |
| 17 | – | – | 10.6709 | 0.2111 | – | 98164736 | – |
| 18 | – | – | 112.7124 | 0.7831 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
