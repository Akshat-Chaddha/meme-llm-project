from src.meme_pipeline import create_meme

headline = input("Enter headline: ")
result = create_meme(headline)

print("Meme saved at:", result)