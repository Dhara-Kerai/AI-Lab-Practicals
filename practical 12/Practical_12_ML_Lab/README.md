# Practical 12 — Machine Learning Model Lab

A Flask web app comparing k-NN, Decision Tree, and Gaussian Naive Bayes on a small synthetic student-performance dataset.

## Features
- Same stratified 75/25 train/test split for all three models
- Accuracy, precision, recall, and F1-score
- Accuracy/F1 chart and dataset class-balance chart
- Confusion matrices
- Live predictions for entered practice hours and attendance
- Decision Tree image generated from the trained model
- Short explanations and educational limitations

## Run on Windows

Open Command Prompt and run:

```bat
cd /d "C:\Users\DHARA\AI LAB"
mkdir Practical_12_ML
```

Extract the project folder into `C:\Users\DHARA\AI LAB\Practical_12_ML` so that `app.py`, `requirements.txt`, `templates`, and `static` are inside that folder.

Then run:

```bat
cd /d "C:\Users\DHARA\AI LAB\Practical_12_ML"
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser. Keep the terminal open while using the app. Press `Ctrl+C` in the terminal to stop it.

If `python` is not recognized, try `py` in place of `python`.

## Dataset and interpretation
The dataset is synthetic and only intended for an educational demonstration. It does not represent real students. Report the metrics produced by the application rather than claiming a particular model is universally best. Since the test split is small, each example has a noticeable effect on the scores.

## Suggested screenshots
1. `model_comparison.png` — model metrics and comparison charts.
2. `confusion_matrices.png` — all three confusion matrices.
3. `live_prediction.png` — enter sample values and show the three predictions.
4. `decision_tree.png` — tree visualization inside the app.
