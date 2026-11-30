from pathlib import Path
from langchain.tools import tool


@tool
def search_files(directory: str, pattern: str) -> str:
    """Find files in a specified folder using a filename or wildcard.

    Examples: '*.pdf', '*.py', or 'test.txt'.
    Searches only the given folder, not its subfolders.
    """
    folder = Path(directory).expanduser()

    if not folder.exists():
        return f"Folder does not exist: {folder}"

    if not folder.is_dir():
        return f"This path is not a folder: {folder}"

    # Keep the search inside the specified folder.
    if not pattern or "/" in pattern or "\\" in pattern:
        return "Use a filename or pattern such as '*.pdf', without a path."

    try:
        matches = sorted(
            [
                file.resolve()
                for file in folder.glob(pattern)
                if file.is_file()
            ],
            key=lambda file: str(file).lower(),
        )
    except (OSError, ValueError) as error:
        return f"Could not search the folder: {error}"

    if not matches:
        return f"No files matching '{pattern}' were found in {folder}."

    return "Matching files:\n" + "\n".join(str(file) for file in matches)


if __name__ == "__main__":
    project_folder = Path(__file__).resolve().parent

    result = search_files.invoke({
        "directory": str(project_folder),
        "pattern": "*.py",
    })

    print(result)
