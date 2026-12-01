
import gradio as gr
import pandas as pd
import joblib

model = joblib.load("colour_vision_model.pkl")

def predict_colour_vision(gender, age, family_history):

    if age < 10 or age > 30:
        return "Please enter age between 10 and 30."

    new_person = pd.DataFrame({
        "Gender": [gender],
        "Age": [age],
        "Family_History": [family_history]
    })

    prediction = model.predict(new_person)

    return prediction[0]


app = gr.Interface(
    fn=predict_colour_vision,
    inputs=[
        gr.Radio(["Boy", "Girl"], label="Gender"),
        gr.Number(label="Age", value=18),
        gr.Radio(["Yes", "No"], label="Family History")
    ],
    outputs="text",
    title="Colour Vision Classification"
)

app.launch()
