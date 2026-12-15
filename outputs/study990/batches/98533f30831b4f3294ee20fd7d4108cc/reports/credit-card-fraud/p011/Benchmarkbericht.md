# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | credit-card-fraud | logistic | 123 | central | identity / 1 | 0.82040 | 0.99917 |
| 2 | credit-card-fraud | logistic | 123 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.79289 | 0.99916 |
| 3 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.66457 | 0.99893 |
| 4 | credit-card-fraud | logistic | 42 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.70188 | 0.99902 |
| 5 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.81175 | 0.99928 |
| 6 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71404 | 0.99902 |
| 7 | credit-card-fraud | logistic | 42 | central | identity / 1 | 0.82040 | 0.99917 |
| 8 | credit-card-fraud | logistic | 456 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.72524 | 0.99902 |
| 9 | credit-card-fraud | logistic | 456 | central | identity / 1 | 0.82040 | 0.99917 |
| 10 | credit-card-fraud | logistic | 42 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.82125 | 0.99930 |
| 11 | credit-card-fraud | logistic | 456 | label_holder_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.71625 | 0.99903 |
| 12 | credit-card-fraud | logistic | 123 | party_local | RANDOM / 3 / encoded_column / UNCONTROLLED | 0.74978 | 0.99912 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.02751 | -0.00002 |
| 3 | – | 1 | paired | -0.15584 | -0.00025 |
| 4 | – | 7 | paired | -0.11852 | -0.00016 |
| 5 | – | 9 | paired | -0.00866 | +0.00011 |
| 6 | – | 7 | paired | -0.10636 | -0.00016 |
| 8 | – | 9 | paired | -0.09516 | -0.00016 |
| 10 | – | 7 | paired | +0.00085 | +0.00012 |
| 11 | – | 9 | paired | -0.10415 | -0.00014 |
| 12 | – | 1 | paired | -0.07062 | -0.00005 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.02614 | +0.00006 |
| logistic | party_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.11912 | -0.00019 |
| logistic | label_holder_local | central | RANDOM / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.08340 | -0.00011 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 0.9961 | 0.2360 | – | – | – |
| 2 | – | – | 0.5076 | 0.2163 | – | 11239424 | – |
| 3 | – | – | 0.5308 | 0.2899 | – | 10444800 | – |
| 4 | – | – | 0.4748 | 0.2152 | – | 10723328 | – |
| 5 | – | – | 0.5007 | 0.3430 | – | 10485760 | – |
| 6 | – | – | 0.5515 | 0.2819 | – | 8425472 | – |
| 7 | – | – | 1.4426 | 0.2887 | – | – | – |
| 8 | – | – | 0.4985 | 0.3827 | – | 8699904 | – |
| 9 | – | – | 1.1771 | 0.1965 | – | – | – |
| 10 | – | – | 0.4241 | 0.3042 | – | 10592256 | – |
| 11 | – | – | 0.4131 | 0.3007 | – | 11935744 | – |
| 12 | – | – | 0.5351 | 0.3182 | – | 10559488 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
