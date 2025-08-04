import time

def gerar_narracao(roteiro):
    print(f"Gerando narração para: {roteiro['roteiro']}")
    time.sleep(1)  # Simula tempo de narração
    return "narracao_temp.wav"  # Substituir por API de ElevenLabs/Murf.ai