# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | unsw-nb15-binary | xgboost | 456 | central | identity / 1 | 0.89082 | 0.89896 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89005 | 0.89836 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89005 | 0.89836 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89005 | 0.89836 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89891 | 0.90706 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89989 | 0.90804 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89891 | 0.90706 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89005 | 0.89836 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89005 | 0.89836 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89031 | 0.89861 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89840 | 0.90665 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89891 | 0.90706 |
| 2 | unsw-nb15-binary | xgboost | 42 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89005 | 0.89836 |
| 3 | unsw-nb15-binary | xgboost | 123 | central | identity / 1 | 0.89028 | 0.89849 |
| 4 | unsw-nb15-binary | xgboost | 42 | central | identity / 1 | 0.88994 | 0.89816 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88878 | 0.89696 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88878 | 0.89696 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88878 | 0.89696 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89201 | 0.90014 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89298 | 0.90113 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89201 | 0.90014 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88878 | 0.89696 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88878 | 0.89696 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88878 | 0.89696 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89256 | 0.90074 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89201 | 0.90014 |
| 5 | unsw-nb15-binary | xgboost | 456 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88878 | 0.89696 |
| 6 | unsw-nb15-binary | xgboost | 42 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89005 | 0.89836 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / backward_elimination | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88837 | 0.89653 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / best_party | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88837 | 0.89653 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / cost_aware | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88837 | 0.89653 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / diversity_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89460 | 0.90253 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / dynamic_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89537 | 0.90334 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / equal_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89460 | 0.90253 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / exhaustive_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88837 | 0.89653 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / forward_selection | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88837 | 0.89653 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / learned_weights | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88837 | 0.89653 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / stacking (selektierter Predictor) | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89646 | 0.90446 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / threshold | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.89460 | 0.90253 |
| 7 | unsw-nb15-binary | xgboost | 123 | party_local / top_k | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88837 | 0.89653 |
| 8 | unsw-nb15-binary | xgboost | 456 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88866 | 0.89765 |
| 9 | unsw-nb15-binary | xgboost | 123 | label_holder_local | RANDOM / 2 / encoded_column / UNCONTROLLED | 0.88837 | 0.89653 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 2 | backward_elimination | 4 | paired | +0.00011 | +0.00019 |
| 2 | best_party | 4 | paired | +0.00011 | +0.00019 |
| 2 | cost_aware | 4 | paired | +0.00011 | +0.00019 |
| 2 | diversity_selection | 4 | paired | +0.00896 | +0.00889 |
| 2 | dynamic_selection | 4 | paired | +0.00995 | +0.00988 |
| 2 | equal_weights | 4 | paired | +0.00896 | +0.00889 |
| 2 | exhaustive_selection | 4 | paired | +0.00011 | +0.00019 |
| 2 | forward_selection | 4 | paired | +0.00011 | +0.00019 |
| 2 | learned_weights | 4 | paired | +0.00036 | +0.00044 |
| 2 | stacking | 4 | paired | +0.00846 | +0.00849 |
| 2 | threshold | 4 | paired | +0.00896 | +0.00889 |
| 2 | top_k | 4 | paired | +0.00011 | +0.00019 |
| 5 | backward_elimination | 1 | paired | -0.00203 | -0.00201 |
| 5 | best_party | 1 | paired | -0.00203 | -0.00201 |
| 5 | cost_aware | 1 | paired | -0.00203 | -0.00201 |
| 5 | diversity_selection | 1 | paired | +0.00119 | +0.00117 |
| 5 | dynamic_selection | 1 | paired | +0.00217 | +0.00217 |
| 5 | equal_weights | 1 | paired | +0.00119 | +0.00117 |
| 5 | exhaustive_selection | 1 | paired | -0.00203 | -0.00201 |
| 5 | forward_selection | 1 | paired | -0.00203 | -0.00201 |
| 5 | learned_weights | 1 | paired | -0.00203 | -0.00201 |
| 5 | stacking | 1 | paired | +0.00174 | +0.00178 |
| 5 | threshold | 1 | paired | +0.00119 | +0.00117 |
| 5 | top_k | 1 | paired | -0.00203 | -0.00201 |
| 6 | – | 4 | paired | +0.00011 | +0.00019 |
| 7 | backward_elimination | 3 | paired | -0.00191 | -0.00197 |
| 7 | best_party | 3 | paired | -0.00191 | -0.00197 |
| 7 | cost_aware | 3 | paired | -0.00191 | -0.00197 |
| 7 | diversity_selection | 3 | paired | +0.00431 | +0.00404 |
| 7 | dynamic_selection | 3 | paired | +0.00508 | +0.00484 |
| 7 | equal_weights | 3 | paired | +0.00431 | +0.00404 |
| 7 | exhaustive_selection | 3 | paired | -0.00191 | -0.00197 |
| 7 | forward_selection | 3 | paired | -0.00191 | -0.00197 |
| 7 | learned_weights | 3 | paired | -0.00191 | -0.00197 |
| 7 | stacking | 3 | paired | +0.00618 | +0.00597 |
| 7 | threshold | 3 | paired | +0.00431 | +0.00404 |
| 7 | top_k | 3 | paired | -0.00191 | -0.00197 |
| 8 | – | 1 | paired | -0.00215 | -0.00132 |
| 9 | – | 3 | paired | -0.00191 | -0.00197 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| xgboost | party_local / forward_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00128 | -0.00126 |
| xgboost | party_local / backward_elimination | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00128 | -0.00126 |
| xgboost | party_local / stacking | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00546 | +0.00541 |
| xgboost | party_local / learned_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00119 | -0.00118 |
| xgboost | party_local / diversity_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00482 | +0.00470 |
| xgboost | party_local / cost_aware | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00128 | -0.00126 |
| xgboost | party_local / top_k | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00128 | -0.00126 |
| xgboost | party_local / exhaustive_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00128 | -0.00126 |
| xgboost | party_local / best_party | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00128 | -0.00126 |
| xgboost | party_local / dynamic_selection | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00573 | +0.00563 |
| xgboost | party_local / threshold | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00482 | +0.00470 |
| xgboost | label_holder_local | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00132 | -0.00103 |
| xgboost | party_local / equal_weights | central | RANDOM / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.00482 | +0.00470 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 2.2650 | 0.5540 | – | – | – |
| 2 | – | – | 2.1796 | – | backward_elimination 0.4269, best_party 0.4184, cost_aware 0.4217, diversity_selection 0.8820, dynamic_selection 0.8390, equal_weights 0.8140, exhaustive_selection 0.4183, forward_selection 0.4198, learned_weights 0.8358, stacking 0.8257, threshold 0.8337, top_k 0.4321 | – | – |
| 3 | – | – | 2.3316 | 0.5650 | – | – | – |
| 4 | – | – | 2.4021 | 0.5164 | – | – | – |
| 5 | – | – | 2.2206 | – | backward_elimination 0.4283, best_party 0.4245, cost_aware 0.4093, diversity_selection 0.8581, dynamic_selection 0.8961, equal_weights 0.8297, exhaustive_selection 0.4404, forward_selection 0.4486, learned_weights 0.8100, stacking 0.8258, threshold 0.8284, top_k 0.4166 | – | – |
| 6 | – | – | 0.0168 | 0.5062 | – | – | – |
| 7 | – | – | 2.3085 | – | backward_elimination 0.4344, best_party 0.4077, cost_aware 0.4162, diversity_selection 0.8202, dynamic_selection 0.8345, equal_weights 0.8678, exhaustive_selection 0.4222, forward_selection 0.4222, learned_weights 0.8354, stacking 0.8410, threshold 0.8335, top_k 0.4191 | – | – |
| 8 | – | – | 0.0086 | 0.4485 | – | – | – |
| 9 | – | – | 0.0103 | 0.4733 | – | – | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
