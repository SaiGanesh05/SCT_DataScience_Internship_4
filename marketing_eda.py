import pandas as pd

df = pd.read_csv(r"task 4\marketing_campaign.csv")

print("Dataset Loaded Successfully!")
print(df.head())
print("\nRows and Columns:", df.shape)