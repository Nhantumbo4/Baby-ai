import time

def gerar_video(roteiro):
    print(f"Gerando vídeo para: {roteiro['tema']}")
    time.sleep(2)  # Simula tempo de geração
    return "video_temp.mp4"  # Substituir por API de Runway/Stable Diffusion