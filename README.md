# Edge-AI-Based Real-Time Human Activity Recognition Using Smartphone Sensors

**Student:** Shlok Singh  
**USN:** 25BTRCM050  
**Project type:** Python mini project

A reproducible Python prototype for Human Activity Recognition (HAR) from six-axis smartphone inertial data:
three accelerometer channels (`acc_x`, `acc_y`, `acc_z`) and three gyroscope channels
(`gyro_x`, `gyro_y`, `gyro_z`).

The code implements window-level feature extraction, model training, evaluation, model persistence,
and prediction on a time-ordered sensor CSV. Inference is local: after the model is trained, prediction
does not call a cloud service.

> **Important implementation boundary:** the accompanying academic report describes a proposed
> smartphone/edge workflow. This repository supplies the Python training and inference prototype;
> it does not contain a completed Android sensor application or verified on-phone deployment.
> A CSV exported from a phone sensor-logging app can be used as input after matching the training
> data's units, axis convention, sampling rate, and preprocessing. Do not claim Android live sensing,
> measured battery performance, or phone latency unless you implement and measure those separately.

## Features

- Reads the official UCI HAR Dataset's pre-windowed inertial-signal files.
- Uses body-acceleration X/Y/Z and body-gyroscope X/Y/Z channels.
- Extracts statistical features from each fixed-length window.
- Trains a Random Forest classifier and evaluates it on the dataset's supplied test split.
- Saves the trained model and class labels locally using `joblib`.
- Predicts activities from a CSV containing six sensor channels.
- Reports accuracy, per-class precision/recall/F1, a classification report, and a confusion matrix.
- Includes unit tests and a clearly marked synthetic smoke-test mode.

## Activity labels in the UCI HAR dataset

The included UCI dataset adapter supports these six labels:

| ID | Activity |
|---:|---|
| 1 | WALKING |
| 2 | WALKING_UPSTAIRS |
| 3 | WALKING_DOWNSTAIRS |
| 4 | SITTING |
| 5 | STANDING |
| 6 | LAYING |

The report also discusses **running**. Running is not one of the six UCI HAR labels above, so this dataset
cannot train or validate a running class. Add properly labelled running recordings and retrain before
claiming support for it.

## Project structure

```text
edge_ai_har/
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── config/
│   └── default.json
├── data/
│   └── sample/
│       └── sensor_template.csv
├── docs/
│   ├── DATA_FORMAT.md
│   └── REPORT_IMPLEMENTATION_NOTE.md
├── models/                 # generated model files go here (not committed by default)
├── results/                # generated evaluation files go here
├── src/har/
│   ├── __init__.py
│   ├── dataset.py
│   ├── features.py
│   ├── model.py
│   ├── predict.py
│   └── train.py
└── tests/
    ├── test_features.py
    └── test_windowing.py
```

## 1. Set up Python

Python 3.10 or newer is recommended.

### Windows (PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 2. Download the dataset

Download **Human Activity Recognition Using Smartphones Data Set** from the UCI Machine Learning
Repository:

https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones

Extract it so the folder layout is:

```text
UCI HAR Dataset/
├── activity_labels.txt
├── train/
│   ├── y_train.txt
│   └── Inertial Signals/
│       ├── body_acc_x_train.txt
│       ├── body_acc_y_train.txt
│       ├── body_acc_z_train.txt
│       ├── body_gyro_x_train.txt
│       ├── body_gyro_y_train.txt
│       └── body_gyro_z_train.txt
└── test/
    ├── y_test.txt
    └── Inertial Signals/
        ├── body_acc_x_test.txt
        ├── body_acc_y_test.txt
        ├── body_acc_z_test.txt
        ├── body_gyro_x_test.txt
        ├── body_gyro_y_test.txt
        └── body_gyro_z_test.txt
```

The adapter uses the official train/test partition and does not mix those samples. It expects the extracted
folder, not the ZIP file.

## 3. Train and evaluate

Run from the repository root:

```bash
python -m src.har.train --data-dir "path/to/UCI HAR Dataset"
```

Optional settings:

```bash
python -m src.har.train \
  --data-dir "path/to/UCI HAR Dataset" \
  --model-out models/har_random_forest.joblib \
  --results-dir results \
  --trees 300 \
  --random-state 42
```

On success, the program writes:
- `models/har_random_forest.joblib` — fitted model and metadata
- `results/classification_report.txt`
- `results/confusion_matrix.csv`
- `results/metrics.json`

These are actual results from the dataset and code you run. Do not copy example values from elsewhere or
describe results as smartphone measurements.

## 4. Predict from a sensor CSV

The CSV must contain the columns below in the same units, axis convention, sensor processing and
sampling configuration used by the model's training data:

```text
timestamp,acc_x,acc_y,acc_z,gyro_x,gyro_y,gyro_z
```

Example command:

```bash
python -m src.har.predict \
  --model models/har_random_forest.joblib \
  --input path/to/phone_sensor_export.csv \
  --output results/predictions.csv
```

The prediction script segments the recording into 128-sample windows with a 50% overlap, extracts the
same features, and writes one prediction per complete window. These defaults match the UCI HAR window
length (128 samples); they are configuration choices, not a guarantee that every phone records at 50 Hz.

**Domain compatibility warning:** the UCI HAR signals are preprocessed dataset channels. A phone logger may
export raw accelerometer values in m/s² and gyroscope values in rad/s, with a different orientation and
gravity treatment. Such raw values are not automatically interchangeable with UCI HAR `body_acc` and
`body_gyro`. For a defensible phone experiment, collect labelled phone data and train/test on that data
using exactly the same preprocessing for training and inference. See `docs/DATA_FORMAT.md`.

## 5. Run tests

```bash
python -m unittest discover -s tests -v
```

## 6. Synthetic smoke test (not project evaluation)

To check that the training pipeline and output files work without downloading the UCI dataset:

```bash
python -m src.har.train --demo --model-out models/demo_model.joblib --results-dir results/demo
```

This creates artificial signals only to verify the software flow. The resulting metrics are **not real
HAR performance** and must never be reported as experimental results.

## Reproducibility checklist

Before submitting:
1. Record the dataset name/version and its source.
2. Record the actual Python and library versions (`python --version` and `pip freeze`).
3. Run training and keep the generated results from your own run.
4. Run the tests.
5. If testing with a phone, document phone model, OS, sensor units, sampling rate, window size,
   placement, and preprocessing.
6. Replace any report placeholders with measured results and genuine screenshots.
7. Do not commit personal sensor recordings without consent; check dataset licence/terms before redistribution.

## Limitations

- The UCI HAR dataset has six classes and does not include running.
- Its official inertial signals are already processed; raw phone streams may have a domain shift.
- This Python prototype reads CSV recordings. It does not access Android sensors directly.
- No on-device latency, memory, battery, or clinical performance is claimed by this repository.
