from pathlib import Path
from langchain.tools import tool


@tool
def create_text_file(directory: str, filename: str, content: str) -> str:
    """Create a new UTF-8 text file in an existing directory.

    Provide a filename ending in .txt and the exact content to write.
    Existing files will not be overwritten.
    """
    folder = Path(directory).expanduser()

    if not folder.is_dir():
        return f"Folder does not exist or is not a directory: {folder}"

    # Accept a filename, not another path.
    invalid_characters = '<>:"/\\|?*'

    if (
        not filename
        or any(char in filename for char in invalid_characters)
        or any(ord(char) < 32 for char in filename)
        or filename.endswith((" ", "."))
    ):
        return "Invalid filename. Use a simple name such as test.txt."

    if Path(filename).suffix.lower() != ".txt":
        return "Only .txt files are supported."

    file_path = folder / filename

    try:
        # "x" creates a new file and fails if it already exists.
        with file_path.open("x", encoding="utf-8") as file:
            file.write(content)

    except FileExistsError:
        return f"File already exists; nothing was overwritten: {file_path}"

    except OSError as error:
        return f"Could not create the file: {error}"

    return f"Created text file: {file_path.resolve()}"


if __name__ == "__main__":
    project_folder = Path(__file__).resolve().parent

    result = create_text_file.invoke({
        "directory": str(project_folder),
        "filename": "test.txt",
        "content": "Hello World",
    })

    print(result)
