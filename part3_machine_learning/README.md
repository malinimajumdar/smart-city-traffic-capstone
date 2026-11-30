# Smart City Traffic Intelligence — Part 3: Machine Learning and AI

**NUS AI / Machine Learning / Data Science Capstone**  
**Status:** Tasks 1–6 and Part 3 integration documented; integration audit passed 9/9 checks. Task 7 final PDF, full capstone report, repository paths and fresh-runtime reproducibility remain to be verified before submission.

## 1. Project overview

Part 3 extends the capstone's earlier SQL, statistical, dashboard and Python work into traffic intelligence using supervised learning, unsupervised pattern discovery, deep learning, explainability, experiment tracking, historical travel-time recommendations and an MLOps deployment simulation.

The project uses the **Metro Interstate Traffic Volume** dataset and a shared, cleaned, hourly dataset prepared in Part 2. The goal is to analyse and estimate traffic volume, identify recurring conditions, and demonstrate responsible, reproducible decision support. **This is an academic historical-data prototype, not a live traffic-management or accident-prediction service.**

## 2. Accident-data and proxy-label disclosure — essential

**No real accident dataset was sourced or used.** The supervised classification task uses a **documented, weather-related proxy high-risk label** constructed from traffic and weather conditions. The labels are not verified crash events, and classifier outputs **must not** be interpreted as observed accident outcomes, validated accident probabilities or evidence of actual crash risk. The original proxy-label methodology is documented in the Task 1 notebook and report.

For the Task 1 classification proxy, congestion quartile thresholds were calculated on the complete cleaned dataset before the chronological train/test split. Consequently, the 2018 test-period distribution can influence the target definition: this is a **potential test-set information-leakage limitation**. It does not mean test observations were used to fit the classification models. Future prospective evaluation should calculate thresholds from training data only and hold them fixed for later periods. This limitation is also discussed in the bias and fairness report.

## 3. Shared data foundation

- Canonical Part 2 output: `part2_python/data/processed/traffic_clean.csv` (repository-root-relative).
- Validated cleaned observations: **40,575 unique hourly records**, with **11 columns** in the dataset used by Part 3.
- Task 1 and Task 5 chronological split: **34,042 training records** through December 2017 and **6,533 test records** from January–September 2018.
- Original source contains duplicate timestamps, incomplete calendar coverage, sensor anomalies and holiday-flag issues addressed in Part 2. Some missing historical periods remain missing rather than being fabricated.
- Definitions of congestion differ across tasks; Part 1 fixed thresholds, Part 2 quartile-based categories, and Task 5 training-only quartiles must **not** be treated as interchangeable.
- The LSTM task uses only valid continuous 24-hour histories, and therefore evaluates on **6,223** test sequences rather than all 6,533 Task 1 test rows.

## 4. Part 3 task guide

| Task | Scope | Key recorded outcomes | Evidence to include |
|---|---|---|---|
| **1 — Supervised ML** | Logistic Regression and Random Forest classification; Linear Regression and Random Forest traffic-volume regression | RF classifier F1 **0.9340**; RF regressor MAE **223.90**, RMSE **381.40**, R² **0.9627** | Final notebook, figures, evaluation report; saved models if available |
| **2 — Unsupervised ML** | K-means clustering and Apriori association rules | **4 clusters**, silhouette **0.4786**; **216** frequent itemsets and **383** rules, including **84** positive congestion rules | Notebook, cluster visualisations, rule tables |
| **3 — Deep Learning and XAI** | 24-hour LSTM next-hour forecasting; SHAP applied to a gradient-boosted comparator | LSTM MAE **221.71** on 6,223 sequences; comparator MAE **167.57** on matched sequences | Notebook, forecast plots, SHAP plots and model explanation |
| **4 — Advanced AI / MLflow** | Retrospective tracking of completed model experiments | **6** documented runs across **3** experiments | Notebook, tracking database, accompanying artifact files |
| **5 — Recommendation** | Historical lower-traffic one-hour window recommendations | Weekday/weekend and weather-aware rankings; 5 functional scenarios tested | Notebook, function, evaluation results and example outputs |
| **6 — MLOps simulation** | Model versioning, FastAPI inference mock, monitoring and PASS/ALERT simulation | RF v1 MAE **223.9011**; v2 MAE **227.0325**; 6/6 API tests passed; 20 integration checks passed within Task 6 | Notebook, model binaries and metadata, FastAPI files, MLflow evidence, monitoring logs and tests |
| **7 — Responsible and Sustainable AI** | Sampling bias, uneven error risks, proxy labels, oversight and resource trade-offs | Written evaluation; no quantitative subgroup fairness audit claimed | Standalone bias and fairness report — **final PDF inclusion to verify** |

**Interpretation warning:** Task 1 regression and Task 3 sequence-forecasting results use different features and test populations; they are **not** a strictly comparable common-test-set ranking. In the original Task 3 notebook, SHAP explains the **gradient-boosted comparator**, not the LSTM. The **Part 3 integration exercise** additionally computes Tree SHAP for the saved Task 6 **RF v1** regressor, with supporting evidence provided in the integration folder. These are distinct, correctly attributed explanations. 


## 5. Recommendation-system scope

Task 5 uses historical, training-period traffic averages, weather conditions, eligible travel hours and minimum sample-count rules to recommend **travel timing on one monitored corridor**, not alternative routes. Sparse weather categories trigger a documented fallback. Reported percentage differences compare historical traffic-volume averages; they do **not** establish actual journey-time savings or causal effects.

The original recommendation function is
`recommend_travel_window()`, implemented in the [Task 5 Traffic Recommendation System notebook](recommendation_system/Part3_Task5_Traffic_Recommendation_System.ipynb).
A supplementary [Route Recommendation Analysis](recommendation_system/Route_Recommendation_Analysis.pdf) summarises the recommendation methodology, scenario evaluation, validation results and key findings.

In the integration demonstration, historical Task 5 logic selects the travel hour; RF v1 independently predicts traffic for preferred and recommended hours and checks whether the model supports the historical recommendation. **RF v1 does not select or optimise the recommendation.**

## 6. MLOps and deployment-simulation scope

Task 4 records six historical experiment results in MLflow; those runs are **retrospective documentation**, not evidence that original training took place inside MLflow. Task 6 separately demonstrates two saved Random Forest regressor versions, model comparison, a FastAPI TestClient inference mock, and simulated error monitoring. RF **v1** was retained as the candidate in that simulation. These activities **do not represent a live production deployment**.

For reproducibility, preserve both MLflow tracking metadata **and** associated artifacts. The SQLite database alone may not preserve separately stored artifacts; temporary Colab paths may require adjustment after moving files.The saved model files are retained in the `models/` directory for deployment and inference, with corresponding copies in the MLflow artifact directories to preserve experiment traceability and model-version provenance.

**Large Model File Access (Git LFS)**

The trained Random Forest v1 and v2 models, including their corresponding MLflow model artifacts, are stored using Git Large File Storage (Git LFS). Although GitHub does not provide an inline preview of these binary files, they can be downloaded individually using the **View raw** option or retrieved by cloning the repository with Git LFS enabled. The saved models can be loaded for inference without retraining.


### 6.1 FastAPI Mock – Sample Request and Response
Sample API request
{
  "date_time": "2018-01-01T00:00:00",
  "temp": 249.36,
  "rain_1h": 0.0,
  "snow_1h": 0.0,
  "clouds_all": 1.0,
  "weather_main": "Clear",
  "is_holiday": true
}
Sample API response
{
  "predicted_traffic_volume": 890.69,
  "unit": "vehicles per hour",
  "model_version": "v1",
  "status": "PASS"
}

API validation results
Test	Result
Health endpoint	PASS – HTTP 200
Valid traffic prediction	PASS – HTTP 200
API versus model prediction consistency	PASS
Missing required field	PASS – HTTP 422
Unsupported weather category	PASS – HTTP 422
Invalid temperature	PASS – HTTP 422


## 7. Part 3 integration — completed and audited


**Rubric goal (3 marks):** demonstrate how machine learning, deep learning, explainability, recommendation and MLOps form a coherent end-to-end AI solution.

The completed local integration exercise connects Task 5 historical travel-window selection to independent predictions from the saved Task 6 RF v1 model, Tree SHAP explanations of that same model, and verified MLflow provenance and simulated monitoring controls. Task 3 LSTM provides complementary sequential forecasting rather than a runtime dependency of the RF-based workflow. No model retraining was required.

**Recorded outcomes:** all five recommendation scenarios were supported by RF predictions, and all nine integration audit checks passed. The reductions represent traffic volume, not observed journey-time savings. The deployment and monitoring remain simulations.

See the dedicated [Integration README](README_Part3_Integration.md) for the architecture, functional relationships, five-scenario comparison, explainability and operational controls. The following six exported evidence files support the recorded results:

- [Scenario results](integration/part3_integration_scenario_results.csv)
- [Corrected RF v1 SHAP contributions](integration/part3_rf_v1_shap_contributions_corrected.csv)
- [MLflow model provenance](integration/mlops_integration_evidence/rf_v1_v2_mlflow_provenance.csv)
- [Monitoring decisions](integration/mlops_integration_evidence/rf_v1_monitoring_verified.csv)
- [Integration audit](integration/part3_integration_audit.json)
- [Consolidated integration evidence](integration/part3_consolidated_integration_evidence.json)

**Submission and reproducibility boundary:** the dedicated README and five evidence files constitute the integration submission. The additional integration notebook and original archive are retained locally, not required submission dependencies. The exported evidence supports inspection of recorded results but does not independently reproduce the full integration exercise. The original task-level notebooks and essential artifacts remain part of the submission.


## 8. Proposed repository organization

The following is a **target layout**, not a verified listing of files already committed:

```

├── part3_machine_learning/
│   ├── README.md                     #Part 3 Readme file
│   ├── README_Part3_Integration.md   #Dedicated integration assessment
│   ├── Responsible_AI_report.pdf
|   ├── Part 3 Analysis Insights and methodology.pdf
│   ├── notebooks/
│   │   ├── Part3_Task1_Supervised_ML.ipynb
│   │   ├── Part3_Task2_Unsupervised_ML.ipynb
│   │   ├── Part3_Task3_Deep_Learning.ipynb
│   │   ├── Part3_Task4_MLflow_Experiment_Tracking.ipynb
│   │   └── Part3_Task6_MLOps_Deployment.ipynb
│   ├── recommendation_system/
│   │   └── Part3_Task5_Traffic_Recommendation_System.ipynb
│   │   └── Route_Recommendation_Analysis.pdf
│   ├── models/
│   │   ├── random_forest_v1.joblib
│   │   ├── random_forest_v1_metadata.json
│   │   ├── random_forest_v2.joblib
│   │   └── random_forest_v2_metadata.json
│   ├── mlflow/
│   │   ├── mlflow.db
│   │   ├── mlflow_task6.db
│   │   ├── mlflow_artifacts_backup.zip
│   │   ├── historical_artifacts/
│   │   └── task6_artifacts/
│   ├── deployment/
│   │   └── app.py
│   ├── monitoring/
│   │   ├── monitoring_alert_dashboard.png
│   │   ├── monitoring_config.json
│   │   └── prediction_drift_results.csv
│   ├── evidence/
│   │   ├── task6_evidence_validation.csv
│   │   └── task6_evidence_validation.json
│   └── integration/                             # Five exported integration evidence files
│       ├── part3_consolidated_integration_evidence.json
│       ├── part3_integration_audit.json
│       ├── part3_integration_scenario_results.csv
│       ├── part3_rf_v1_shap_contributions_corrected.csv
│       └── mlops_integration_evidence/
│           ├── rf_v1_monitoring_verified.csv
│           └── rf_v1_v2_mlflow_provenance.csv
└── reports/
    └── Final_Capstone_Report.pdf


```

## 9. Installation and execution — verified workflow, final commands pending


**Environment:** Google Colab / Python. The completed tasks used packages including pandas, NumPy, scikit-learn, Matplotlib, TensorFlow/Keras, SHAP, MLflow and FastAPI; other packages may be required by specific notebooks. **Exact pinned versions and a tested installation command are not yet established for the consolidated Part 3 repository.**

**Reproduction sequence:**

1. Obtain the original Metro Interstate Traffic Volume CSV and run the documented Part 2 cleaning pipeline to generate `part2_python/data/processed/traffic_clean.csv`, or use the verified cleaned artifact.
2. Open each final Part 3 task notebook in numerical order and adapt paths to the repository or mounted Google Drive location.
3. For Task 4, restore the MLflow tracking database **together with** its associated artifact directory.
4. For Task 6, restore the saved model binaries, metadata and deployment simulation files before running the API and monitoring tests.
5. Review [README_Integration.md](README_Integration.md) and its five linked CSV/JSON evidence files to inspect the recorded cross-task integration outcomes. No additional integration notebook execution is required for this submission.

**Verification boundary:** **Verification boundary:** Task-level reproduction depends on the original notebooks and extracted MLOps artifacts provided in the repository. The dedicated Integration README and six exported evidence files support inspection of the recorded integration results. The additional integration notebook and original ZIP archive are retained locally.


## 10. Logging and reproducibility requirements

All standalone Python modules should use `logging.getLogger(__name__)` rather than `print()` for internal status reporting. Use INFO for routine milestones, WARNING for recoverable anomalies and alerts, and ERROR for failures. `print()` is reserved for direct CLI output intended for end users. This is a **requirement to audit** across the final submitted scripts, not a claim that every file has already passed the audit.

Include appropriate run logs, model metadata, fixed seeds where applicable, train/test split definitions and test evidence. Do not commit sensitive secrets or temporary caches.

## 11. Responsible AI, limitations and sustainability

- **Representativeness:** A single traffic-monitoring context and incomplete time coverage limit transferability to other locations, seasons and traffic systems.
- **Uneven errors:** Aggregate performance may conceal poorer performance during severe weather, holidays, peak/off-peak periods and sparse categories; subgroup testing is recommended before operational use.
- **Proxy labels:** The classification target is not real accident ground truth; full-dataset quartile calculation introduces a potential target-definition leakage limitation.
- **Explainability:** SHAP is model-specific and observational, not causal evidence.
- **Human oversight:** Require documented validation, monitoring thresholds, approval and fallback procedures before any real-world decision-making.
- **Sustainability:** Consider training/inference cost, model complexity, retraining frequency and resource-efficient baselines; no measured carbon-footprint reduction is claimed.

See the standalone [Responsible AI Report](Responsible_AI_report.pdf) for the detailed assessment of bias, fairness, sustainability and responsible AI considerations.


*This README distinguishes validated integration results from outstanding repository and submission verification.*
