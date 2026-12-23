# Dateiübersicht der Datensätze

Stand: 15.12.2026. Die lokale Ablage unter `Data\` enthält **52 Dateien**:
34 entpackte Datensatz- und Begleitdateien sowie 18 Archive und Metadatendateien.
Diese Übersicht versioniert nur Dateinamen und Kurzbeschreibungen, keine Rohdaten.

Die Kaggle-Quellen stehen in [VFL_Kaggle_Datensaetze.csv](VFL_Kaggle_Datensaetze.csv).
Welche Dateien die Runs tatsächlich laden, bestimmen die
[Datensatzprofile](../../profiles/datasets/). **Ja** bedeutet hier konfigurierte
Nutzung; es ist keine Aussage darüber, ob die lokale Datei die Prüfsummenprüfung
bereits besteht. Nicht verwendete Dateien werden derzeit auch nicht mit anderen
Tabellen verknüpft.

## Entpackte Dateien

### Breast Cancer Wisconsin

Profil: `breast-cancer-wisconsin`; Ziel: `diagnosis` (gutartig oder bösartig).

| Datei relativ zum Repository | Kurzbeschreibung | Im Run verwendet |
|---|---|---|
| `Data\BreastCancerWisconsin\data.csv` | Zellkernmerkmale aus Brustgewebe, Fall-ID und Diagnose. | Ja, Hauptdatei |

### Diabetes 130 US Hospitals

Profil: `diabetes-130-us-hospitals`; Ziel: `readmitted` (erneute Krankenhausaufnahme).

| Datei relativ zum Repository | Kurzbeschreibung | Im Run verwendet |
|---|---|---|
| `Data\Diabetes\diabetic_data.csv` | Krankenhausaufenthalte von Diabetespatienten mit Diagnosen, Medikamenten, Behandlung und Wiederaufnahmeziel. | Ja, Hauptdatei |
| `Data\Diabetes\description.pdf` | Mitgelieferte PDF-Begleitdokumentation zum Datensatz. | Nein, Dokumentation |

### Telco Customer Churn

Profil: `telco-customer-churn`; Ziel: `Churn` (Kündigung).

| Datei relativ zum Repository | Kurzbeschreibung | Im Run verwendet |
|---|---|---|
| `Data\TelcoCustomerChurn\WA_Fn-UseC_-Telco-Customer-Churn.csv` | Kundenmerkmale, Vertragsdaten, gebuchte Dienste, Kosten und Kündigungskennzeichen. | Ja, Hauptdatei |

### Bank Marketing

Profil: `bank-marketing`; Ziel: `y` (Abschluss eines Festgeldprodukts).

| Datei relativ zum Repository | Kurzbeschreibung | Im Run verwendet |
|---|---|---|
| `Data\UCIBankMarketing\bank-full.csv` | Vollständige Variante mit Kunden-, Finanz- und Kampagnenmerkmalen sowie Abschlussziel; Semikolon als Trennzeichen. | Ja, Hauptdatei |
| `Data\UCIBankMarketing\bank.csv` | Kleinere Variante der Marketingdaten mit demselben Spaltenschema. | Nein |

### Credit Card Fraud

Profil: `credit-card-fraud`; Ziel: `Class` (Betrugskennzeichen).

| Datei relativ zum Repository | Kurzbeschreibung | Im Run verwendet |
|---|---|---|
| `Data\CreditCardFraudDetection\creditcard.csv` | Kreditkartentransaktionen mit Zeit, Betrag, anonymisierten Merkmalen `V1` bis `V28` und Betrugslabel. | Ja, Hauptdatei |

### Home Credit Default Risk

Profil: `home-credit-default-risk`; Ziel: `TARGET` (Zahlungsschwierigkeiten).
Der aktuelle Run nutzt nur die Haupttabelle, keine zusätzlichen Kredithistorien.

| Datei relativ zum Repository | Kurzbeschreibung | Im Run verwendet |
|---|---|---|
| `Data\HomeCreditDefaultRisk\application_train.csv` | Kreditanträge mit Kunden-, Einkommens- und Kreditmerkmalen sowie bekanntem `TARGET`. | Ja, Hauptdatei |
| `Data\HomeCreditDefaultRisk\application_test.csv` | Wettbewerbs-Testdaten der Kreditanträge ohne `TARGET`. | Nein |
| `Data\HomeCreditDefaultRisk\bureau.csv` | Informationen zu bei einer Kreditauskunftei erfassten Krediten, verknüpfbar über Kunden- und Kredit-IDs. | Nein |
| `Data\HomeCreditDefaultRisk\bureau_balance.csv` | Monatlicher Status der Auskunftei-Kredite aus `bureau.csv`. | Nein |
| `Data\HomeCreditDefaultRisk\previous_application.csv` | Frühere Kreditanträge mit beantragten Beträgen, Vertragsmerkmalen und Antragsstatus. | Nein |
| `Data\HomeCreditDefaultRisk\POS_CASH_balance.csv` | Monatliche Bestände und Statusinformationen früherer POS-/Barkredite, einschließlich Raten und Verzug. | Nein |
| `Data\HomeCreditDefaultRisk\credit_card_balance.csv` | Monatliche Kreditkartenstände, Limits, Zahlungen, Abhebungen und Verzugsmerkmale. | Nein |
| `Data\HomeCreditDefaultRisk\installments_payments.csv` | Geplante und tatsächliche Ratenzahlungen mit Beträgen und Zahlungsterminen. | Nein |
| `Data\HomeCreditDefaultRisk\HomeCredit_columns_description.csv` | Datenwörterbuch mit Tabellen-, Spalten- und Merkmalsbeschreibungen. | Nein, Dokumentation |
| `Data\HomeCreditDefaultRisk\sample_submission.csv` | Muster für eine Wettbewerbseinreichung mit `SK_ID_CURR` und vorhergesagtem `TARGET`. | Nein |

### Forest Cover Type

Profil: `forest-cover-type`; Ziel: `Cover_Type` (Waldtyp).

| Datei relativ zum Repository | Kurzbeschreibung | Im Run verwendet |
|---|---|---|
| `Data\ForestCoverType\covtype.csv` | Gelände-, Höhen-, Entfernungs-, Wildnis- und Bodenmerkmale mit Waldtypklasse. | Ja, Hauptdatei |

### Otto Group Product Classification

Profil: `otto-group`; Ziel: `target` (Produktklasse `Class_1` bis `Class_9`).

| Datei relativ zum Repository | Kurzbeschreibung | Im Run verwendet |
|---|---|---|
| `Data\OttoGroupProductClassification\train.csv` | Produkt-ID, 93 anonymisierte Merkmale `feat_1` bis `feat_93` und bekannte Produktklasse. | Ja, Hauptdatei |
| `Data\OttoGroupProductClassification\test.csv` | Wettbewerbs-Testprodukte mit ID und denselben Merkmalen, aber ohne Zielklasse. | Nein |
| `Data\OttoGroupProductClassification\sampleSubmission.csv` | Muster für eine Wettbewerbseinreichung mit ID und je einer Vorhersagespalte pro Produktklasse. | Nein |

### Scania APS Failure

Profil: `scania-aps-failure`; Ziel: `class` (APS-bezogener Fehler oder kein APS-Fehler).

| Datei relativ zum Repository | Kurzbeschreibung | Im Run verwendet |
|---|---|---|
| `Data\AirPressureSystemFailuresInScaniaTrucks\aps_failure_training_set.csv` | Trainingsdaten mit 170 technischen Messmerkmalen und Fehlerklasse. | Ja, Training |
| `Data\AirPressureSystemFailuresInScaniaTrucks\aps_failure_test_set.csv` | Separater Testsatz mit demselben Merkmals- und Zielschema. | Ja, offizieller Test |
| `Data\AirPressureSystemFailuresInScaniaTrucks\aps_failure_training_set_processed_8bit.csv` | Mitgelieferte alternative Trainingsdatei mit Suffix `processed_8bit` und demselben Spaltenschema; konkrete Aufbereitung hier nicht geprüft. | Nein |
| `Data\AirPressureSystemFailuresInScaniaTrucks\aps_failure_test_set_processed_8bit.csv` | Entsprechende alternative Testdatei mit Suffix `processed_8bit`; konkrete Aufbereitung hier nicht geprüft. | Nein |
| `Data\AirPressureSystemFailuresInScaniaTrucks\aps_failure_description.txt` | Mitgelieferte Textbeschreibung des APS-Datensatzes. | Nein, Dokumentation |

### UNSW-NB15

Zwei Profile lesen dieselben Dateien:
`unsw-nb15-binary` nutzt `label` (Normalverkehr/Angriff),
`unsw-nb15-multiclass` nutzt `attack_cat` (Verkehrs-/Angriffskategorie).

| Datei relativ zum Repository | Kurzbeschreibung | Im Run verwendet |
|---|---|---|
| `Data\UNSW_NB15\UNSW_NB15_training-set.csv` | Netzwerkflussmerkmale des konfigurierten Trainingssatzes mit ID, `label` und `attack_cat`. | Ja, Training für beide Profile |
| `Data\UNSW_NB15\UNSW_NB15_testing-set.csv` | Separater Netzwerktestsatz mit demselben Spaltenschema und beiden Zielspalten. | Ja, offizieller Test für beide Profile |
| `Data\UNSW_NB15\UNSW-NB15_1.csv` | Erster Teil der umfangreicheren Netzwerk-Rohdaten, einschließlich IP-Adressen; 49 Spalten ohne Kopfzeile. | Nein |
| `Data\UNSW_NB15\UNSW-NB15_2.csv` | Zweiter Teil der Netzwerk-Rohdaten mit demselben 49-Spalten-Schema ohne Kopfzeile. | Nein |
| `Data\UNSW_NB15\UNSW-NB15_3.csv` | Dritter Teil der Netzwerk-Rohdaten mit demselben 49-Spalten-Schema ohne Kopfzeile. | Nein |
| `Data\UNSW_NB15\UNSW-NB15_4.csv` | Vierter Teil der Netzwerk-Rohdaten mit demselben 49-Spalten-Schema ohne Kopfzeile. | Nein |
| `Data\UNSW_NB15\NUSW-NB15_features.csv` | Merkmalsverzeichnis mit Nummer, Name, Datentyp und Beschreibung; die Schreibweise `NUSW` entspricht der gelieferten Datei. | Nein, Dokumentation |
| `Data\UNSW_NB15\UNSW-NB15_LIST_EVENTS.csv` | Übersicht der Angriffskategorien und Unterkategorien mit Ereigniszahlen. | Nein, Dokumentation |

## Downloadarchive und Kaggle-Metadaten

Die Originaldownloads liegen unter `Data\raw\`. ZIP-Dateien enthalten die
gelieferten Daten und Begleitdateien; die JSON-Dateien enthalten die mitgelieferten
Kaggle-Metadaten, etwa Beschreibungen, Quellen-/Lizenzangaben und Schemainformationen.
Keine dieser 18 Dateien wird unmittelbar vom Training geladen.

| Datei relativ zum Repository | Kurzbeschreibung |
|---|---|
| `Data\raw\airpressuresystem\archive.zip` | Originalarchiv des Scania-APS-Datensatzes. |
| `Data\raw\airpressuresystem\aps-failure-at-scania-trucks-data-set-metadata.json` | Kaggle-Metadaten zu Scania APS Failure. |
| `Data\raw\breastcancer\archive.zip` | Originalarchiv von Breast Cancer Wisconsin. |
| `Data\raw\breastcancer\breast-cancer-wisconsin-data-metadata.json` | Kaggle-Metadaten zu Breast Cancer Wisconsin. |
| `Data\raw\creditfraud\archive.zip` | Originalarchiv der Kreditkarten-Betrugsdaten. |
| `Data\raw\creditfraud\creditcardfraud-metadata.json` | Kaggle-Metadaten zu Credit Card Fraud. |
| `Data\raw\diabetic\archive.zip` | Originalarchiv der Diabetes-Krankenhausdaten. |
| `Data\raw\diabetic\diabetes-metadata.json` | Kaggle-Metadaten zum Diabetes-Datensatz. |
| `Data\raw\forestcovertype\archive.zip` | Originalarchiv von Forest Cover Type. |
| `Data\raw\forestcovertype\forest-cover-type-dataset-metadata.json` | Kaggle-Metadaten zu Forest Cover Type. |
| `Data\raw\homecredit\home-credit-default-risk.zip` | Originalarchiv des Home-Credit-Wettbewerbs. |
| `Data\raw\ottogroupproduct\otto-group-product-classification-challenge.zip` | Originalarchiv des Otto-Produktklassifikationswettbewerbs. |
| `Data\raw\telcocustomerchurn\archive.zip` | Originalarchiv der Telco-Kündigungsdaten. |
| `Data\raw\telcocustomerchurn\telco-customer-churn-metadata.json` | Kaggle-Metadaten zu Telco Customer Churn. |
| `Data\raw\ucibank\archive.zip` | Originalarchiv der Bank-Marketing-Daten. |
| `Data\raw\ucibank\bank-marketing-dataset-metadata.json` | Kaggle-Metadaten zu Bank Marketing. |
| `Data\raw\unsw\archive.zip` | Originalarchiv des UNSW-NB15-Datensatzes. |
| `Data\raw\unsw\unsw-nb15-metadata.json` | Kaggle-Metadaten zu UNSW-NB15. |

## Hinweis zu den Prüfsummen

Bei Bank Marketing, Credit Card Fraud, Forest Cover Type, Home Credit und Otto
wichen die lokalen SHA-256-Prüfsummen beim Check vom 15.12.2026 von den Profilen ab.
Nach rechnerischer Umwandlung von LF- zu CRLF-Zeilenenden passten alle fünf
Prüfsummen. Die Dateien und Datenverträge wurden dabei nicht verändert; ohne
Angleichung können diese fünf Datensätze weiterhin an der Prüfsummenprüfung
scheitern.
