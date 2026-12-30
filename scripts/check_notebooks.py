"""Protect the original study sequences against accidental truncation."""
import ast
import base64
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
STUDIES = {
    "california_housing_regression": (80, 19),
    "lisbon_airbnb_analysis": (70, 9),
    "credit_card_fraud_detection": (60, 6),
    "ibovespa_market_analysis": (57, 8),
}


def check(path: Path, original: int, minimum_images: int) -> None:
    book = nbformat.read(path, as_version=4)
    nbformat.validate(book)
    original_ids = [c.id for c in book.cells if c.id.startswith("source-")]
    assert original_ids == [f"source-{n:03}" for n in range(original)]
    if path.stem == "california_housing_regression":
        assert book.cells[-1].source.startswith("## 8 | References")
        assert sum(c.source.count("pd.read_csv(") for c in book.cells) == 1
        assert any(c.source.startswith("## 6 | Does the model") for c in book.cells)
        counts = [c.execution_count for c in book.cells if c.cell_type == "code"]
        assert counts == list(range(1, len(counts) + 1))
    images = 0
    for cell in book.cells:
        assert cell.source.strip()
        if cell.cell_type == "code":
            ast.parse(cell.source.replace("%matplotlib inline", ""))
            for output in cell.outputs:
                assert output.output_type != "error"
                data = output.get("data", {})
                assert "<script" not in data.get("text/html", "").lower()
                if "image/png" in data:
                    assert base64.b64decode(data["image/png"]).startswith(b"\x89PNG\r\n\x1a\n")
                    images += 1
    assert images >= minimum_images
    print(path.name, len(book.cells), "cells,", images, "figures")


if __name__ == "__main__":
    for name, (cells, figures) in STUDIES.items():
        check(ROOT / "notebooks" / f"{name}.ipynb", cells, figures)
