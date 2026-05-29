import kagglehub
import shutil
from pathlib import Path

# Download dataset
download_path = kagglehub.dataset_download(
    "gonzalopezgil/spotify-charts-daily-updated"
)

print("Downloaded to:", download_path)

data_dir = Path("data")
data_dir.mkdir(exist_ok=True)

source_path = Path(download_path)

for item in source_path.iterdir():
    destination = data_dir / item.name

    if item.is_file():
        shutil.copy2(item, destination)
    elif item.is_dir():
        shutil.copytree(item, destination, dirs_exist_ok=True)

print("Dataset copied to ./data")