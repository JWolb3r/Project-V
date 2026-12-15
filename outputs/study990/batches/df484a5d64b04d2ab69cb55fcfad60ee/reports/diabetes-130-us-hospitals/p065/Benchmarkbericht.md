# Benchmarkbericht

9 von 9 Läufen vollständig. 0 fehlen, 0 sind widersprüchlich.

| Lauf | Datensatz | Modell | Seed | Arm / Fusionsregel | Partition | Macro-F1 | Accuracy |
|---:|---|---|---:|---|---|---:|---:|
| 1 | diabetes-130-us-hospitals | random_forest | 456 | central | identity / 1 | 0.29565 | 0.56141 |
| 2 | diabetes-130-us-hospitals | random_forest | 123 | central | identity / 1 | 0.31304 | 0.57001 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.29631 | 0.55916 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.29631 | 0.55916 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.29631 | 0.55916 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.29631 | 0.55916 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.25104 | 0.54580 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.26095 | 0.54898 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.29631 | 0.55916 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.29631 | 0.55916 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.27587 | 0.55407 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38486 | 0.58598 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.29631 | 0.55916 |
| 3 | diabetes-130-us-hospitals | random_forest | 42 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.29631 | 0.55916 |
| 4 | diabetes-130-us-hospitals | random_forest | 123 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.28662 | 0.55718 |
| 5 | diabetes-130-us-hospitals | random_forest | 42 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.26527 | 0.54795 |
| 6 | diabetes-130-us-hospitals | random_forest | 42 | central | identity / 1 | 0.30626 | 0.56435 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.28662 | 0.55718 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.28662 | 0.55718 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.28662 | 0.55718 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.28662 | 0.55718 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.25467 | 0.55007 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.26267 | 0.55239 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.28662 | 0.55718 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.28662 | 0.55718 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.26290 | 0.55219 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38075 | 0.58743 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.26267 | 0.55239 |
| 7 | diabetes-130-us-hospitals | random_forest | 123 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.28662 | 0.55718 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / backward_elimination | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.30595 | 0.56707 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / best_party | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.30595 | 0.56707 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / cost_aware | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.30595 | 0.56707 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / diversity_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.30595 | 0.56707 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / dynamic_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.25758 | 0.55082 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / equal_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.26946 | 0.55500 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / exhaustive_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.30595 | 0.56707 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / forward_selection | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.30595 | 0.56707 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / learned_weights | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.30595 | 0.56707 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / stacking (selektierter Predictor) | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.38384 | 0.58619 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / threshold | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.26946 | 0.55500 |
| 8 | diabetes-130-us-hospitals | random_forest | 456 | party_local / top_k | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.30595 | 0.56707 |
| 9 | diabetes-130-us-hospitals | random_forest | 456 | label_holder_local | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 0.28072 | 0.55525 |

## Gepaarte Differenzen

| Lauf | Regel | Referenzlauf | Status | Δ Macro-F1 | Δ Accuracy |
|---:|---|---:|---|---:|---:|
| 3 | backward_elimination | 6 | paired | -0.00995 | -0.00519 |
| 3 | best_party | 6 | paired | -0.00995 | -0.00519 |
| 3 | cost_aware | 6 | paired | -0.00995 | -0.00519 |
| 3 | diversity_selection | 6 | paired | -0.00995 | -0.00519 |
| 3 | dynamic_selection | 6 | paired | -0.05522 | -0.01855 |
| 3 | equal_weights | 6 | paired | -0.04531 | -0.01537 |
| 3 | exhaustive_selection | 6 | paired | -0.00995 | -0.00519 |
| 3 | forward_selection | 6 | paired | -0.00995 | -0.00519 |
| 3 | learned_weights | 6 | paired | -0.03039 | -0.01028 |
| 3 | stacking | 6 | paired | +0.07860 | +0.02163 |
| 3 | threshold | 6 | paired | -0.00995 | -0.00519 |
| 3 | top_k | 6 | paired | -0.00995 | -0.00519 |
| 4 | – | 2 | paired | -0.02642 | -0.01283 |
| 5 | – | 6 | paired | -0.04099 | -0.01639 |
| 7 | backward_elimination | 2 | paired | -0.02642 | -0.01283 |
| 7 | best_party | 2 | paired | -0.02642 | -0.01283 |
| 7 | cost_aware | 2 | paired | -0.02642 | -0.01283 |
| 7 | diversity_selection | 2 | paired | -0.02642 | -0.01283 |
| 7 | dynamic_selection | 2 | paired | -0.05837 | -0.01994 |
| 7 | equal_weights | 2 | paired | -0.05037 | -0.01762 |
| 7 | exhaustive_selection | 2 | paired | -0.02642 | -0.01283 |
| 7 | forward_selection | 2 | paired | -0.02642 | -0.01283 |
| 7 | learned_weights | 2 | paired | -0.05014 | -0.01782 |
| 7 | stacking | 2 | paired | +0.06771 | +0.01742 |
| 7 | threshold | 2 | paired | -0.05037 | -0.01762 |
| 7 | top_k | 2 | paired | -0.02642 | -0.01283 |
| 8 | backward_elimination | 1 | paired | +0.01030 | +0.00567 |
| 8 | best_party | 1 | paired | +0.01030 | +0.00567 |
| 8 | cost_aware | 1 | paired | +0.01030 | +0.00567 |
| 8 | diversity_selection | 1 | paired | +0.01030 | +0.00567 |
| 8 | dynamic_selection | 1 | paired | -0.03807 | -0.01059 |
| 8 | equal_weights | 1 | paired | -0.02619 | -0.00640 |
| 8 | exhaustive_selection | 1 | paired | +0.01030 | +0.00567 |
| 8 | forward_selection | 1 | paired | +0.01030 | +0.00567 |
| 8 | learned_weights | 1 | paired | +0.01030 | +0.00567 |
| 8 | stacking | 1 | paired | +0.08819 | +0.02478 |
| 8 | threshold | 1 | paired | -0.02619 | -0.00640 |
| 8 | top_k | 1 | paired | +0.01030 | +0.00567 |
| 9 | – | 1 | paired | -0.01493 | -0.00616 |

## Differenzen über Wiederholungen

| Modell | Arm / Regel | Referenz | Partition | Paare | Mittleres Δ Macro-F1 | Mittleres Δ Accuracy |
|---|---|---|---|---:|---:|---:|
| random_forest | party_local / equal_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.04063 | -0.01313 |
| random_forest | party_local / forward_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00869 | -0.00412 |
| random_forest | party_local / cost_aware | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00869 | -0.00412 |
| random_forest | party_local / best_party | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00869 | -0.00412 |
| random_forest | party_local / exhaustive_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00869 | -0.00412 |
| random_forest | party_local / threshold | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02884 | -0.00974 |
| random_forest | party_local / stacking | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | +0.07817 | +0.02128 |
| random_forest | party_local / diversity_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00869 | -0.00412 |
| random_forest | party_local / learned_weights | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02341 | -0.00748 |
| random_forest | label_holder_local | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.02745 | -0.01179 |
| random_forest | party_local / backward_elimination | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00869 | -0.00412 |
| random_forest | party_local / top_k | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.00869 | -0.00412 |
| random_forest | party_local / dynamic_selection | central | CORRELATION_DISPERSION / 2 / encoded_column / UNCONTROLLED | 3/3 | -0.05055 | -0.01636 |

## Laufzeit und Ressourcen

Fit und Inferenz sind getrennte Phasen. Der Fit eines kNN-Laufs umfasst einen etwaigen Indexaufbau. Bei Fusion wird die Testinferenz im Bericht separat gemessen. Der JSON-Bericht enthält Messhosts, Phasenereignisse, Hyperparameter, Partitionsdetails und vollständige Lauf-IDs.

| Lauf | Suche (s) | Neue / wiederverwendete Bewertungen | Fit (s) | Inferenz (s) | Test-Replay je Fusionsregel (s) | RSS-Zuwachs (Bytes) | Kommunikationsbytes |
|---:|---:|---:|---:|---:|---|---:|---:|
| 1 | – | – | 14.1241 | 0.8593 | – | – | – |
| 2 | – | – | 15.4806 | 0.9073 | – | – | – |
| 3 | – | – | 19.1443 | – | backward_elimination 0.6297, best_party 0.7327, cost_aware 0.6527, diversity_selection 0.5617, dynamic_selection 1.4922, equal_weights 1.5109, exhaustive_selection 0.5944, forward_selection 0.6360, learned_weights 1.4473, stacking 1.3587, threshold 0.6339, top_k 0.6485 | 101519360 | – |
| 4 | – | – | 0.1234 | 0.6934 | – | 28684288 | – |
| 5 | – | – | 0.2805 | 1.5067 | – | 28749824 | – |
| 6 | – | – | 16.6355 | 1.0082 | – | – | – |
| 7 | – | – | 16.0355 | – | backward_elimination 0.7234, best_party 0.6359, cost_aware 0.6847, diversity_selection 0.7078, dynamic_selection 1.3431, equal_weights 1.3867, exhaustive_selection 0.5587, forward_selection 0.5591, learned_weights 1.1186, stacking 1.1188, threshold 1.2193, top_k 0.5934 | 91090944 | – |
| 8 | – | – | 15.4088 | – | backward_elimination 0.5162, best_party 0.5549, cost_aware 0.5318, diversity_selection 0.5393, dynamic_selection 1.0589, equal_weights 1.1724, exhaustive_selection 0.5612, forward_selection 0.5354, learned_weights 1.0794, stacking 1.0001, threshold 1.0485, top_k 0.5619 | 94142464 | – |
| 9 | – | – | 0.1268 | 0.6557 | – | 30240768 | – |

– kennzeichnet einen fehlenden oder nicht anwendbaren Wert.

[Benchmarkdaten](benchmark_report.json) · [Verifizierte Versuche](collection.json)
