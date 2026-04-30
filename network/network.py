import speedtest
import subprocess
import re

def medir_velocidade():
    st = speedtest.Speedtest()
    st.get_best_server()
    download = st.download() / 1_000_000
    upload = st.upload() / 1_000_000
    ping = st.results.ping
    return download, upload, ping

def obter_sinal_wifi():
    try:
        saida = subprocess.check_output(
            ["netsh", "wlan", "show", "interfaces"],
            encoding="utf-8",
            stderr=subprocess.DEVNULL
        )
        match = re.search(r"(?:Sinal|Signal)\s*:\s*(\d+)%", saida)
        if not match:
            return 100
        return int(match.group(1))
    except Exception:
        return 100

def realizar_medicao_completa():
    download, upload, ping = medir_velocidade()
    sinal = obter_sinal_wifi()
    return download, upload, ping, sinal
