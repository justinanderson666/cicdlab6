# cicdlab6

Added a small tool to extract likely "tasks" from lab manuals (PDF/MD/TXT).

## Usage

- Install dependencies:

```bash
python -m pip install -r requirements.txt
```

- Run the extractor:

```bash
python tools/extract_tasks.py path/to/L06.pdf --outfile L06_tasks.md
```

The script will print a short markdown report listing found task headings and nearby context.
