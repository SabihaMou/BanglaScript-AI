# BanglaScript AI — public-facing handwritten Bengali character recognition

**Status: source implementation; NOT trained, NOT deployed, and NOT validated on the full dataset.** The website intentionally disables recognition until a real model is installed. No fabricated predictions or metrics.

## Data provenance
BanglaLekha-Isolated, Mohammed et al. (2017), DOI: 10.17632/hf6sf8zrkc.2, CC BY 4.0, https://data.mendeley.com/datasets/hf6sf8zrkc/2. Download its 188 MB archive manually and extract it under `data/`. **Do not upload the full dataset to GitHub.**

**Critical label verification:** The official data uses numeric class folders. The application **does not guess** which Bengali Unicode character corresponds to each ID. Before training, inspect the dataset documentation / authoritative mapping and create `labels.verified.json`, e.g. `{ "1": "<the verified Bengali character>" }`. Replace the placeholder with the actual official mapping; NEVER use the example literally. Mapping verification is a blocking step. If you cannot verify the mapping, do not publish predictions with Bengali labels.

## Windows Python 3.10 setup
```
py -3.10 -m venv .venv
.venv\Scripts\activate
pip install -r backend\requirements.txt
pip install pytest httpx
```
Train (replace paths with your verified folder and mapping):
```
python -m training.train --data data --mapping labels.verified.json --limit-per-class 500
```
Train on the complete dataset by increasing `--limit-per-class` (CPU time and RAM increase). Training writes `models/model.joblib`, `artifacts/metrics.json`, `artifacts/classification_report.json`, and `artifacts/confusion_matrix.json`. These metrics come from actual held-out predictions. Image-level split may leak writer identity; do not claim writer-independent generalization. Training a model on the complete 84 classes may take substantial time on CPU.

Start backend:
```
uvicorn backend.app:app --reload --port 8000
```
Start frontend (requires Node 20+):
```
cd frontend
npm install
npm run dev
```
Visit http://localhost:5173. To run tests: `python -m pytest tests -q`.

## Public deployment (free tier; user must create accounts and deploy)
1. Train and evaluate locally. Only publish after inspecting actual model predictions and labels.
2. Create a GitHub repository and push code; commit `models/model.joblib` only if it is within host/repository limits and you trust its provenance. `joblib` is pickle-based: **never load untrusted models**.
3. On Render, create a free Python Web Service from the repository. Build: `pip install -r backend/requirements.txt`. Start: `uvicorn backend.app:app --host 0.0.0.0 --port $PORT`. Set `ALLOWED_ORIGINS` to your exact frontend URL. Set `MODEL_PATH` if necessary. Render free services sleep after inactivity and may have cold starts.
4. On Cloudflare Pages or Render Static Sites, deploy `frontend` with build command `npm ci && npm run build` (or `npm install && npm run build` before a lockfile exists) and output directory `dist`. Set build-time `VITE_API_URL` to the HTTPS backend URL. Never put secrets in Vite environment variables.
5. Check `/api/health`, `/api/model`, real uploads, phone layout, CORS and cold-start behavior from a second device before sharing the link.

## Security and limitations
- Uploads restricted to supported MIME types, 2 MB and 8 million pixels. Public deployments should add reverse-proxy rate limiting and monitoring; free hosting may impose usage limits.
- Only **one isolated character** per image; no document, word or sentence OCR.
- Model probability scores are not calibrated confidence guarantees.
- Drawing canvas and uploaded photos may differ from training samples; evaluate user-supplied examples separately.
- The pipeline uses standardized 64×64 grayscale pixels and a multinomial linear classifier. It is a reproducible CPU baseline, not state-of-the-art OCR.
- This repository does not collect user uploads or personal information in a database.

## Acceptance checklist
- [ ] Verified numeric folder-to-Bengali mapping from authoritative documentation
- [ ] Real BanglaLekha-Isolated data downloaded and inspected
- [ ] Training finished; test metrics saved
- [ ] Manual validation on unseen handwritten images
- [ ] Backend and frontend integration tested
- [ ] Public HTTPS deployment verified from another device

Do not describe this as deployed or trained until all relevant checks are completed.
