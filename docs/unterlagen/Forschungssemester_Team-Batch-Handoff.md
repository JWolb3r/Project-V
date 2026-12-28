# Forschungssemester: Team-Batch-Handoff

**Stand:** Abgleich des im Projekt festgehaltenen Project-V-Fork-`main`-Snapshots vom 25.12.2026. Die Zahlen unten beziehen sich auf diesen ausgewerteten Snapshot; sie sind keine neue Ausführung oder aktuelle Live-Neuauszählung der Batch-Dateien.

## Zuständigkeiten

Die ursprüngliche Themenaufteilung war vorläufig und ist nicht als endgültig bestätigte Forschungsaufteilung dokumentiert:

| Person | Ursprünglicher Schwerpunkt |
| --- | --- |
| Lars | Verteilte und föderierte Lernarchitekturen, insbesondere Modelltraining |
| Alex | Verteiltes AutoML, besonders Preprocessing, Feature Selection und Feature Engineering |
| Joel | Infrastruktur und Hyperparameteroptimierung für verteiltes/föderiertes Lernen, einschließlich Ressourcen, Speicher und Performance |

Für die konkrete Team-Batchstudie wurde anders aufgeteilt: Joel bearbeitete die Vorlagen p001–p070; Lars und Alex die Vorlagen p071–p210. Der Plan umfasst 210 Vorlagen über 11 Datenverträge und damit 2.310 Konfigurationen. Die drei Seeds sind 42, 123 und 456.

## Ergebnis des Abgleichs auf Fork-main

| Teilbereich | Stand im ausgewerteten Snapshot | Übergabe |
| --- | --- | --- |
| Joel, p001–p070 | 770/770 Konfigurationen erfolgreich; 321 mit allen drei Berichtsdateien | 449 `benchmark_report.json` und 446 `collection.json` fehlen im Git-Snapshot. Ob diese 895 Dateien lokal vorhanden sind, war noch ungeklärt. |
| Lars/Alex, p071–p210 | 1.522/1.540 erfolgreich; vorhandene Berichte vollständig | 18 Konfigurationen hatten keinen erfolgreichen Ersatzlauf. |
| Gesamt | 2.292/2.310 erfolgreich (99,22 %); 1.843 mit allen drei Berichtsdateien | Fehlende Artefakte und erfolglose Konfigurationen vor der abschließenden Gesamtauswertung klären. |

Die 18 Konfigurationen ohne erfolgreichen Ersatzlauf:

- **Wisconsin:** p169, p170, p177, p178 — NN
- **Diabetes:** p141–p150 — XGB
- **UNSW binär:** p173 — NN; p203 — kNN
- **UNSW multiklass:** p178, p179 — NN

Bei diesen Läufen war ein Trainingsprozess mit Exit-Code 1 vermerkt. Die konkrete Ursache war damit nicht belegt.

## Joel: fehlende JSON-Berichte

Die im Snapshot fehlenden 449 `benchmark_report.json` verteilen sich so:

| Vertrag | Vorlagen | Anzahl |
| --- | --- | ---: |
| Diabetes | p031–p032, p035–p043, p045–p048, p050–p052, p055–p060 | 24 |
| Forest Cover Type | p033–p034, p037–p060 | 26 |
| Home Credit | p021, p023–p070 | 49 |
| Otto | p001–p070 | 70 |
| Scania | p001–p070 | 70 |
| Telco | p001–p070 | 70 |
| UNSW binär | p001–p070 | 70 |
| UNSW multiklass | p001–p070 | 70 |
| **Summe** |  | **449** |

Die 446 fehlenden `collection.json` folgen denselben Lücken, mit drei Ausnahmen: Diabetes p037 und p039 sowie Home Credit p024. Bei diesen drei Konfigurationen fehlte der Benchmarkbericht, aber nicht die Collection-Datei.

**Nächster Schritt:** die 895 Dateien gezielt in den vorhandenen lokalen Ausgaben suchen und ihre Zuordnung zu den bereits erfolgreichen Läufen prüfen. Im Snapshot war die lokale Verfügbarkeit noch nicht bestätigt. Keine Ergebnisdateien aus bloßen Summary-Werten rekonstruieren.

## Lars/Alex: Wiederholungen

Die 18 oben aufgeführten Konfigurationen diagnostizieren und, sofern möglich, erfolgreich wiederholen. Danach Status- und Summary-Dateien erneut abgleichen und prüfen, ob alle erwarteten Berichte für p071–p210 vorhanden sind. Die Wiederholungen müssen den ursprünglichen Vertrag und die betreffende Konfiguration beibehalten, damit sie mit den übrigen Läufen vergleichbar bleiben.

## Gemeinsame Auswertung und Grenzen

Nach Klärung der fehlenden JSON-Dateien und der 18 Konfigurationen:

1. Vollständigkeit über alle 210 Vorlagen und 11 Verträge prüfen; kumulative Batches und Reparaturläufe deduplizieren.
2. Die Gesamtauswertung fair nach Modellfamilie und Parteienzahl paaren; Klassenmetriken und auffällige Datensatzunterschiede einbeziehen.
3. Den zentralen Ensemble-/Stacking-Vergleich separat kontrollieren und ein statistisch geeignetes Verfahren festlegen.
4. Ergebnisse und Unsicherheit für Paper und Teambericht zusammenführen.

Die bereits vorhandenen Status- und Summary-Zeilen waren im abgeglichenen Snapshot gültig. Das belegt keine unabhängige Reproduktion jedes Fits: Modellartefakte, Einzelvorhersagen und Manifeste lagen dort nicht als vollständiger Satz vor; ein vollständiger Replay- oder Bytevergleich war nicht erfolgt. Die Ergebnisse sind deshalb als deskriptive Auswertung dieses Snapshots einzuordnen. Wiederholte Seeds und gemeinsam verwendete Splits sind keine unabhängigen Stichproben.

Ein Cache-/Worker-A/B-Test (1/2/4/8 Worker, gleiche Hardware und frische Ausgabeordner) bleibt eine zusätzliche offene Performance-Untersuchung. Er ist von der unmittelbaren Vervollständigung der Team-Batch-Auswertung getrennt.

## Quellen

- [Ausgewerteter Fork-main-Output-Snapshot](https://github.com/JWolb3r/Project-V/tree/0c39a3c4f245577fb4487f25365dae28a8b288af/outputs)
- [Frühere Team-Teilstudie p001–p070](https://github.com/JWolb3r/Project-V/tree/28605f732df83cedf321d48c22df912aa1eddc49/outputs/study990/batches)
- [Pipeline- und Studienplan](https://github.com/JWolb3r/Project-V/blob/96c15c2c08c8fc8cb66f16ccdae154fc9f6e34ec/profiles/pipelines/README.md)
