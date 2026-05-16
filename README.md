# Text Summarization with Transformers - PEGASUS

This project uses a pretrained PEGASUS model from TensorFlow Hub to generate abstractive summaries of long text passages.

## Project structure

```text
text-summarization-pegasus/
├── README.md
├── requirements.txt
├── .gitignore
├── samples/
│   └── sample_text.txt
├── outputs/
└── src/
    ├── main.py
    └── summarizer.py
```

## 1. Create and activate virtual environment

### Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If activation is blocked, run:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
.\venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

## 2. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Run the project

Run with the default sample text:

```bash
python src/main.py
```

Run with your own text file:

```bash
python src/main.py --input samples/sample_text.txt
```

Save the summary to a file:

```bash
python src/main.py --input samples/sample_text.txt --output outputs/summary.txt
```

## Expected output format

```text
Loading PEGASUS model from TensorFlow Hub...

Original Document:

Artificial Intelligence ...

Generated Summary:

<model generated summary appears here>
```

The first run can take time because the model is downloaded from TensorFlow Hub. After that, TensorFlow caches it locally.

## GitHub commands

Use these commands only after you test the project locally:

```bash
git init
git add .
git commit -m "Initial PEGASUS text summarization project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/text-summarization-pegasus.git
git push -u origin main
```

## Notes

- Do not push the `venv/` folder to GitHub.
- The `.gitignore` file already excludes `venv/`, cache files, and generated outputs.
- Use Python 3.9 to 3.11 for best TensorFlow compatibility.
