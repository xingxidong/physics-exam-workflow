"""Export an expanded physics exam manuscript with Pandoc."""
import argparse
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Markdown or expanded LaTeX manuscript")
    parser.add_argument("output", type=Path, help="Destination .docx file")
    parser.add_argument("--reference-doc", type=Path, help="Optional Word style template")
    args = parser.parse_args()
    source = args.source.resolve()
    output = args.output.resolve()
    formats = {".md": "markdown", ".markdown": "markdown", ".tex": "latex"}
    reader = formats.get(source.suffix.lower())
    if not reader or not source.is_file() or output.suffix.lower() != ".docx":
        parser.error("Supply a Markdown or LaTeX file and a .docx destination")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temporary:
        draft = Path(temporary) / "draft.docx"
        command = ["pandoc", str(source), "--from", reader, "--to", "docx",
                   "--fail-if-warnings", "--output", str(draft)]
        if args.reference_doc:
            command.extend(["--reference-doc", str(args.reference_doc.resolve())])
        subprocess.run(command, cwd=source.parent, check=True)
        with ZipFile(draft) as package:
            if package.testzip() or "word/document.xml" not in package.namelist():
                raise ValueError("Incomplete Word document")
        draft.replace(output)


if __name__ == "__main__":
    main()
