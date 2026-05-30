from datasets import load_dataset

# Load dataset
dataset = load_dataset("maharshipandya/spotify-tracks-dataset")

# Convert to DataFrame
df = dataset["train"].to_pandas()

# Save as CSV
output_path = "data/spotify_tracks.csv"
df.to_csv(output_path, index=False)

print(f"Saved dataset to {output_path}")
print(df.head())