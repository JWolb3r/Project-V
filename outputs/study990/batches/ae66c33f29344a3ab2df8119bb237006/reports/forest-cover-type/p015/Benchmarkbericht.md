# Benchmarkbericht

12 von 12 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | forest-cover-type | logistic | 42 | central | identity / 1 | 0.53663 | 0.72409 |
| 2 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.37088 | 0.68994 |
| 3 | forest-cover-type | logistic | 456 | central | identity / 1 | 0.53521 | 0.72454 |
| 4 | forest-cover-type | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.27296 | 0.55677 |
| 5 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.40391 | 0.70410 |
| 6 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28353 | 0.57270 |
| 7 | forest-cover-type | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.28060 | 0.56538 |
| 8 | forest-cover-type | logistic | 42 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.41750 | 0.69724 |
| 9 | forest-cover-type | logistic | 123 | central | identity / 1 | 0.53002 | 0.72637 |
| 10 | forest-cover-type | logistic | 456 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.36244 | 0.60070 |
| 11 | forest-cover-type | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.31196 | 0.55164 |
| 12 | forest-cover-type | logistic | 123 | party_local | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 0.35826 | 0.57724 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 3 | paired | -0.16434 | -0.03460 |
| 4 | – | 9 | paired | -0.25706 | -0.16960 |
| 5 | – | 9 | paired | -0.12612 | -0.02227 |
| 6 | – | 1 | paired | -0.25310 | -0.15139 |
| 7 | – | 3 | paired | -0.25461 | -0.15916 |
| 8 | – | 1 | paired | -0.11913 | -0.02685 |
| 10 | – | 3 | paired | -0.17277 | -0.12384 |
| 11 | – | 1 | paired | -0.22466 | -0.17245 |
| 12 | – | 9 | paired | -0.17176 | -0.14913 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.13934 | -0.05765 |
| logistic | party_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.19640 | -0.11171 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 3 / encoded_column / UNCONTROLLED | 3/3 | -0.24544 | -0.16707 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 47.5055 | 0.9184 | – | – | – |
| 2 | – | – | 18.4557 | 0.7621 | – | 11681792 | – |
| 3 | – | – | 49.6128 | 0.9055 | – | – | – |
| 4 | – | – | 10.7778 | 0.7929 | – | 19042304 | – |
| 5 | – | – | 17.6673 | 0.7867 | – | 11694080 | – |
| 6 | – | – | 11.8577 | 0.7207 | – | 19247104 | – |
| 7 | – | – | 12.4751 | 0.7480 | – | 18747392 | – |
| 8 | – | – | 16.1530 | 0.7059 | – | 19005440 | – |
| 9 | – | – | 43.0714 | 0.9973 | – | – | – |
| 10 | – | – | 11.8304 | 0.6940 | – | 13193216 | – |
| 11 | – | – | 10.1776 | 0.6467 | – | 25395200 | – |
| 12 | – | – | 14.3537 | 0.7855 | – | 11730944 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
