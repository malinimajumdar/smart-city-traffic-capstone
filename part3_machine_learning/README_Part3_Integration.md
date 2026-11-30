# Part 3 Integration and AI Solution

**Smart City Traffic Intelligence — NUS AI, Machine Learning and Data Science Capstone**

## 1. Integration objective

Part 3 integrates predictive modelling, deep learning, explainability, travel-window recommendations and MLOps into a credible mobility decision-support prototype. Rather than treating the individual tasks as isolated exercises, the integration connects the historical recommendation engine to independent model predictions, model-specific explanations and operational controls. All components build on the validated Part 2 dataset of 40,575 unique hourly observations.

## 2. Integrated solution architecture

```mermaid
flowchart TD
    A[Part 2: Validated hourly dataset] --> B[Task 5: Historical travel-window selection]
    A --> C[Tasks 1 and 6: Saved RF v1 prediction]
    A --> D[Task 3: LSTM sequential forecasting]
    B --> E[Compare preferred and recommended hours]
    C --> E
    C --> F[Tree SHAP on RF v1]
    E --> F
    E --> H[Explainable mobility decision support]
    F --> H
    G[Tasks 4 and 6: MLflow, FastAPI mock and monitoring] --> H
    C --> G
    D -. Complementary forecasting capability .-> H
    I[Task 7: Responsible AI and human oversight] -. Governance context .-> H
```

Solid arrows show functional or model-evidence relationships; dotted arrows indicate complementary capabilities and governance context, not executable dependencies.

## 3. How the components work together

The following workflow was executed and validated locally using the existing Task 3, Task 5 and Task 6 artefacts, without model retraining. The recorded results and supporting evidence are presented here as the integration assessment:

1. **Recommend:** Reuse Task 5 historical training-period averages by day type and weather to select a lower-traffic travel window, with sample-count fallback for sparse conditions.
2. **Predict and compare:** Restore the saved Task 6 Random Forest v1 model with its original 24 predictors. Independently estimate traffic at the preferred and recommended hours to assess whether the model supports the historical recommendation.
3. **Explain:** Apply Tree SHAP to the same RF v1 model to explain the prediction difference. This connects explainability directly to the model supporting the recommendation, rather than relying on an unrelated explanation.
4. **Govern:** Verify MLflow model-version provenance, recorded performance and simulated monitoring decisions. The existing Task 6 FastAPI tests demonstrate an inference interface for the selected model. Monitoring provides a basis for escalation when prediction errors deteriorate.

**Deep learning:** The evaluated 24-hour LSTM complements conventional ML by demonstrating next-hour forecasting from continuous traffic histories. It is a forecasting alternative within the overall solution, not a runtime dependency of the RF-based recommendation validation. Its evaluation population differs from the Task 1 regression test set; no direct model ranking is claimed. The original Task 3 SHAP explains the gradient-boosted comparator, whereas integration Tree SHAP explains RF v1.

## 4. Demonstrated integration outcomes

| Scenario | Preferred → recommended | Historical reduction | RF predicted reduction |
|---|---|---:|---:|
| Weekday Clear | 08:00 → 19:00 | 38.69% | 43.95% |
| Weekday Clouds | 08:00 → 19:00 | 39.27% | 42.60% |
| Weekday Rain | 08:00 → 19:00 | 41.78% | 41.12% |
| Weekend Clear | 08:00 → 07:00 | 32.23% | 7.04% |
| Weekend Clouds | 08:00 → 07:00 | 31.29% | 33.11% |

**5/5 scenarios:** RF predictions support the direction of every historical recommendation. The Weekend Clear difference illustrates why independent predictive assessment is useful: the estimated benefit may differ materially from historical averages. RF evaluates the recommendation; it does not select the travel hour. Reductions refer to traffic volume, not observed journey-time savings.

**Explainability:** In a separate corrected weekday example, RF v1 predicts 5,734.93 vehicles/hour at 08:00 versus 3,226.44 at 19:00. Tree SHAP identifies `hour_cos` as a major contributor to the contrast, connecting the travel-timing recommendation to interpretable model behaviour.

**Operational controls:** MLflow links the selected RF v1 to its recorded version and performance. The existing monitoring evidence distinguishes normal performance (MAE 184.28, PASS) from simulated deterioration (MAE 617.57, ALERT), using a threshold of 395.30 vehicles/hour. The FastAPI mock passed 6/6 tests in Task 6. Integration verifies existing evidence rather than claiming a new API test run or live deployment.

**9/9 integration audit checks passed:** model identity, model performance, prediction–recommendation integration, five scenario records, all scenarios supported, SHAP attribution, two model-version runs, monitoring decision coverage and threshold logic.

## 5. Evidence, reproducibility and conclusion

The following six evidence files are provided for review alongside this README. They preserve the recorded outputs of the completed local integration exercise.

| Evidence | Integration claim supported |
|---|---|
| [Scenario results](integration/part3_integration_scenario_results.csv) | Five prediction–recommendation comparisons |
| [Corrected RF SHAP contributions](integration/part3_rf_v1_shap_contributions_corrected.csv) | Authoritative RF-specific explanation |
| [MLflow model provenance](integration/mlops_integration_evidence/rf_v1_v2_mlflow_provenance.csv) | Model identity, version and recorded performance |
| [Monitoring decisions](integration/mlops_integration_evidence/rf_v1_monitoring_verified.csv) | Normal and simulated deterioration decisions |
| [Integration audit](integration/part3_integration_audit.json) | Nine successful integration checks |
| [Consolidated integration evidence](integration/part3_consolidated_integration_evidence.json) | Consolidated record of integration outcomes |

Refer to the [main Part 3 README](README.md) for individual task methodologies, source notebooks, model artefacts and task-level reproduction instructions. This document and the exported evidence constitute the integration submission. The additional integration notebook is retained locally and is not a submitted executable dependency. The evidence supports review of the recorded results but does not independently reproduce the full integration exercise.

The integration demonstrates a coherent decision-support prototype: historical analysis identifies favourable travel windows, ML independently assesses them, explainability clarifies the predictive evidence, and MLOps supports traceability and operational oversight. Deep learning provides complementary sequential forecasting. The solution remains subject to historical single-corridor coverage, proxy-label limitations, non-causal explanations and simulated deployment; prospective validation and human oversight are necessary before operational use.
