import pandas as pd

df = pd.read_csv("data/raw.csv")

df = df[["text_", "label"]]

df.rename(columns={"text_": "review"}, inplace=True)

df["label"] = df["label"].map({
    "CG": 0,
    "OR": 1
})

df.dropna(inplace=True)

df.to_csv("data/reviews.csv", index=False)

print("✅ Dataset ready!")
