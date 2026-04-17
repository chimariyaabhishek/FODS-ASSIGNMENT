
import pandas as pd
import matplotlib as plt

df = pd.read_csv("../database/health_data.csv")

df["BMI"] = df["Weight_kg"] / (df["Height_cm"] / 100) ** 2

def health_status(bmi) :
    if bmi < 18.5 :
        return "Underweight"
    elif 18.5 <= bmi < 24.9 :
        return "Healthy range"
    elif 25 <= bmi <= 29.9 :
        return "Overweight risk"
    elif 30 <= bmi <= 34.9 :
        return "High risk of diabetes/heart disease"
    elif bmi >= 40 :
        return "Critical High risk"
    else :
        return "Very high risk"

df["Health_status"] = df["BMI"].apply(health_status)

print(df.to_string())