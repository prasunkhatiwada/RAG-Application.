
import fitz


def extract_text(file_path: str, file_extension: str):

    if file_extension == ".pdf":

        document = fitz.open(file_path)

        text = ""

        for page in document:
            text += page.get_text() + "\n"

        document.close()

        return text

    elif file_extension == ".txt":

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return file.read()

    else:
        raise ValueError("Unsupported file format")
