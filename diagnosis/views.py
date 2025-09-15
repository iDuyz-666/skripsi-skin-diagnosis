import os
import joblib
import pandas as pd
from django.shortcuts import render
from django.conf import settings

from .forms import DiagnosisForm
from .models import Disease, Diagnosis, Symptom
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report
)

FEATURE_NAMES = [
    "gatal_malam",
    "ruam",
    "bintik_merah",
    "garis_tipis",
    "kulit_bersisik",
    "infeksi_garukan",
    "lokasi_sela_jari",
    "penularan_keluarga"
]

MODEL_PATH = os.path.join(settings.BASE_DIR, "naive_bayes_model.pkl")
CSV_PATH = os.path.join(settings.BASE_DIR, "data_skabies.csv")

try:
    model = joblib.load(MODEL_PATH)
    model_load_error = None
except Exception as e:
    model = None
    model_load_error = str(e)


def diagnose(request):
    result = None
    error = None
    selected_symptom_ids = []
    user_name = ""

    form = DiagnosisForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user_name = form.cleaned_data["user_name"]
        symptoms = form.cleaned_data["symptoms"]

        selected_codes = [s.code for s in symptoms]
        input_vector = [1 if code in selected_codes else 0 for code in FEATURE_NAMES]
        df_input = pd.DataFrame([input_vector], columns=FEATURE_NAMES)

        if model is None:
            error = f"Model belum ter-load: {model_load_error}. Jalankan `python train_model.py` dulu."
        else:
            try:
                prediction = model.predict(df_input)[0]
                result = Disease.objects.filter(name=prediction).first()
                if result is None:
                    error = f"Model memprediksi '{prediction}', tapi Disease belum ada di DB."
                else:
                    diag = Diagnosis.objects.create(user_name=user_name, result=result)
                    diag.symptoms.set(symptoms)
                    diag.save()

                    form = DiagnosisForm()
                    selected_symptom_ids = []

            except Exception as e:
                error = str(e)

    return render(request, "diagnosis/form.html", {
        "form": form,
        "result": result,
        "error": error,
        "selected_symptom_ids": selected_symptom_ids,
        "user_name": user_name
    })


def analysis(request):
    context = {
        "accuracy": 0,
        "precision": 0,
        "recall": 0,
        "f1": 0,
        "error": None,
        "cm": None,
        "cm_labels": None,
        "cm_zipped": None,
        "classification_report": None
    }

    if model is None:
        context["error"] = f"Model belum ter-load: {model_load_error}"
        return render(request, "diagnosis/analysis.html", context)

    if not os.path.exists(CSV_PATH):
        context["error"] = f"File CSV tidak ditemukan: {CSV_PATH}"
        return render(request, "diagnosis/analysis.html", context)

    try:
        df = pd.read_csv(CSV_PATH)
        for feat in FEATURE_NAMES:
            if feat not in df.columns:
                raise ValueError(f"Kolom CSV '{feat}' tidak ditemukan.")

        X = df[FEATURE_NAMES]
        y = df["skabies"]
        y_pred = model.predict(X)

        pos_label = "Skabies" if "Skabies" in y.unique() else y.unique()[0]

        context["accuracy"] = round(accuracy_score(y, y_pred) * 100, 2)
        context["precision"] = round(precision_score(y, y_pred, pos_label=pos_label) * 100, 2)
        context["recall"] = round(recall_score(y, y_pred, pos_label=pos_label) * 100, 2)
        context["f1"] = round(f1_score(y, y_pred, pos_label=pos_label) * 100, 2)

        cm = confusion_matrix(y, y_pred, labels=y.unique())
        cr = classification_report(y, y_pred)
        context["cm"] = cm.tolist()
        context["cm_labels"] = list(y.unique())
        context["cm_zipped"] = list(zip(context["cm_labels"], context["cm"]))
        context["classification_report"] = cr

    except Exception as e:
        context["error"] = str(e)

    return render(request, "diagnosis/analysis.html", context)
