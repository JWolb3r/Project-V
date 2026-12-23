# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | otto-group | xgboost | 123 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59531 | 0.72002 |
| 1 | otto-group | xgboost | 123 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.45703 | 0.59777 |
| 1 | otto-group | xgboost | 123 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59531 | 0.72002 |
| 1 | otto-group | xgboost | 123 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59531 | 0.72002 |
| 1 | otto-group | xgboost | 123 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60916 | 0.73465 |
| 1 | otto-group | xgboost | 123 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57341 | 0.71639 |
| 1 | otto-group | xgboost | 123 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59531 | 0.72002 |
| 1 | otto-group | xgboost | 123 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59531 | 0.72002 |
| 1 | otto-group | xgboost | 123 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.52291 | 0.65845 |
| 1 | otto-group | xgboost | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72577 | 0.78652 |
| 1 | otto-group | xgboost | 123 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.54862 | 0.67469 |
| 1 | otto-group | xgboost | 123 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.59531 | 0.72002 |
| 2 | otto-group | xgboost | 456 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57976 | 0.69611 |
| 2 | otto-group | xgboost | 456 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.43268 | 0.57991 |
| 2 | otto-group | xgboost | 456 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57976 | 0.69611 |
| 2 | otto-group | xgboost | 456 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57976 | 0.69611 |
| 2 | otto-group | xgboost | 456 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.61813 | 0.73917 |
| 2 | otto-group | xgboost | 456 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56352 | 0.71283 |
| 2 | otto-group | xgboost | 456 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57976 | 0.69611 |
| 2 | otto-group | xgboost | 456 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57976 | 0.69611 |
| 2 | otto-group | xgboost | 456 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.51496 | 0.66928 |
| 2 | otto-group | xgboost | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72452 | 0.77909 |
| 2 | otto-group | xgboost | 456 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55212 | 0.65983 |
| 2 | otto-group | xgboost | 456 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.57135 | 0.71453 |
| 3 | otto-group | xgboost | 456 | central | identity / 1 | 0.74599 | 0.79792 |
| 4 | otto-group | xgboost | 42 | party_local / backward_elimination | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60058 | 0.72738 |
| 4 | otto-group | xgboost | 42 | party_local / best_party | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48666 | 0.61385 |
| 4 | otto-group | xgboost | 42 | party_local / cost_aware | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60058 | 0.72738 |
| 4 | otto-group | xgboost | 42 | party_local / diversity_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60058 | 0.72738 |
| 4 | otto-group | xgboost | 42 | party_local / dynamic_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.62221 | 0.73885 |
| 4 | otto-group | xgboost | 42 | party_local / equal_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.55854 | 0.70944 |
| 4 | otto-group | xgboost | 42 | party_local / exhaustive_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60058 | 0.72738 |
| 4 | otto-group | xgboost | 42 | party_local / forward_selection | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60058 | 0.72738 |
| 4 | otto-group | xgboost | 42 | party_local / learned_weights | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.56653 | 0.70039 |
| 4 | otto-group | xgboost | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.72513 | 0.77949 |
| 4 | otto-group | xgboost | 42 | party_local / threshold | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.48666 | 0.61385 |
| 4 | otto-group | xgboost | 42 | party_local / top_k | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.60058 | 0.72738 |
| 5 | otto-group | xgboost | 42 | central | identity / 1 | 0.74646 | 0.79905 |
| 6 | otto-group | xgboost | 123 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.25814 | 0.49111 |
| 7 | otto-group | xgboost | 456 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.41776 | 0.50921 |
| 8 | otto-group | xgboost | 123 | central | identity / 1 | 0.74782 | 0.80026 |
| 9 | otto-group | xgboost | 42 | label_holder_local | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 0.44257 | 0.55454 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 1 | backward_elimination | 8 | paired | -0.15252 | -0.08024 |
| 1 | best_party | 8 | paired | -0.29080 | -0.20249 |
| 1 | cost_aware | 8 | paired | -0.15252 | -0.08024 |
| 1 | diversity_selection | 8 | paired | -0.15252 | -0.08024 |
| 1 | dynamic_selection | 8 | paired | -0.13866 | -0.06561 |
| 1 | equal_weights | 8 | paired | -0.17441 | -0.08387 |
| 1 | exhaustive_selection | 8 | paired | -0.15252 | -0.08024 |
| 1 | forward_selection | 8 | paired | -0.15252 | -0.08024 |
| 1 | learned_weights | 8 | paired | -0.22492 | -0.14181 |
| 1 | stacking | 8 | paired | -0.02205 | -0.01374 |
| 1 | threshold | 8 | paired | -0.19920 | -0.12557 |
| 1 | top_k | 8 | paired | -0.15252 | -0.08024 |
| 2 | backward_elimination | 3 | paired | -0.16623 | -0.10181 |
| 2 | best_party | 3 | paired | -0.31331 | -0.21800 |
| 2 | cost_aware | 3 | paired | -0.16623 | -0.10181 |
| 2 | diversity_selection | 3 | paired | -0.16623 | -0.10181 |
| 2 | dynamic_selection | 3 | paired | -0.12786 | -0.05874 |
| 2 | equal_weights | 3 | paired | -0.18247 | -0.08508 |
| 2 | exhaustive_selection | 3 | paired | -0.16623 | -0.10181 |
| 2 | forward_selection | 3 | paired | -0.16623 | -0.10181 |
| 2 | learned_weights | 3 | paired | -0.23103 | -0.12864 |
| 2 | stacking | 3 | paired | -0.02147 | -0.01883 |
| 2 | threshold | 3 | paired | -0.19387 | -0.13809 |
| 2 | top_k | 3 | paired | -0.17464 | -0.08339 |
| 4 | backward_elimination | 5 | paired | -0.14588 | -0.07167 |
| 4 | best_party | 5 | paired | -0.25980 | -0.18520 |
| 4 | cost_aware | 5 | paired | -0.14588 | -0.07167 |
| 4 | diversity_selection | 5 | paired | -0.14588 | -0.07167 |
| 4 | dynamic_selection | 5 | paired | -0.12425 | -0.06020 |
| 4 | equal_weights | 5 | paired | -0.18792 | -0.08961 |
| 4 | exhaustive_selection | 5 | paired | -0.14588 | -0.07167 |
| 4 | forward_selection | 5 | paired | -0.14588 | -0.07167 |
| 4 | learned_weights | 5 | paired | -0.17993 | -0.09866 |
| 4 | stacking | 5 | paired | -0.02132 | -0.01955 |
| 4 | threshold | 5 | paired | -0.25980 | -0.18520 |
| 4 | top_k | 5 | paired | -0.14588 | -0.07167 |
| 6 | – | 8 | paired | -0.48969 | -0.30915 |
| 7 | – | 3 | paired | -0.32823 | -0.28870 |
| 9 | – | 5 | paired | -0.30389 | -0.24451 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / top_k | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15768 | -0.07843 |
| xgboost | party_local / equal_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.18160 | -0.08619 |
| xgboost | party_local / forward_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15488 | -0.08457 |
| xgboost | party_local / backward_elimination | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15488 | -0.08457 |
| xgboost | party_local / stacking | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.02162 | -0.01737 |
| xgboost | party_local / diversity_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15488 | -0.08457 |
| xgboost | party_local / dynamic_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.13026 | -0.06152 |
| xgboost | party_local / exhaustive_selection | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15488 | -0.08457 |
| xgboost | party_local / cost_aware | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.15488 | -0.08457 |
| xgboost | party_local / threshold | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21762 | -0.14962 |
| xgboost | label_holder_local | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.37393 | -0.28079 |
| xgboost | party_local / best_party | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.28797 | -0.20190 |
| xgboost | party_local / learned_weights | central | CORRELATION_GROUPING / 5 / encoded_column / UNCONTROLLED | 3/3 | -0.21196 | -0.12303 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 25.5822 | – | backward_elimination 1.1997, best_party 0.4632, cost_aware 1.6447, diversity_selection 1.3589, dynamic_selection 1.7347, equal_weights 1.6845, exhaustive_selection 0.8490, forward_selection 1.1259, learned_weights 0.9884, stacking 1.4783, threshold 0.4949, top_k 1.0526 | 11202560 | – |
| 2 | – | – | 25.3465 | – | backward_elimination 0.6891, best_party 0.2528, cost_aware 0.6430, diversity_selection 0.6040, dynamic_selection 1.1222, equal_weights 1.2752, exhaustive_selection 0.6633, forward_selection 0.5886, learned_weights 1.1388, stacking 1.8367, threshold 0.5182, top_k 1.0861 | 11096064 | – |
| 3 | – | – | 12.0979 | 0.8350 | – | – | – |
| 4 | – | – | 29.4645 | – | backward_elimination 0.9154, best_party 0.2863, cost_aware 1.0026, diversity_selection 0.6353, dynamic_selection 1.2624, equal_weights 0.9144, exhaustive_selection 1.0320, forward_selection 0.9353, learned_weights 2.2294, stacking 1.4573, threshold 0.2047, top_k 1.0146 | 11595776 | – |
| 5 | – | – | 15.4842 | 0.4230 | – | – | – |
| 6 | – | – | 0.1139 | 0.5459 | – | 1503232 | – |
| 7 | – | – | 0.1193 | 0.2537 | – | 1626112 | – |
| 8 | – | – | 14.7732 | 0.5472 | – | – | – |
| 9 | – | – | 0.1246 | 0.3527 | – | 1712128 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
