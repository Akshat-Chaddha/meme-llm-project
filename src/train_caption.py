from transformers import T5Tokenizer, T5ForConditionalGeneration, Trainer, TrainingArguments
from datasets import Dataset
import pandas as pd
import torch

device = "cuda" if torch.cuda.is_available() else "cpu"

def load_data():
    import pandas as pd

    df = pd.read_csv("data/memotion/memes_data.csv")

    # Use correct columns
    df = df[['text_corrected', 'text_ocr']]

    # Rename for training
    df.columns = ['input', 'output']

    # Remove empty rows
    df = df.dropna()

    # Remove very short/weak samples (improves quality)
    df = df[df['output'].str.len() > 5]

    print("Dataset size:", len(df))

    return df

def train():
    df = load_data()
    dataset = Dataset.from_pandas(df)

    tokenizer = T5Tokenizer.from_pretrained("t5-small")
    model = T5ForConditionalGeneration.from_pretrained("t5-small")

    def preprocess(example):
        inputs = ["convert to funny meme caption: " + text for text in example['input']]

        model_inputs = tokenizer(
            inputs,
            max_length=128,
            truncation=True,
            padding="max_length"
        )

        labels = tokenizer(
            example['output'],
            max_length=128,
            truncation=True,
            padding="max_length"
        )

        model_inputs["labels"] = labels["input_ids"]

        return model_inputs

    dataset = dataset.map(preprocess, batched=True)
    dataset = dataset.remove_columns(['input', 'output'])

    training_args = TrainingArguments(
        output_dir="./models/caption_model",
        per_device_train_batch_size=4,
        gradient_accumulation_steps=2,
        num_train_epochs=5,
        learning_rate=3e-5,
        fp16=True,
        logging_steps=50,
        save_steps=200,
        save_total_limit=2
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=dataset
    )

    trainer.train()

    model.save_pretrained("./models/caption_model")
    tokenizer.save_pretrained("./models/caption_model")

if __name__ == "__main__":
    train()