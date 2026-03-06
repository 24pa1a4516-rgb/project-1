import streamlit as st
import pandas as pd

# Load dataset
data = pd.read_csv("cleaned_eamcet_2024 (4).csv")

# FUNCTION
def predict_top_colleges(rank, category, gender, top_n=5):

    column = f"{category}_{gender}"

    # remove rows where cutoff is missing
    filtered = data.dropna(subset=[column])

    # select colleges where cutoff rank >= student rank
    filtered = filtered[filtered[column] >= rank]

    # sort by cutoff rank (best colleges first)
    filtered = filtered.sort_values(by=column)

    results = []

    for _, row in filtered.head(top_n).iterrows():

        cutoff = int(row[column])

        if rank <= cutoff * 0.7:
            chance = "DREAM"
        elif rank <= cutoff:
            chance = "MODERATE"
        else:
            chance = "SAFE"

        results.append({
            "college": row["NAME OF THE INSTITUTION"],
            "branch": row["branch_code"],
            "cutoff": cutoff,
            "chance": chance
        })

    return results


# STREAMLIT UI
st.title("🎓 EAMCET College Predictor")

rank = st.number_input("Enter your Rank", min_value=1)

category = st.selectbox("Select Category", ["OC","SC","ST","BCA","BCB","BCC","BCD","BCE"])

gender = st.selectbox("Select Gender", ["BOYS","GIRLS"])

top_n = st.slider("Number of colleges",1,100,5)


if st.button("Predict Colleges"):

    results = predict_top_colleges(rank, category, gender, top_n)

    st.write(results)