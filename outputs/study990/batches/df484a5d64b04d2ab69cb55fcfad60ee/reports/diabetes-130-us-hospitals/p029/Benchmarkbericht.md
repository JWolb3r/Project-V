# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.26008 | 0.54282 |
| 2 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.37849 | 0.58319 |
| 3 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25036 | 0.53905 |
| 4 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25891 | 0.54158 |
| 5 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.26132 | 0.54382 |
| 6 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.26894 | 0.54174 |
| 8 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.26510 | 0.54367 |
| 9 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25037 | 0.53890 |
| 10 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.26956 | 0.54535 |
| 11 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 12 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25793 | 0.54224 |
| 13 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38853 | 0.58319 |
| 14 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.26055 | 0.54130 |
| 15 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.26749 | 0.54573 |
| 16 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 17 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.38202 | 0.58377 |
| 18 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 0.25393 | 0.54257 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | -0.13965 | -0.04111 |
| 2 | – | 11 | paired | -0.02109 | -0.00220 |
| 3 | – | 11 | paired | -0.14922 | -0.04634 |
| 4 | – | 6 | paired | -0.14082 | -0.04235 |
| 5 | – | 16 | paired | -0.13755 | -0.04178 |
| 7 | – | 11 | paired | -0.13064 | -0.04365 |
| 8 | – | 16 | paired | -0.13377 | -0.04192 |
| 9 | – | 11 | paired | -0.14921 | -0.04649 |
| 10 | – | 16 | paired | -0.12931 | -0.04025 |
| 12 | – | 16 | paired | -0.14094 | -0.04335 |
| 13 | – | 6 | paired | -0.01119 | -0.00074 |
| 14 | – | 11 | paired | -0.13904 | -0.04409 |
| 15 | – | 6 | paired | -0.13223 | -0.03820 |
| 17 | – | 16 | paired | -0.01685 | -0.00182 |
| 18 | – | 6 | paired | -0.14580 | -0.04136 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.13978 | -0.04298 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.01638 | -0.00159 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.13468 | -0.04223 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.14532 | -0.04373 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 5 / encoded_column / CONCENTRATED | 3/3 | -0.13627 | -0.04136 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 7.1025 | 0.3408 | – | 25702400 | – |
| 2 | – | – | 6.9282 | 0.4891 | – | 97959936 | – |
| 3 | – | – | 7.3455 | 0.4929 | – | 27553792 | – |
| 4 | – | – | 5.5375 | 0.3711 | – | 26824704 | – |
| 5 | – | – | 4.8643 | 0.4784 | – | 27951104 | – |
| 6 | – | – | 85.8032 | 0.8328 | – | – | – |
| 7 | – | – | 9.3948 | 0.4578 | – | 25571328 | – |
| 8 | – | – | 7.9612 | 0.6389 | – | 27402240 | – |
| 9 | – | – | 2.5995 | 0.3809 | – | 25010176 | – |
| 10 | – | – | 11.1791 | 0.4546 | – | 27791360 | – |
| 11 | – | – | 87.2388 | 0.6307 | – | – | – |
| 12 | – | – | 8.7013 | 0.3888 | – | 27615232 | – |
| 13 | – | – | 8.1938 | 0.4559 | – | 92229632 | – |
| 14 | – | – | 7.3729 | 0.4078 | – | 25178112 | – |
| 15 | – | – | 5.6238 | 0.3664 | – | 26509312 | – |
| 16 | – | – | 93.0196 | 0.5968 | – | – | – |
| 17 | – | – | 9.5052 | 0.4575 | – | 96804864 | – |
| 18 | – | – | 6.5048 | 0.4781 | – | 24825856 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
