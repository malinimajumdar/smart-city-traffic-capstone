# Smart City Traffic Intelligence: From Data Analytics to AI-Powered Mobility

**NUS School of Computing — AI, Machine Learning and Data Science **

## 1. Project overview

This capstone project transforms historical traffic and weather observations into an end-to-end traffic intelligence prototype. It combines descriptive analytics, reproducible Python engineering, machine learning, explainability, travel-window recommendations and simulated model deployment and monitoring.

The dataset is the Metro Interstate Traffic Volume dataset, covering westbound I-94 near Minneapolis–St Paul, USA, during 2012–2018. The project supports evidence-based understanding of traffic demand and potential lower-traffic travel periods in this corridor. It is an academic prototype, not a live navigation, traffic-control or accident-prediction service.

## 2. Solution architecture

```mermaid
flowchart TD
    A[Historical traffic and weather CSV] --> B[Part 1: SQLite, statistics and Power BI]
    A --> C[Part 2: Python cleaning and validation]
    B --> D[Analytical findings]
    C --> E[Canonical hourly dataset]
    E --> F[Feature engineering, figures and CLI]
    E --> G[Part 3: ML, clustering and deep learning]
    D --> G
    G --> H[Saved RF v1 and MLflow provenance]
    E --> I[Historical travel-window recommendation]
    H --> J[RF prediction comparison and Tree SHAP]
    I --> J
    H --> K[FastAPI mock and simulated monitoring]
    J --> L[Integrated mobility decision support]
    K --> L
```

Part 1 establishes the analytical context; Part 2 provides validated data and reusable workflows; Part 3 extends these foundations into predictive and responsible AI. The recommendation engine ranks historical travel windows, while the integrated RF model independently evaluates the selected windows.

## 3. Data foundation

| Dataset | Rows | Columns |
|---|---:|---:|
| Original CSV | 48,204 | 9 |
| Canonical cleaned hourly dataset | 40,575 | 11 |
| Part 2 feature-engineered dataset | 40,575 | 36 |

The Python pipeline validates the schema and timestamps, standardizes categories, removes 17 exact duplicates, handles invalid sensor values using monthly medians, corrects holiday indicators, consolidates repeated hourly observations and converts Kelvin to Celsius. Final validation recorded zero duplicate timestamps, missing numeric values or remaining invalid sensor readings. Missing historical periods were not fabricated.

Part 2 adds calendar and cyclical features, weather indicators, scaling and relative congestion categories. Its congestion quartiles are 1,249, 3,427 and 4,952 vehicles/hour. Congestion definitions differ across tasks and should not be used interchangeably.

## 4. Repository structure

The following layout combines the existing Part 1 and Part 2 documentation with the intended Part 3 organization. Final paths and artifact access will be confirmed during GitHub check-in.

```text
smart-city-traffic-capstone/
├── README.md
├── part1_data_analytics/
│   ├── sql/
│   │   ├── TrafficPatternSQLite.db
│   │   └── TrafficPatternSQLitePart1.sqbpro
│   │   └── Task1_Traffic_Analysis.sql
|   ├── statistics/   
|   |   └── Task2_Statistics _Correlation.sql
│   │   └── Task3_Probability_Analysis.sql
│   ├── powerbi/
│   │   └── Metro_Traffic_Intelligence_Dashboard.pbix
│   |── insights/
│   |   └── Part1_Data_Analytics_Insights_Report.docx
|   |   └── Part1 Task 1 Insight.docx
|   |   └── Part1 Task 2 Insight.docx
|   |   └── Part1 Task 3 Insight.docx
|   |   └── Part1 Task 4 Insight.docx
├── part2_python/
│   ├── README.md
│   ├── METHODOLOGY_AND_FINDINGS.md
│   ├── TASK4_REPORT.md
│   ├── .gitignore
│   ├── data/processed
│     │    └── traffic_clean.csv
│     │    └──traffic_features.csv
│   ├── pipeline.py
│   ├── feature_engineering.py
│   ├── visualizations.py
│   ├── cli_app/traffic_cli.py
│   ├── figures/
│     │    └──01_hourly_traffic_demand.png
│     │    └──02_weekday_vs_weekend.png
│     │    └──03_traffic_by_weather.png
│     │    └──04_temperature_vs_traffic.png
│   ├── notebooks/
│   │      └── NUS_Capstone_Part2.ipynb
│   ├── logs/
│     │    └──cli_app.log
│     │    └──feature_engineering.log
│     │    └──feature_engineering_debug.log
│     │    └──pipeline.log
│     │    └──visualisation.log
├── part3_machine_learning/
│    ├── README.md
│    ├── README_Part3_Integration.md
│    ├── Responsible_AI_report.pdf
│    ├── Part 3 Analysis Insights and methodology.pdf
│    ├── notebooks/
│    │   ├── Part3_Task1_Supervised_ML.ipynb
│    │   ├── Part3_Task2_Unsupervised_ML.ipynb
│    │   ├── Part3_Task3_Deep_Learning.ipynb
│    │   ├── Part3_Task4_MLflow_Experiment_Tracking.ipynb
│    │   └── Part3_Task6_MLOps_Deployment.ipynb
│    ├── recommendation_system/
│    │   └── Part3_Task5_Traffic_Recommendation_System.ipynb
│    │   └── Route_Recommendation_Analysis.pdf 
│    ├── models/
│    │   ├── random_forest_v1.joblib
│    │   ├── random_forest_v1_metadata.json
│    │   ├── random_forest_v2.joblib
│    │   └── random_forest_v2_metadata.json
│    ├── mlflow/
│    │   ├── mlflow.db
│    │   ├── mlflow_task6.db
│    │   ├── mlflow_artifacts_backup.zip
│    │   ├── historical_artifacts/
│    │   └── task6_artifacts/
│    ├── deployment/
│    │   └── app.py
│    ├── monitoring/
│    │   ├── monitoring_alert_dashboard.png
│    │   ├── monitoring_config.json
│    │   └── prediction_drift_results.csv
│    ├── evidence/
│    │   ├── task6_evidence_validation.csv
│    │   └── task6_evidence_validation.json
│    ├── integration/                       # Six exported integration evidence files
│    │   ├── part3_integration_scenario_results.csv
│    │   ├── part3_rf_v1_shap_contributions_corrected.csv
│    │   ├── part3_integration_audit.json
│    │   ├── part3_consolidated_integration_evidence.json
│    │   └── mlops_integration_evidence/
│            ├── rf_v1_monitoring_verified.csv
│            └── rf_v1_v2_mlflow_provenance.csv
└── Final_Capstone_Report.pdf              # Final capstone report

```


## 5. Tools and technologies

| Area | Tools |
|---|---|
| Data analytics | SQLite, SQL, descriptive statistics, probability |
| Business intelligence | Power BI Desktop, Power Query |
| Python engineering | Python 3, pandas, NumPy, argparse, logging |
| Visualisation | Matplotlib |
| Machine learning | scikit-learn, Logistic Regression, Linear Regression, Random Forest, K-means, Apriori |
| Deep learning and XAI | TensorFlow/Keras, LSTM, SHAP |
| MLOps | MLflow, SQLite tracking backend, joblib, FastAPI, TestClient |
| Development and version control | Google Colab, Git, GitHub |

## 6. Part 1 — Data analytics

SQLite analysis, descriptive statistics, probability and Power BI establish the empirical foundation for the later Python and AI workflows.

| Task | Principal findings |
|---|---|
| 1 — SQL annual trends | Average hourly traffic increased from 3,193.70 in 2016 to 3,376.59 in 2017 (+5.73%), while recorded annual totals rose 17.53%. Unequal observation coverage limits annual comparisons. |
| 1 — Holiday analysis | New Year's Day temperature rose 3.00°C between 2016 and 2017 while average traffic rose 16.14%; Labor Day traffic rose 11.32% in 2017 despite a 3.72°C temperature decline. No New Year's Day 2015 observations were available. |
| 2 — Descriptive statistics | Across 40,575 hours: mean 3,290.65, median 3,427, population standard deviation 1,984.75 vehicles/hour; range 0–7,280. Two suspected zero-volume sensor dropouts were retained in the reported baseline. |
| 2 — Correlation | Pearson r = +0.1393 across 40,565 observations after excluding ten invalid 0 K readings; temperature alone has limited explanatory value. |
| 3 — Probability | Congestion (>5,500 vehicles/hour) occurred in 6,107 hours (15.05%); clear weather in 32.94%; joint probability 4.34%. |
| 3 — Conditional probability and odds | P(clear given congestion) = 28.85%; P(high temperature given congestion) = 27.82%. Congestion probability was 13.18% in clear versus 17.10% in cloudy weather (odds ratio 0.7363). The observed joint probability differs from the independence benchmark; statistical significance was not established. |
| 4 — Power BI | In 2017, traffic peaked around 16:00 (~5,800 vehicles/hour), with lows around 02:00–03:00 (~400). Dashboard KPIs: 40,575 hours, adjusted mean traffic 3,290.81 vehicles/hour, mean temperature 8.24°C. |

The Power BI dashboard includes daily trends (2015–2017), hourly patterns (2017), weather comparisons, a temperature scatter plot and slicers for hour, weather and traffic category. Its weather comparison reports Smoke (4,443 vehicles/hour) as highest and Squall (420) as lowest; rare categories require caution. Its three traffic categories use fixed cutoffs of 4,500 and 5,500 vehicles/hour.

**Data-quality interpretation:** SQL consolidation retained one representative observation per timestamp using weather severity priority. The original 48,204 rows included 17 exact duplicates and 5,445 timestamp groups with repeated observations; 7,629 excess rows were removed overall. The September 2014–May 2015 gap and partial years limit annual comparisons. Holiday analysis used calendar dates rather than midnight-only labels. The SQL baseline and Power BI adjusted measures use different sensor treatments; they should not be treated as identical to Part 2 outputs.


## 7. Part 2 — Python pipeline and analytics application

### Methodology and validation

The pipeline produced 40,575 rows and 11 columns; feature engineering added 25 features without losing observations. The four quartile-based categories (Low, Moderate, High, Severe) contain 10,146, 10,142, 10,145 and 10,142 observations respectively. Independent execution of the feature-engineering script matched notebook column names and values. These relative categories are distinct from Part 1 fixed thresholds.

### Key findings

| Indicator | Recorded result |
|---|---:|
| Highest average hourly traffic (16:00) | 5,708.61 vehicles/hour |
| Lowest average hourly traffic (03:00) | 373.21 vehicles/hour |
| Weekday average | 3,557.44 vehicles/hour |
| Weekend average | 2,624.49 vehicles/hour |
| Weekend traffic relative to weekday | 26.23% lower |
| Temperature–traffic Pearson correlation | 0.1396 |

Hour of day and day type reveal strong descriptive traffic patterns. Temperature alone explains little variation (R² approximately 0.0195). Part 2 reports Clouds (3,616.71 vehicles/hour), Haze (3,587.80), Clear (3,055.16) and Fog (2,647.44). Squall (420) has only one observation. The Part 1 and Part 2 weather rankings definition differ due to difference in weather priority hierarchy being set. These hierarchies can change the representative weather category selected for timestamps containing multiple weather observations, thereby affecting category-wise observation counts and average traffic volumes. Both approaches retain 40,575 unique hourly observations.

The Part 2 correlation of 0.1396 and Part 1 correlation of 0.1393 both indicate a weak positive relationship under their respective data treatments. Weather comparisons are subject to sample-size and time-of-day effects; these findings do not establish causality. Weekday demand peaks at 16:00 and weekend demand at 13:00, supporting day-type-specific historical recommendations.

### Installation and execution

From the repository root, use a Python 3 environment and install the Part 2 dependencies:

```bash
python -m pip install pandas numpy matplotlib
```

Place the original `Metro_Interstate_Traffic_Volume.csv` in the repository root or change the input path. The following commands follow the existing Part 2 documentation:

```bash
python part2_python/pipeline.py --input "Metro_Interstate_Traffic_Volume.csv" --output "part2_python/data/processed/traffic_clean.csv" --log "part2_python/logs/pipeline.log"

python part2_python/feature_engineering.py --input "part2_python/data/processed/traffic_clean.csv" --output "part2_python/data/processed/traffic_features.csv" --log "part2_python/logs/feature_engineering.log"

python part2_python/visualizations.py --input "part2_python/data/processed/traffic_features.csv" --output-dir "part2_python/figures" --log "part2_python/logs/visualisation.log"
```

Four generated figures cover hourly traffic demand, weekday/weekend comparisons, weather conditions and temperature versus traffic.

### Mini-application (CLI)

The CLI reads `part2_python/data/processed/traffic_features.csv` and supports four commands:

```bash
python part2_python/cli_app/traffic_cli.py --data "part2_python/data/processed/traffic_features.csv" query --datetime "2017-06-01 08:00"

python part2_python/cli_app/traffic_cli.py --data "part2_python/data/processed/traffic_features.csv" peak-hours --day-type weekday --top 3

python part2_python/cli_app/traffic_cli.py --data "part2_python/data/processed/traffic_features.csv" compare

python part2_python/cli_app/traffic_cli.py --data "part2_python/data/processed/traffic_features.csv" recommend --day-type weekend --top 3
```

These commands query an hourly observation, identify peak periods, compare day types and recommend historical lower-traffic periods. The documented robustness verification passed all four tests. See the Part 2 README and Task 4 report for details.

## 8. Part 3 — Machine learning and AI

### Essential accident-proxy disclosure

**No real accident dataset was sourced or used.** The classification target is a weather-related high-risk proxy derived from traffic congestion and adverse weather/visibility conditions. It is not observed crash ground truth. Classifier outputs must not be interpreted as validated accident probabilities or actual crash predictions.

The Task 1 congestion quartiles were calculated before the chronological split using the complete cleaned dataset, creating potential test-set information leakage in the target definition. Future prospective evaluation should calculate thresholds from training data only and hold them fixed for later periods.

### Tasks and recorded results

| Task | Method | Key outcome |
|---|---|---|
| 1 — Supervised ML | Logistic Regression and RF classification; Linear Regression and RF regression | RF classifier F1 0.9340; RF regressor MAE 223.90, RMSE 381.40, R² 0.9627 |
| 2 — Unsupervised ML | K-means and Apriori | 4 clusters; silhouette 0.4786; 216 frequent itemsets, 383 rules, 84 positive congestion rules |
| 3 — Deep learning and XAI | 24-hour LSTM; gradient-boosted SHAP comparator | LSTM MAE 221.71; comparator MAE 167.57 on matched sequences |
| 4 — Advanced AI | MLflow experiment tracking | 6 retrospective runs across 3 experiments |
| 5 — Recommendation | Historical weather/day-type travel-window ranking | 5 functional scenarios; minimum sample-count fallback |
| 6 — MLOps | RF versioning, FastAPI mock, simulated monitoring | v1 selected; 6/6 API tests and 20 Task 6 integration checks passed |
| 7 — Responsible AI | Bias, fairness, governance and sustainability | Standalone written assessment; no quantitative subgroup fairness audit claimed |

Task 1 uses 34,042 training observations through 2017 and 6,533 test observations in 2018. The LSTM uses 6,223 valid continuous test sequences. Task 1 and Task 3 results are not a strictly comparable common-test-set ranking. Original Task 3 SHAP explains the gradient-boosted comparator, not the LSTM.

### Model deployment and monitoring simulation

RF v1 was selected over v2 (MAE 223.9011 versus 227.0325 vehicles/hour). The saved v1 has RMSE 381.4030 and R² 0.962685. The Task 6 MLOps deliverables include the model binaries, metadata, deployment/app.py, MLflow database and associated artifacts, monitoring configuration and validation evidence. The saved model files are retained in the `models/` directory for deployment and inference, with corresponding copies in the MLflow artifact directories to preserve experiment traceability and model-version provenance.
**Git LFS:** Both trained Random Forest model versions and their corresponding MLflow model artifacts are stored using Git Large File Storage (Git LFS). The model binaries can be downloaded using GitHub's **View raw** option or retrieved by cloning the repository with Git LFS enabled. Further details are provided in the [Part 3 README](part3_machine_learning/README.md).

| Monitoring case | MAE | Decision |
|---|---:|---|
| Reference | 263.53 | Baseline |
| Normal period | 184.28 | PASS |
| Simulated error drift | 617.57 | ALERT |

The threshold is 395.30 vehicles/hour. This is simulated prediction-error monitoring, not live production monitoring. Task 4's retrospective runs document previous experiments rather than claiming that training originally occurred inside MLflow.

### End-to-end integration

The Part 3 integration exercise connects the shared hourly data, Task 5 historical travel-window recommendations, saved RF v1 predictions (24 features), RF-specific Tree SHAP and Task 6 MLflow versioning and monitoring evidence. RF v1 independently assesses the recommended hours rather than selecting them. The Task 3 LSTM provides complementary next-hour forecasting, not an input to the RF recommendation assessment. No model retraining was performed during integration.

The Task 5 recommendation system notebook is available in the dedicated [recommendation system notebook](part3_machine_learning/recommendation_system/Part3_Task5_Traffic_Recommendation_System.ipynb).


| Scenario | Preferred | Recommended | Historical reduction | RF predicted reduction |
|---|---|---|---:|---:|
| Weekday Clear | 08:00 | 19:00 | 38.69% | 43.95% |
| Weekday Clouds | 08:00 | 19:00 | 39.27% | 42.60% |
| Weekday Rain | 08:00 | 19:00 | 41.78% | 41.12% |
| Weekend Clear | 08:00 | 07:00 | 32.23% | 7.04% |
| Weekend Clouds | 08:00 | 07:00 | 31.29% | 33.11% |


All five scenarios passed and RF predictions supported the historical recommendation. These are comparisons of traffic volumes, not observed journey-time savings. The final integration audit recorded **9/9 PASS**, with supporting evidence provided in the integration folder.

See the dedicated [Part 3 Integration README](part3_machine_learning/README_Part3_Integration.md) and its six supporting CSV/JSON evidence files in `part3_machine_learning/integration/`. The corrected RF SHAP evidence explains RF v1, separately from the original Task 3 comparator explanation.

## 9. Logging and reproducibility

Part 2 uses named module loggers (`logging.getLogger(__name__)`) and structured console/file logging. Entry-point configuration should provide timestamp, severity, module and message. Internal status reporting uses logging; `print()` is reserved for direct CLI user output.

| Level | Purpose |
|---|---|
| DEBUG | Diagnostic details, scaling limits and thresholds |
| INFO | Normal milestones, commands, arguments and saved outputs |
| WARNING | Recoverable data anomalies and monitoring alerts |
| ERROR | Invalid inputs or failures preventing normal processing |

Part 2 log locations (relative to repository root):

- `part2_python/logs/pipeline.log`
- `part2_python/logs/feature_engineering.log`
- `part2_python/logs/feature_engineering_debug.log` (when run with `--debug` and corresponding log path)
- `part2_python/logs/visualisation.log`
- `part2_python/logs/cli_app.log`

Part 3 notebooks retain executed outputs; the integration archive contains consolidated evidence, scenario results, corrected SHAP, MLflow provenance and audit JSON. The final script-level logging audit remains part of repository verification.

### Reproduce or review the results

1. Review Part 1 SQL and Power BI artifacts and insight reports.
2. Run the Part 2 commands above or use the validated processed CSVs.
3. Open the Part 3 notebooks in Google Colab in task order. Follow their dependency installation and input instructions. Typical dependencies include scikit-learn, TensorFlow/Keras, SHAP, MLflow, FastAPI and joblib in addition to Part 2 packages. Exact consolidated dependency pins are not yet verified.
4. Restore the Task 6 archive with both the MLflow SQLite database and its artifact directories. Adjust temporary Colab paths as needed; use only trusted saved model files. Review the FastAPI mock and monitoring evidence.
5. Review the [Part 3 Integration README](part3_machine_learning/README_Part3_Integration.md) and its linked evidence files, including the five scenario results and 9/9 audit.
6. Review the Task 7 bias and fairness report and final capstone report.


The six exported integration evidence files support inspection of the recorded results without retraining; they do not provide a standalone executable reproduction of the integration exercise. Part 1 and Part 2 findings support the temporal and weather features in Part 3; the integrated RF-specific SHAP analysis provides model-specific evidence of the role of hour-related features. Final repository-relative paths, consolidated environment pins and remote artifact access must be confirmed after check-in; execution from that final layout is not claimed as independently tested here.

## 10. Assumptions, limitations and responsible AI

- **Coverage:** Single historical corridor, incomplete calendar coverage and missing periods limit generalisation.
- **Congestion:** Traffic-volume thresholds are proxies for relative demand, not verified speed or travel delay.
- **Accident labels:** No real accident outcomes; proxy definition and potential target-definition leakage limit classification interpretation.
- **Forecasting:** Historical features and continuous sequence availability constrain model comparisons and prospective use.
- **Fairness:** Aggregate metrics may conceal uneven errors in sparse weather, holiday and time-of-day groups; subgroup testing is recommended before operational use.
- **Explainability:** SHAP is model-specific and does not establish causation.
- **Recommendations:** Timing advice on one corridor, not alternative routes or guaranteed travel-time savings.
- **Deployment:** FastAPI and drift monitoring are simulations; human oversight, validation, escalation and fallback are necessary before real-world deployment.
- **Sustainability:** Balance model complexity, training/inference cost and retraining frequency; no measured carbon reduction is claimed.


## 11. Project completion summary

The capstone integrates data analytics, Python-based data engineering, machine learning, deep learning, explainable AI, travel-window recommendations and simulated MLOps into a coherent mobility decision-support solution.

The project is supported by source code, notebooks, processed datasets, analytical reports, visualizations, saved model artifacts, MLflow records and integration validation evidence.

The end-to-end integration successfully demonstrated five recommendation scenarios and passed all nine integration audit checks. The solution remains an academic prototype, with its assumptions, limitations and responsible AI considerations documented throughout the repository.Its outputs support informed decision-making within the stated historical-data limitations.


### GitHub Repository and version control

| Item | Status |
|---|---|
| Repository | [smart-city-traffic-capstone](https://github.com/malinimajumdar/smart-city-traffic-capstone) |
| Repository visibility | Public |
| Default branch | `main` |
| Commit history | Incremental, descriptively named commits|
| Repository organization | All three parts and final documentation maintained in one repository |
