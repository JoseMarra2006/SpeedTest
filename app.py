import streamlit as st
import data.database as database
import network.network as network
import frontend.charts as charts

database.iniciar_banco()

st.set_page_config(page_title="Monitor de Rede", layout="wide")

st.title("Monitor de Rede")

if st.button("Realizar Medição", type="primary"):
    with st.spinner("Medindo velocidade e sinal... aguarde."):
        download, upload, ping, sinal = network.realizar_medicao_completa()
        database.salvar_medicao(download, upload, ping, sinal)
    st.success("Medição concluída com sucesso!")
    st.rerun()

df = database.obter_historico_mes_atual()

if df.empty:
    st.info("Nenhuma medição registrada neste mês. Clique em 'Realizar Medição' para começar.")
else:
    ultima = df.iloc[-1]

    st.subheader("Última Medição")
    st.plotly_chart(
        charts.criar_velocimetros(ultima["download"], ultima["upload"], ultima["ping"]),
        use_container_width=True,
    )

    st.subheader("Histórico do Mês")
    st.plotly_chart(
        charts.criar_grafico_historico(df),
        use_container_width=True,
    )

    st.subheader("Mapa de Sinal Wi-Fi")
    st.plotly_chart(
        charts.criar_mapa_calor(int(ultima["sinal"])),
        use_container_width=True,
    )
