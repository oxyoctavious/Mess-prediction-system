# Mess Prediction System

A lightweight recommendation system that suggests new mess options based on:

- Taste preferences (cuisine and tags)
- Budget constraints
- User location
- Past user behavior (ratings/interactions)

## How it works

The `MessRecommender` computes a weighted hybrid score for each mess:

- **Cuisine preference score** via Jaccard similarity
- **Tag preference score** via Jaccard similarity
- **Budget score** based on fit with monthly budget
- **Location score** from Haversine distance
- **Behavior score** from normalized historical ratings

 codex/create-a-prediction-system-for-meal-options-qatdkn
## Run demo (local)
=======
## Run demo
 main

```bash
python app.py
```

codex/create-a-prediction-system-for-meal-options-qatdkn
## Run tests (local)
=======
## Run tests
 main

```bash
python -m unittest discover -s tests
```
 codex/create-a-prediction-system-for-meal-options-qatdkn

## Run in Google Colab

Because this project uses only Python standard library modules, you do **not** need to install extra packages.

### Option 1: Run directly from GitHub (recommended)

In a Colab cell:

```python
!git clone https://github.com/<your-username>/<your-repo-name>.git
%cd <your-repo-name>
!python app.py
```

Run tests in another cell:

```python
!python -m unittest discover -s tests
```

### Option 2: Upload files manually

1. Open a new notebook in Colab.
2. In the left sidebar, open **Files** and upload:
   - `predictor.py`
   - `app.py`
   - `tests/test_predictor.py`
3. Run:

```python
!python app.py
!python -m unittest discover -s tests
```

If your test file is not inside a `tests/` folder after upload, create one in Colab and move the test file there.
=======
 main
