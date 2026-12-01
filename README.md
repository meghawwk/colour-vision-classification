# Colour Vision Classification

A machine learning project that predicts colour vision categories using Python, Scikit-learn and Gradio.

## Project Overview

This project demonstrates how machine learning classification algorithms can be used to predict whether a person belongs to the Normal or Red-Green Deficiency category based on input features.

An interactive Gradio application allows users to enter details and receive a model prediction.

## Dataset

The project uses a synthetically generated dataset containing 2,000 records.

Features:
- Person_ID
- Gender
- Age
- Family_History
- Colour_Vision (Target)

**Note:** This is synthetic data created for educational purposes. It does not represent real clinical data and must not be used for medical diagnosis or actual colour vision screening.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Gradio
- Joblib
- Google Colab
- Hugging Face Spaces

## Machine Learning Workflow

1. Dataset creation
2. Data preprocessing
3. Feature encoding and scaling
4. Train-test split
5. Model training
6. Model evaluation
7. Interactive prediction using Gradio

## Models Implemented

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

## Project Structure

```text
colour-vision-classification/
│
├── data/
│   └── colour_vision_dataset.csv
│
├── models/
│   └── colour_vision_model.pkl
│
├── notebooks/
│   └── colour_vision_analysis.ipynb
│
├── app.py
├── requirements.txt
└── README.md
```

## Run the Application Locally

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Gradio application:

```bash
python app.py
```

## Live Demo

[Try the Colour Vision Classification App](https://huggingface.co/spaces/megha-24/colour-vision-classification)

## Limitations

- The dataset is synthetically generated.
- Predictions are based on patterns in the synthetic dataset.
- Results are for educational demonstration only.
- This application is not a medical diagnostic tool.

## Future Improvements

- Use reliable, real-world research datasets where appropriate.
- Improve model evaluation and class imbalance handling.
- Explore additional classification algorithms.
- Improve the interactive application.

## Author

Megha

B.Tech Information Technology | Data Science & Machine Learning
