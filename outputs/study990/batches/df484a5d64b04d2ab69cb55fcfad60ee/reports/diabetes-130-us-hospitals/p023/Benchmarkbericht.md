# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26268 | 0.54125 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25196 | 0.54272 |
| 3 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26678 | 0.54234 |
| 4 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 5 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36248 | 0.57663 |
| 6 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.31497 | 0.55104 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 8 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30704 | 0.54923 |
| 9 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.28865 | 0.54751 |
| 10 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.26917 | 0.54444 |
| 11 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.27921 | 0.54416 |
| 12 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.28643 | 0.54482 |
| 13 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.34895 | 0.56973 |
| 14 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.36584 | 0.57682 |
| 15 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 16 | diabetes-130-us-hospitals | logistic | 456 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.28051 | 0.54727 |
| 17 | diabetes-130-us-hospitals | logistic | 123 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.30763 | 0.54904 |
| 18 | diabetes-130-us-hospitals | logistic | 42 | party_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25761 | 0.53959 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 7 | paired | -0.13691 | -0.04414 |
| 2 | – | 4 | paired | -0.14777 | -0.04121 |
| 3 | – | 15 | paired | -0.13209 | -0.04325 |
| 5 | – | 15 | paired | -0.03639 | -0.00897 |
| 6 | – | 7 | paired | -0.08461 | -0.03435 |
| 8 | – | 4 | paired | -0.09269 | -0.03470 |
| 9 | – | 15 | paired | -0.11022 | -0.03808 |
| 10 | – | 4 | paired | -0.13056 | -0.03948 |
| 11 | – | 15 | paired | -0.11966 | -0.04143 |
| 12 | – | 7 | paired | -0.11316 | -0.04057 |
| 13 | – | 7 | paired | -0.05064 | -0.01566 |
| 14 | – | 4 | paired | -0.03388 | -0.00711 |
| 16 | – | 15 | paired | -0.11836 | -0.03833 |
| 17 | – | 4 | paired | -0.09209 | -0.03489 |
| 18 | – | 7 | paired | -0.14198 | -0.04580 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.06114 | -0.01888 |
| logistic | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.08451 | -0.02948 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13030 | -0.04120 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13892 | -0.04287 |
| logistic | party_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.09879 | -0.03689 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.1811 | 0.4392 | – | 28528640 | – |
| 2 | – | – | 8.0907 | 0.4678 | – | 29614080 | – |
| 3 | – | – | 6.0038 | 0.4622 | – | 32301056 | – |
| 4 | – | – | 97.0037 | 1.0285 | – | – | – |
| 5 | – | – | 8.7662 | 0.4486 | – | 31899648 | – |
| 6 | – | – | 9.7652 | 0.8472 | – | 28364800 | – |
| 7 | – | – | 103.1185 | 0.8077 | – | – | – |
| 8 | – | – | 4.3368 | 0.3828 | – | 91275264 | – |
| 9 | – | – | 7.5137 | 0.5889 | – | 97533952 | – |
| 10 | – | – | 8.9283 | 0.4549 | – | 28286976 | – |
| 11 | – | – | 8.3914 | 0.5240 | – | 29487104 | – |
| 12 | – | – | 7.5738 | 0.4412 | – | 28942336 | – |
| 13 | – | – | 9.8934 | 0.4963 | – | 101212160 | – |
| 14 | – | – | 5.7042 | 0.4276 | – | 28303360 | – |
| 15 | – | – | 110.0952 | 0.7275 | – | – | – |
| 16 | – | – | 7.9204 | 0.4195 | – | 30433280 | – |
| 17 | – | – | 8.9567 | 0.5093 | – | 28332032 | – |
| 18 | – | – | 7.4916 | 0.4874 | – | 28024832 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
