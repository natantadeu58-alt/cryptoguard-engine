# CryptoAnomalyDetector - SOC Dashboard

Um painel de monitorização e segurança (SOC) desenvolvido em **Python** e 
**Streamlit** para a detecção e análise em tempo real de anomalias e transações 
suspeitas de criptomoedas. O sistema utiliza um motor de intelegência artifial/machine learning para 
calcular scores de riscos, classificar o nível de severidade e resgistrar o histórico de auditoria 

---

## Tecnologias Utilizadas 

* **Linguagem:** Python 3.x
* **Interface Gráfica (Dashboard):** Streamlit
*  **Processamento de Dados & IA:** NumPy, Scikit-learn (ou modelo de machine learning personalizado)
*  **Visualização de Dados:** Gráficos nativos do Streamlit / Plotly
*  **Controle de Dados:** Ficheiros CSV para auditoria e logs

*  ---

*  # Estrutura de Pastas do Projeto

*  ``` text
   CriptoAnomalyDetector/
   |
   |-- main.py    # Backend da API / Lógica principal de regras e endpoints
   
   |-- ai_detector.py    # Motor de IA/ Modelo de Machine Learning para cálculo de risco

   |-- dashboard.py   # Interface gráfica do painel SOC (Streamlit)

   |-- requirements.txt   # Dependências e bibliotecas do projeto
                          |-- relatorio_auditoria_soc.csv  # Ficheiro de exportação do histórico de transações e auditorias

  * # Como Executar o Projeto Localmente:

  * # 1. Clonar o repositório:
  * git clone [https://github.com/o-tseu-utilizador/CryptoAnomalyDetector.git](https://github.com/o--tseu-utilizador/CryptoAnomalyDetector.git) cd CryptoAnomalyDetector

  * # 2. Instalar as dependências:
  * Certifica-te de que tens o Python instalado e corre o seguinte comando:
  *  pip install -r requirements.txt

  *  # 3. Executar o painel Streamlit:
  *  streamlit run dashboard.py

  *  # 4. Acender ao Dashboard:
  *  Abre teu browser e acende a http://localhost:8501

  *  # Funcionalidades Principais:
  *   Inspetor de Transações: Simulação de dados de utilizador, montante de criptomoeda, endereços IP, tentativas falhadas de login e uso de VPN/Tor.

  *   Classificação de Risco Dinâmico: Atribuição automática de scores e categorização por níveis de severidade (BAIXO, MÉDIO e CRÍTICO).

  *   Gráficos em Tempo Real: Visualização da distribuição de severidade e incidência de tráfego por endereços IP.

  *   Auditoria e Exportação: Registro automático de todas as inspeções num relatório em formato CSV (relatorio_auditoria_soc.csv).

 ## **Autor**

**Natan Tadeu dos Santos Coelho**
Estudante de Engenharia de Software e Cybersecurity | Futuro Engenheiro de Segurança Cibernética
