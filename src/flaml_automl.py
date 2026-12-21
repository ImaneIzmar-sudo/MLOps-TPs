import pandas as pd
import mlflow
import mlflow.sklearn
from flaml import AutoML
from sklearn.model_selection import train_test_split
from sklearn.metrics import f1_score

df = pd.read_csv("data/transactions.csv")
X = df.drop(columns="fraude")
y = df["fraude"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

automl = AutoML()

automl.fit(
    X_train=X_train,
    y_train=y_train,
    task="classification",
    metric="f1",
    time_budget=60,
    estimator_list=["lgbm", "rf", "extra_tree"],
    seed=42,
    n_jobs=2
)

pred = automl.predict(X_test)
f1 = f1_score(y_test, pred)

print("Meilleur modele FLAML :", automl.best_estimator)
print("F1 FLAML :", round(f1, 4))

mlflow.set_tracking_uri("http://127.0.0.1:5000")
mlflow.set_experiment("tp6-automl-deploiement")

with mlflow.start_run(run_name="flaml-automl"):
    mlflow.log_param("outil", "flaml")
    mlflow.log_param("modele", automl.best_estimator)
    mlflow.log_metric("f1", f1)
    mlflow.sklearn.log_model(
        automl.model.estimator,
        name="model", skops_trusted_types=["collections.OrderedDict", "lightgbm.basic.Booster", "lightgbm.sklearn.LGBMClassifier"],
        input_example=X_test.head(3),
        registered_model_name="fraude-flaml"
    )

print("FLAML : SUCCESS")

