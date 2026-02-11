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

## Run demo

```bash
python app.py
```

## Run tests

```bash
python -m unittest discover -s tests
```
