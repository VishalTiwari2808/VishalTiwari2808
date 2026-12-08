# CareerLens AI — Intelligent Resume & Job Matcher

A privacy-conscious resume-to-job matching application. It uses sentence embeddings to compare document meaning, then provides a transparent skill-overlap report.

> **Important:** Similarity is an exploratory matching signal, not a hiring probability or guarantee of interview success. This tool must support human review, never replace it.

## Features
- Semantic matching with Sentence Transformers (`all-MiniLM-L6-v2`).
- Transparent skill detection from an editable vocabulary.
- Matching-skill and potential skill-gap reports.
- Paste resume text or upload a text-based PDF.
- Local-first processing: the app does not save resume text.
- Clear limitations and responsible-use guidance.

## Architecture
```text
careerlens-ai/
├── app.py
├── careerlens/
│   ├── __init__.py
│   ├── matcher.py
│   ├── parser.py
│   └── skills.py
├── tests/test_matcher.py
├── sample_data/job_description.txt
└── requirements.txt
```

## Run locally
Python 3.10+ recommended.

```bash
git clone https://github.com/VishalTiwari2808/VishalTiwari2808.git
cd VishalTiwari2808/projects/careerlens-ai
python -m venv .venv
```

Activate the environment:

**macOS / Linux**
```bash
source .venv/bin/activate
```

**Windows**
```powershell
.venv\Scripts\Activate.ps1
```

Install and launch:

```bash
pip install -r requirements.txt
streamlit run app.py
```

On first use, the pretrained model is downloaded and cached. An internet connection is required unless the model is already cached locally.

## Tests
```bash
python -m unittest discover -s tests -v
```

## How it works
1. Extract text from the resume and job description.
2. Encode both documents with a pretrained sentence-transformer.
3. Calculate cosine similarity between their embeddings.
4. Detect skills using the editable vocabulary in `careerlens/skills.py`.
5. Show semantic similarity alongside explicit skill overlap and potential gaps.

The displayed percentage is not a calibrated probability. Document length, wording, model choice, and domain vocabulary can affect it. Skill detection is rule-based and may miss synonyms or context.

## Privacy and responsible use
- Do not use this tool to automatically accept or reject candidates.
- Do not treat its score as a measure of a person's worth, ability, or future performance.
- Review the original documents and detected evidence yourself.
- Avoid uploading sensitive information to public or shared deployments.
- The app does not intentionally write uploaded resume contents to disk or send them to a third-party inference API. Hosting providers may have their own logging and retention policies.

## Roadmap
- Editable skill taxonomies and synonym mapping.
- Evaluation against a carefully curated, consented dataset.
- Multilingual support and accessibility improvements.
- Optional export of a user-reviewed report without retaining source documents.

## Author
**Vishal Tiwari** · [GitHub](https://github.com/VishalTiwari2808)

Built as a practical AI/NLP portfolio project.
