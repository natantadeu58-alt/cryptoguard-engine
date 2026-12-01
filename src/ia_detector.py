import pandas as pd
import numpy as np 
from sklearn.ensemble import IsolationForest
class CryptoAnomalyDetector:
    def __int__(self, contamination: float = 0.1):
        self.model = IsolationForest(contamination=contamination, random_state=42)
        self.is_trained = False
        def train_baseline(self):
            # Features: amount_crypto, failed_attempts, vpn_used_numeric
            np.random.seed(42)
            data = {
                "amount_crypto": np.random.uniform(0.1, 0.5, 200),
                "failed_attempts": np.random.choice([0, 1], size=200, p=[0.9, 0.1]),
                "vpn_used_numeric": np.random.choice([0, 1], size=200, p=[0.7, 0.3])
            }
            df = pd.DataFrame(data)
            self.model.fit(df[['amount_crypto', 'failed_attempts', 'vpn_used_numeric']])
            self.is_trained = True
            def predict_transaction(self, amount: float, failed_attempts: int, vpn_used: bool) -> dict:
                if not self.is_trained: 
                    self.train_baseline()
                    vpn_val = 1 if vpn_used else 0
                    input_data = pd.DataFrame([[amount, failed_attempts, vpn_val]], columns=['amount_crypto', 'failed_attempts', 'vpn_used_numeric'])
                    prediction = self.model.predict(input_data) [0]
                    score_sample = self.model.score_samples(input_data) [0]     
                    is_anomaly = True if prediction == -1 else False
                    risk_score = round(min(max(abs(score_sample) /0.7, 0.0), 1.0), 2)
                    if not is_anomaly:
                        risk_score = round(risk_score * 0.3, 2)
                        return {
                            "is_anomaly": is_anomaly,
                            "risk_score": risk_score
                        }
