from fastapi import FastAPI
import numpy as np
from pydantic import BaseModel
from sklearn.ensemble import IsolationForest
import uvicorn
import pandas as pd
from sklearn.model_selection import train_test_split

app = FastAPI(
    title="CryptoGuard Engine",
    description="Sistema distribuído de segurança e prevenção de fraudes para plataformas de criptomoedas.",
    version="1.0.0",
)

class TransactionEvent(BaseModel):
    user_id: int
    amount_crypto: float
    ip_address: str
    failed_attempts: int
    is_vpn_used: bool

X_train = np.array([
     [1.5, 0, 0],
     [0.5, 0, 0],
     [2.0, 1, 0],
     [5.0, 0, 0],
     [0.8, 0, 1],
     [3.1, 1, 0]
])
model = IsolationForest(contamination=0.1, random_state=42)
model.fit(X_train)

@app.post("/api/v1/inspect-transaction")
def inspect_transaction(event: TransactionEvent):
    is_vpn_numeric = 1 if event.is_vpn_used else 0
    features = np.array([[event.amount_crypto, event.failed_attempts, is_vpn_numeric]])
    prediction = model.predict(features)[0]
    raw_score = model.decision_function(features)[0]
    risk_score = float(1.0 / (1.0 + np.exp(raw_score * 3)))
    is_threat = bool(prediction == -1 or risk_score > 0.6)

    if risk_score < 0.4:
        severity = "Baixo"
    elif risk_score < 0.55:
        severity = "Médio"
    else:
        severity = "Crítico"

    return {
        "status": "sucesso",
        "transacao_analisada": event.dict(),
        "alerta_seguranca": {
            "is_threat": is_threat,
            "risk_score": round(risk_score, 2),
            "severity": severity,
            "acao_recomendada": "bloquear_temporariamente" if is_threat else "permitir",
        },
    }


@app.get("/")
def read_root():
    return {
        "status": "online",
        "sistema": "CryptoGuard Security Engine",
        "mensagem": "Monitoramento de transações e comportamento ativo.",
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
