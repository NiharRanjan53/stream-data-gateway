from fastapi import UploadFile

REQUIRED_PATTERNS = {
    "data": [".xlsx", ".xls"],
    "config": [".xlsx", ".xls"],
    "document": [".pdf"]
}

ALLOWED_EXTENSIONS = {".xlsx", ".xls", ".pdf"}


class MissingFilesException(ValueError):
    def __init__(self, missing_files):
        self.missing_files = list(missing_files)
        super().__init__(f"Missing required files: {self.missing_files}")


class InvalidFileTypeException(ValueError):
    def __init__(self, invalid_files):
        self.invalid_files = invalid_files
        super().__init__(f"Invalid file types: {self.invalid_files}")


def validate_files(files: list[UploadFile]):
    found = set()
    invalid_files = []

    for file in files:
        filename = file.filename.lower()

        # 🔹 Extract extension
        ext = "." + filename.split(".")[-1] if "." in filename else ""

        # 🔴 Check allowed extensions
        if ext not in ALLOWED_EXTENSIONS:
            invalid_files.append(file.filename)
            continue

        # 🔹 Match required patterns
        for key, allowed_exts in REQUIRED_PATTERNS.items():
            if key in filename and ext in allowed_exts:
                found.add(key)

    # 🔴 Raise invalid extension error first
    if invalid_files:
        raise InvalidFileTypeException(invalid_files)

    # 🔴 Check missing required files
    missing = set(REQUIRED_PATTERNS.keys()) - found
    if missing:
        raise MissingFilesException(missing)