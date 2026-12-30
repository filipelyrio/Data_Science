"""Fetch the CC0 California Housing Prices snapshot used in the regression study."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

URL = "https://www.kaggle.com/api/v1/datasets/download/camnugent/california-housing-prices"
SHA = "8a3727f4cf54ac1a327f69b1d5b4db54c5834ea81c6e4efc0d163300022a685e"


def main() -> None:
    target = Path(__file__).resolve().parents[1] / "data" / "housing.csv"
    target.parent.mkdir(exist_ok=True)
    if target.exists():
        data = target.read_bytes()
    else:
        with urlopen(URL, timeout=90) as response, ZipFile(BytesIO(response.read())) as archive:
            data = archive.read("housing.csv")
    if sha256(data).hexdigest() != SHA:
        raise ValueError("Unexpected housing.csv checksum. No file was overwritten.")
    if not target.exists():
        target.write_bytes(data)
    print("Verified housing.csv", SHA)


if __name__ == "__main__":
    main()
