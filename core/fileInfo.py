import hashlib
from pathlib import Path


#omg such a cute function

def computeHash(filepath):
    filepath = Path(filepath)
    with filepath.open("rb") as file:
        hash = hashlib.file_digest(file, "sha256").hexdigest()
        return hash
