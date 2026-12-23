# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | bank-marketing | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60139 | 0.89130 |
| 2 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48693 | 0.88267 |
| 3 | bank-marketing | logistic | 123 | central | identity / 1 | 0.60630 | 0.89085 |
| 4 | bank-marketing | logistic | 42 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 5 | bank-marketing | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60842 | 0.89130 |
| 6 | bank-marketing | logistic | 456 | central | identity / 1 | 0.59020 | 0.88886 |
| 7 | bank-marketing | logistic | 42 | central | identity / 1 | 0.60469 | 0.89085 |
| 8 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.55544 | 0.88466 |
| 9 | bank-marketing | logistic | 456 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.46893 | 0.88300 |
| 10 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.51104 | 0.88157 |
| 11 | bank-marketing | logistic | 123 | party_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.48382 | 0.88367 |
| 12 | bank-marketing | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 0.60435 | 0.89240 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 6 | paired | +0.01119 | +0.00243 |
| 2 | – | 7 | paired | -0.11776 | -0.00818 |
| 4 | – | 7 | paired | -0.13575 | -0.00785 |
| 5 | – | 7 | paired | +0.00374 | +0.00044 |
| 8 | – | 6 | paired | -0.03476 | -0.00420 |
| 9 | – | 6 | paired | -0.12127 | -0.00586 |
| 10 | – | 3 | paired | -0.09526 | -0.00929 |
| 11 | – | 3 | paired | -0.12247 | -0.00719 |
| 12 | – | 3 | paired | -0.00194 | +0.00155 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.12650 | -0.00697 |
| logistic | party_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | -0.08259 | -0.00722 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_CONCENTRATION / 3 / encoded_column / CONCENTRATED | 3/3 | +0.00433 | +0.00147 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.1143 | 0.0453 | – | 6184960 | – |
| 2 | – | – | 0.1180 | 0.0331 | – | 716800 | – |
| 3 | – | – | 0.3482 | 0.0780 | – | – | – |
| 4 | – | – | 0.0992 | 0.0353 | – | 90112 | – |
| 5 | – | – | 0.0836 | 0.0422 | – | 5611520 | – |
| 6 | – | – | 0.2494 | 0.0633 | – | – | – |
| 7 | – | – | 0.2459 | 0.0607 | – | – | – |
| 8 | – | – | 0.1474 | 0.0404 | – | 425984 | – |
| 9 | – | – | 0.0737 | 0.0407 | – | 331776 | – |
| 10 | – | – | 0.0718 | 0.0351 | – | 1552384 | – |
| 11 | – | – | 0.1044 | 0.0409 | – | 1363968 | – |
| 12 | – | – | 0.0925 | 0.0381 | – | 5517312 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
