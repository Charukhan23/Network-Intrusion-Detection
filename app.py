import streamlit as st
import pandas as pd
import joblib

st.title("Network Intrusion Detection System")
st.write("Upload a CSV file to detect Normal and Attack traffic.")

model = joblib.load("model.pkl")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Uploaded Data")
    st.dataframe(df.head())

    data = df.copy()

    for col in ["id", "attack_cat"]:
        if col in data.columns:
            data = data.drop(columns=[col])

    y_true = None
    if "label" in data.columns:
        y_true = data["label"]
        data = data.drop(columns=["label"])

    for col in data.select_dtypes(include=["object"]).columns:
        data[col] = data[col].astype("category").cat.codes

    if hasattr(model, "feature_names_in_"):
        for col in model.feature_names_in_:
            if col not in data.columns:
                data[col] = 0
        data = data[model.feature_names_in_]

    prediction = model.predict(data)
    result = df.copy()
    result["Prediction"] = ["Attack" if p == 1 else "Normal" for p in prediction]

    st.success("Prediction completed!")
    st.write("Normal:", int((prediction == 0).sum()))
    st.write("Attack:", int((prediction == 1).sum()))

    if y_true is not None:
        st.write("Correct:", int((prediction == y_true).sum()))
        st.write("False Alarm:", int(((prediction == 1) & (y_true == 0)).sum()))
        st.write("Missed Attack:", int(((prediction == 0) & (y_true == 1)).sum()))

    st.dataframe(result)
