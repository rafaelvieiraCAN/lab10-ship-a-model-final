import os

import gradio as gr
import pandas as pd

from stationwatch.registry import load_version


MODEL_ROOT = os.getenv(
    "MODEL_ROOT",
    "registry",
)

MODEL_VERSION = os.getenv(
    "MODEL_VERSION",
    None,
)


model, metadata = load_version(
    MODEL_ROOT,
    MODEL_VERSION,
)


def predict(
    hour,
    weekday,
    temp_c,
    rain_mm,
    capacity,
    bikes_now,
    event_nearby,
    minutes_since_restock,
):
    values = pd.DataFrame(
        [
            {
                "hour": hour,
                "weekday": weekday,
                "temp_c": temp_c,
                "rain_mm": rain_mm,
                "capacity": capacity,
                "bikes_now": bikes_now,
                "event_nearby": event_nearby,
                "minutes_since_restock": minutes_since_restock,
            }
        ]
    )

    probability = (
        model.predict_proba(values)[0][1]
    )

    return (
        f"{probability:.2%}"
    )


app = gr.Interface(
    fn=predict,
    inputs=[
        gr.Number(label="hour"),
        gr.Number(label="weekday"),
        gr.Number(label="temp_c"),
        gr.Number(label="rain_mm"),
        gr.Number(label="capacity"),
        gr.Number(label="bikes_now"),
        gr.Number(label="event_nearby"),
        gr.Number(
            label="minutes_since_restock"
        ),
    ],
    outputs="text",
    title="StationWatch",
    description=(
        "Predict probability that a station "
        "runs out of bikes next hour."
    ),
)


if __name__ == "__main__":
    print(
        f"Loading model {metadata['version']}"
    )

    app.launch()