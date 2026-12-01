import streamlit as st
import pandas as pd
import requests
import time 
import altair as alt

st.set_page_config(
    page_title="CryptoAnomalyDetector SOC Dashboard",
    layout="wide"
)

st.title("CryptoGuard Engine - Centro de Controle de Segurança (SOC)")
st.markdown("Painel em tempo real para monitorizacao de transacoes e detecao de anomalias por Inteligencia Artificial.")

if "historico_transacoes" not in st.session_state:
    st.session_state.historico_transacoes = []

# KPIs globais
total_transacoes = len(st.session_state.historico_transacoes)

if total_transacoes > 0:
    df_kpis = pd.DataFrame(st.session_state.historico_transacoes)

    ameacas = int(df_kpis["is_threat"].sum()) if "is_threat" in df_kpis.columns else 0
    taxa_ameacas = round((ameacas / total_transacoes) * 100, 1)

    latencia_media = round(df_kpis["latencia_ms"].mean(), 1) if "latencia_ms" in df_kpis.columns else 0.0
else:
    ameacas = 0 
    taxa_ameacas = 0.0
    latencia_media = 0.0 

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(label="Transacoes Inspecionadas", value=total_transacoes)
with col2:
    st.metric(label="Ameacas Detectadas", value=ameacas, delta=f"{taxa_ameacas}% do tráfego", delta_color="inverse")
with col3:
    st.metric(label="Latência Média da IA", value=f"{latencia_media} ms", delta="Tempo Real")
with col4:
    st.metric(label="Estado do Motor", value="Ativo", delta="Isolation Forest")


st.markdown("---")
st.subheader("Simulação de Tráfego Automático (Stress Test)")
st.markdown("Cria automaticamente um lote de transações simuladas (normais e anómalas) para testar o comportamento do SOC em tempo real.")

if st.button("Gerar Lote de 5 Transações Automáticas"):
    import random
    sucesso = 0
    for _ in range(5):
        is_anomalous = random.choice([True, False])
        if is_anomalous:
            payload = {
                "user_id": random.randint(9000, 9999),
                "amount_crypto": round(random.uniform(15.0, 150.0), 2),
                "ip_address": f"10.0.{random.randint(1,255)}. {random.randint(1,255)}",
                "failed_attemps": random.randint(4, 8),
                "is_vpn_used": True 
            }
        else:
            payload = {
                "user_id": random.randint(1000, 5000),
                "amount_crypto": round(random.uniform(0.1, 8.0), 2),
                "ip_address": f"192.168.1.{random.randint(1,254)}",
                "failed_attempts": 0,
                "is_vpn_used": False
            }

with st.form("transaction_form"):
    user_id = st.number_input("ID do Utilizador", min_value=1, max_value=9999, value=1042)
    amount_crypto = st.number_input("Montante em Criptomoeda", min_value=0.01, max_value=1000.0, value=1.5)
    ip_address = st.text_input("Endereco IP", value="192.168.1.50")
    failed_attempts = st.slider("Tentativas de Login Falhadas", min_value=0, max_value=10, value=0)
    is_vpn_used = st.checkbox("Utiliza VPN/Tor?", value=False)
    submitted = st.form_submit_button("Inspecionar Transacao")

    if submitted:
        payload = {
            "user_id": int(user_id),
            "amount_crypto": float(amount_crypto),
            "ip_address": str(ip_address),
            "failed_attempts": int(failed_attempts),
            "is_vpn_used": bool(is_vpn_used),
        }
        try:
            inicio = time.time()
            response = requests.post(
                "http://127.0.0.1:8000/api/v1/inspect-transaction",
                json=payload,
                timeout=5,
            )
            latencia_ms = round((time.time() - inicio) * 1000, 1)
            if response.status_code == 200:
                result = response.json()
                sec_alert = result.get("alerta_seguranca") or result.get("security_alert") or {}
                is_threat = bool(sec_alert.get("is_threat", False))
                risk_score = float(sec_alert.get("risk_score", result.get("risk_score", 0.0)))
                severity = sec_alert.get("severity", "Baixo")

                if severity == "Crítico":
                    st.error(f"ALERTA CRÍTICO: Risco muito elevado detectado! (Score: {risk_score})")
                elif is_threat:
                    st.error(f"ALERTA DE SEGURANÇA: Ameaça detetada. Score de Risco: {risk_score}")
                else:
                    st.success(f"Transação Segura / Baixo Risco. (Score: {risk_score})")

                st.write("Detalhes técnicos da análise:")
                st.json(result)

                st.session_state.historico_transacoes.append({
                    "user_id": int(user_id),
                    "amount_crypto": float(amount_crypto),
                    "ip_address": str(ip_address),
                    "failed_attempts": int(failed_attempts),
                    "is_vpn_used": bool(is_vpn_used),
                    "risk_score": risk_score,
                    "is_threat": is_threat,
                    "estado": "Anómala" if is_threat else "Segura",
                    "severity": severity,
                    "latencia_ms": latencia_ms
                })
            else:
                st.error(f"Erro da API ({response.status_code}): {response.text}")
        except requests.exceptions.ConnectionError:
            st.error("Não foi possível ligar à API. Certifica-te de que o FastAPI está a correr.")
        except requests.exceptions.Timeout:
            st.error("Tempo limite excedido ao comunicar com a API do CryptoGuard.")
        except requests.exceptions.RequestException as exc:
            st.error(f"Erro ao comunicar com a API do CryptoGuard: {exc}")

st.markdown("---")
st.subheader("Evolucao do Risco em Tempo Real")

if st.session_state.historico_transacoes:
    df_historico = pd.DataFrame(st.session_state.historico_transacoes)
    st.line_chart(df_historico["risk_score"])
    st.markdown("#### Histórico de transaçoes Inspecionadas")
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        if "severity" in df_historico.columns:
            severidades = ["Todas"] + list(df_historico["severity"].unique())
            filtros_sev = st.selectbox("Filtrar por Severidade", severidades)
            if filtros_sev != "Todas":
                df_historico = df_historico[df_historico["severity"] == filtros_sev]
    with col_f2:
        pesquisa_id = st.text_input("Pesquisar por User ID", "")
        if pesquisa_id:
            df_historico = df_historico[df_historico["user_id"].astype(str).str.contains(pesquisa_id)]
    st.dataframe(df_historico, use_container_width=True)

    st.markdown("---")
    st.subheader("Exportar Dados de Auditoria")

    csv_data = df_historico.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="Descarregar Histórico Filtrado (CSV)", 
        data=csv_data,
        file_name="relatorio_auditoria_soc.csv",
        mime="text/csv",
        help="Clica para descarregar os dados visíveis na tabela atual."
    )

    if total_transacoes > 0 and "severity" in df_historico.columns:
        st.markdown("---")
        st.subheader("Distribuição por Nível de Severidade")

        df_sev = df_historico["severity"].value_counts().reset_index()
        df_sev.columns = ["severity", "count"]

        chart_sev = alt.Chart(df_sev).mark_bar(size=50).encode(
            x=alt.X('severity:N', title='Nível de Severidade', sort=['Crítico', 'Médio', 'Baixo']),
            y=alt.Y('count:Q', title='Quantidade'),
            color=alt.Color(
                'severity:N',
                scale=alt.Scale(
                    domain=['Crítico', 'Médio', 'Baixo'],
                    range=['#ff4b4b', "#fffb02", '#1f77b4']
                ),
                legend=None
            )
        ).properties(
            height=200
        )

        st.altair_chart(chart_sev, use_container_width=True)


    if total_transacoes > 0 and "ip_address" in df_historico.columns:
        st.markdown("---")
        st.subheader("Top IPs com Maior Incidência de Tráfego")
        df_ips = df_historico["ip_address"].value_counts().reset_index()
        df_ips.columns = ["ip_address", "count"]
        df_ips = df_ips.head(5)

        st.bar_chart(
            df_ips.set_index("ip_address"),
            use_container_width=True,
            color="#f00f0f",
        )
else:
    st.info("Ainda não existem transações registradas nesta sessão para gerar gráficos. Submete uma transação acima para começar.")

mock_logs = pd.DataFrame({
    "Timestamp": ["10:42:15", "10:41:02", "10:39:50", "10:35:12"],
    "User ID": [912, 404, 120, 885],
    "Montante": ["0.5 ETH", "14.2 BTC", "2.1 ETH", "0.8 BTC"],
    "IP": ["185.220.101.5", "192.168.0.12", "10.0.0.4", "45.154.225.88"],
    "Estado": ["Bloqueado (IA)", "Permitido", "Permitido", "Bloqueado (IA)"],
})

st.dataframe(mock_logs, use_container_width=True)
