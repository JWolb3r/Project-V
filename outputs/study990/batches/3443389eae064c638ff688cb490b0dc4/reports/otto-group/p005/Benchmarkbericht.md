# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | logistic | 123 | central | identity / 1 | 0.69986 | 0.76705 |
| 2 | otto-group | logistic | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59627 | 0.71792 |
| 3 | otto-group | logistic | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.56774 | 0.69594 |
| 4 | otto-group | logistic | 456 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59295 | 0.69716 |
| 5 | otto-group | logistic | 42 | central | identity / 1 | 0.69971 | 0.76479 |
| 6 | otto-group | logistic | 42 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.59122 | 0.69845 |
| 7 | otto-group | logistic | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.57381 | 0.70507 |
| 8 | otto-group | logistic | 123 | party_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.54764 | 0.67865 |
| 9 | otto-group | logistic | 456 | central | identity / 1 | 0.69529 | 0.76454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | – | 1 | paired | -0.10359 | -0.04913 |
| 3 | – | 5 | paired | -0.13197 | -0.06884 |
| 4 | – | 9 | paired | -0.10234 | -0.06739 |
| 6 | – | 5 | paired | -0.10850 | -0.06634 |
| 7 | – | 9 | paired | -0.12148 | -0.05947 |
| 8 | – | 1 | paired | -0.15222 | -0.08840 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| logistic | party_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.12102 | -0.07404 |
| logistic | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.11901 | -0.05915 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 6.7000 | 0.2387 | – | – | – |
| 2 | – | – | 2.9459 | 0.1185 | – | 13291520 | – |
| 3 | – | – | 2.7367 | 0.1119 | – | 13479936 | – |
| 4 | – | – | 2.8302 | 0.1301 | – | 2588672 | – |
| 5 | – | – | 7.5720 | 0.1889 | – | – | – |
| 6 | – | – | 3.5081 | 0.3355 | – | 3563520 | – |
| 7 | – | – | 2.6418 | 0.1643 | – | 11116544 | – |
| 8 | – | – | 3.0911 | 0.1893 | – | 3235840 | – |
| 9 | – | – | 6.4049 | 0.1699 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
