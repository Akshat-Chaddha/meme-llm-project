import pandas as pd

def prepare():
    df = pd.read_csv("data/memotion/memes_data.csv")

    # Select useful columns
    df = df[['text_corrected', 'text_ocr']]

    # Remove empty rows
    df = df.dropna()

    # Rename columns
    df.columns = ['input', 'output']

    # Save cleaned version
    df.to_csv("data/memotion/cleaned_data.csv", index=False)

    print("Dataset cleaned and saved!")

if __name__ == "__main__":
    prepare()