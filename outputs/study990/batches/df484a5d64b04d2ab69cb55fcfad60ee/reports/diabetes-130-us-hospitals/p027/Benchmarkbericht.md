# Benchmarkbericht

18 von 18 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34655 | 0.57087 |
| 2 | diabetes-130-us-hospitals | logistic | 123 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.35438 | 0.57011 |
| 3 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28859 | 0.54507 |
| 4 | diabetes-130-us-hospitals | logistic | 123 | central | identity / 1 | 0.39973 | 0.58393 |
| 5 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29714 | 0.54549 |
| 6 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30393 | 0.55027 |
| 7 | diabetes-130-us-hospitals | logistic | 42 | central | identity / 1 | 0.39959 | 0.58539 |
| 8 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30136 | 0.54548 |
| 9 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.29192 | 0.54449 |
| 10 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30209 | 0.55221 |
| 11 | diabetes-130-us-hospitals | logistic | 456 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.28107 | 0.54471 |
| 12 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30967 | 0.55140 |
| 13 | diabetes-130-us-hospitals | logistic | 456 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30140 | 0.54840 |
| 14 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.34154 | 0.56973 |
| 15 | diabetes-130-us-hospitals | logistic | 456 | central | identity / 1 | 0.39887 | 0.58560 |
| 16 | diabetes-130-us-hospitals | logistic | 42 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30389 | 0.54389 |
| 17 | diabetes-130-us-hospitals | logistic | 42 | label_holder_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.30630 | 0.54614 |
| 18 | diabetes-130-us-hospitals | logistic | 123 | party_local | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 0.31319 | 0.54874 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | – | 15 | paired | -0.05232 | -0.01473 |
| 2 | – | 4 | paired | -0.04534 | -0.01382 |
| 3 | – | 7 | paired | -0.11099 | -0.04032 |
| 5 | – | 15 | paired | -0.10173 | -0.04010 |
| 6 | – | 15 | paired | -0.09494 | -0.03532 |
| 8 | – | 4 | paired | -0.09836 | -0.03845 |
| 9 | – | 4 | paired | -0.10780 | -0.03944 |
| 10 | – | 7 | paired | -0.09750 | -0.03318 |
| 11 | – | 15 | paired | -0.11779 | -0.04089 |
| 12 | – | 4 | paired | -0.09006 | -0.03253 |
| 13 | – | 15 | paired | -0.09747 | -0.03719 |
| 14 | – | 7 | paired | -0.05804 | -0.01566 |
| 16 | – | 7 | paired | -0.09570 | -0.04150 |
| 17 | – | 7 | paired | -0.09329 | -0.03924 |
| 18 | – | 4 | paired | -0.08654 | -0.03519 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07272 | -0.02327 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10118 | -0.03830 |
| logistic | label_holder_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.07870 | -0.03009 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.10370 | -0.03962 |
| logistic | party_local | central | FEATURE_IMPORTANCE_BALANCING / 5 / encoded_column / BALANCED | 3/3 | -0.09299 | -0.03456 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 11.6744 | 0.3688 | – | 23789568 | – |
| 2 | – | – | 9.8160 | 0.4528 | – | 93237248 | – |
| 3 | – | – | 7.1809 | 0.3909 | – | 25505792 | – |
| 4 | – | – | 94.6418 | 0.9721 | – | – | – |
| 5 | – | – | 7.8058 | 0.4101 | – | 27189248 | – |
| 6 | – | – | 4.8084 | 0.3903 | – | 23461888 | – |
| 7 | – | – | 106.0629 | 0.6562 | – | – | – |
| 8 | – | – | 8.1502 | 0.4585 | – | 28065792 | – |
| 9 | – | – | 7.2678 | 0.3614 | – | 26755072 | – |
| 10 | – | – | 9.2493 | 0.6047 | – | 25714688 | – |
| 11 | – | – | 6.5793 | 0.3761 | – | 27430912 | – |
| 12 | – | – | 7.0969 | 0.3813 | – | 20549632 | – |
| 13 | – | – | 8.8714 | 0.3777 | – | 95830016 | – |
| 14 | – | – | 11.8665 | 0.6294 | – | 25477120 | – |
| 15 | – | – | 113.3929 | 0.6804 | – | – | – |
| 16 | – | – | 7.9260 | 0.5320 | – | 26902528 | – |
| 17 | – | – | 7.3298 | 0.4711 | – | 100536320 | – |
| 18 | – | – | 8.4617 | 0.5386 | – | 24784896 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
