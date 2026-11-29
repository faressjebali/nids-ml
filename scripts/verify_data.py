"""Check that the UNSW-NB15 files are present in data/raw/ and match their expected SHA-256."""

import hashlib
import sys
from pathlib import Path

SOURCE_URL = "https://research.unsw.edu.au/projects/unsw-nb15-dataset"
DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "raw" / "unsw-nb15"
CHUNK_SIZE = 1024 * 1024  # 1 MiB
EXPECTED_SHA256 = {
    "NUSW-NB15_features.csv": "c55f19cceebb6360dc50f44f8a5f246ccefbcf8a6c604ac1ad46e643869cafce",
    "UNSW_NB15_testing-set.csv": "734fe6642edf758f7c94d7d9149426b49d202fe8e7bf0bef47392489c3c0a559",
    "UNSW_NB15_training-set.csv": (
        "bec7dd5ec88dc2a0ccc7a07879d338395ed7421750f675fd0339e07dfe0648fa"
    ),
}


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(CHUNK_SIZE):
            digest.update(chunk)
    return digest.hexdigest()


def verify_data(data_dir: Path = DATA_DIR, expected: dict[str, str] = EXPECTED_SHA256) -> bool:
    all_ok = True
    for name, expected_hash in expected.items():
        path = data_dir / name
        if not path.exists():
            print(f"MISSING  {name}: download it from {SOURCE_URL} and place it in {data_dir}")
            all_ok = False
            continue

        actual_hash = sha256_of(path)
        if actual_hash != expected_hash:
            print(f"MISMATCH {name}: expected {expected_hash}, got {actual_hash}")
            all_ok = False
        else:
            print(f"OK       {name}")
    return all_ok


if __name__ == "__main__":
    sys.exit(0 if verify_data() else 1)
