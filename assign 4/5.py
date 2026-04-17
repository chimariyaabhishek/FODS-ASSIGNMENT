import pandas as pd
import matplotlib.pyplot as plt

# Read data
df = pd.read_csv("health_data.csv")

# Add BMI and Health Status
df['BMI'] = df['Weight'] / (df['Height'] ** 2)   # Note: Height should be in meters
def health_status(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi <= 24.9:
        return "Healthy range"
    elif bmi <= 29.9:
        return "Overweight risk"
    elif bmi <= 34.9:
        return "High risk of diabetes/heart disease"
    else:
        return "Critical health condition"

df['Health_Status'] = df['BMI'].apply(health_status)

print(df)

# Plots
plt.figure(figsize=(15, 10))

plt.subplot(2, 3, 1)
plt.scatter(df['Height'], df['Weight'])
plt.title('Weight vs Height')
plt.xlabel('Height')
plt.ylabel('Weight')

plt.subplot(2, 3, 2)
plt.scatter(df['Age'], df['Weight'])
plt.title('Age vs Weight')

plt.subplot(2, 3, 3)
plt.scatter(df['Height'], df['Age'])
plt.title('Height vs Age')

plt.subplot(2, 3, 4)
plt.scatter(df['Gender'], df['Height'])
plt.title('Gender vs Height')

plt.subplot(2, 3, 5)
plt.scatter(df['Gender'], df['Weight'])
plt.title('Gender vs Weight')

plt.tight_layout()
plt.show()