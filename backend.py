
from fastapi import FastAPI
import random

app = FastAPI()

pairs = ["EUR/USD", "GBP/USD", "USD/JPY"]

@app.get("/signals")
def get_signals():
    signals = []

    for pair in pairs:
        signal = random.choice(["BUY", "SELL"])
        confidence = random.randint(60, 90)

        signals.append({
            "pair": pair,
            "signal": signal,
            "confidence": confidence
        })

    return {
        "status": "success",
        "signals": signals
    }
