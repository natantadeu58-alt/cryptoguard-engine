# CryptoAnomalyDetector - SOC Dashboard

Painel desenvolvido em Python e Streamlit para detectar e analisar, em tempo real, transações suspeitas de criptomoedas. Usa IA/machine learning para calcular o risco, classificar a severidade e registrar o histórico de auditoria.

---

## Tecnologias Utilizadas 

* **Linguagem:** Python 3.x
* **Interface Gráfica (Dashboard):** Streamlit
*  **Processamento de Dados & IA:** NumPy, Scikit-learn (ou modelo de machine learning personalizado)
*  **Visualização de Dados:** Gráficos nativos do Streamlit / Plotly
*  **Controle de Dados:** Ficheiros CSV para auditoria e logs

  ---

*  # Estrutura de Pastas do Projeto

*  ``` text
   CriptoAnomalyDetector/
   |
   |-- main.py    # Backend da API / Lógica principal de regras e endpoints
   
   |-- ai_detector.py    # Motor de IA/ Modelo de Machine Learning para cálculo de risco

   |-- dashboard.py   # Interface gráfica do painel SOC (Streamlit)

   |-- requirements.txt   # Dependências e bibliotecas do projeto
                          |-- relatorio_auditoria_soc.csv  # Ficheiro de exportação do histórico de transações e auditorias

  ## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/natantadeu58-alt/cryptoguard-engine.git
cd cryptoguard-engine
```

### 2. Instalar as dependências

Com o Python instalado, execute:

```bash
pip install -r requirements.txt
```

### 3. Iniciar o painel

```bash
streamlit run src/dashboard.py
```

### 4. Acessar o painel

Abra o navegador em http://localhost:8501
  *  # Funcionalidades Principais:
 ## Funcionalidades principais

- **Inspetor de transações:** simula dados de usuário, valor em criptomoeda, endereço IP, tentativas de login malsucedidas e uso de VPN/Tor.
- **Classificação dinâmica de risco:** atribui uma pontuação e classifica a severidade como baixa, média ou crítica.
- **Gráficos em tempo real:** mostram a distribuição por severidade e a incidência por endereço IP.
- **Auditoria e exportação:** registra as inspeções em um relatório CSV (`relatorio_auditoria_soc.csv`).

## Autor

**Natan Tadeu dos Santos Coelho**
Estudante de Engenharia de Software | Cybersecurity, Risco e Negócios
