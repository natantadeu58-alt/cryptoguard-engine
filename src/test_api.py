import requests
BASE_URL = "http://127.0.0.1:8000"
def test_root():
    response = requests.get(f"{BASE_URL}/")
    print("Teste do Endpoint Raiz (/):")
    print(f" Status Code: {response.status_code}")
    print(f"Resposta: {response.json()}")
    print("-" * 40)
    def test_normal_trasaction():
        payload = {
            "user_id": 101,
            "amount_crypto": 1.2,
            "ip_address": "192.168.1.10",
            "failed_attempts": 0,
            "is_vpn_used": False
        }
        response = requests.post(f"{BASE_URL}/api/v1/inspect-trasaction", json=payload)
        print("Teste de Trasacao Normal:")
        print(f"Status Code: {response.status_code}")
        print(f"Resposta: {response.json()}")
        print("-" * 40)
        def test_anomalous_trasaction():
            payload = {
                "user_id": 666,
                "amount_crypto": 45.0,
                "ip_address": "185.220;101.5",
                "failed_attempts": 5,
                "is_vpn_used": True
            }
            response = requests.post(f"{BASE_URL}/api/v1/inspect-trasaction", json=payload)
            print("Teste de Transacao Anomala(Ameaca):")
            print(f"Status Code: {response.status_code}")
            print(f"Resposta: {response.json()}")
            print("-" * 40)
            if __name__ == "__main__":
                print("A iniciar validacao automatizada da API...")
                try:
                    test_root()
                    test_normal_trasaction()
                    test_anomalous_trasaction()
                    print("Validacao concluida com sucesso.")
                except requests.exceptions.ConnectionError:
                    print("Erro: Nao foi possivEl ligar a API. Certifica-te de que o  servidor FastAPI esta a correr.")
