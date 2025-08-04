from flask import Flask, render_template, jsonify, request
import logging
import time
from src.roteiro import gerar_roteiro
from src.video import gerar_video
from src.narracao import gerar_narracao
from src.edicao import editar_video
from src.postagem import postar_youtube, postar_tiktok

app = Flask(__name__)

# Configurar logging
logging.basicConfig(filename='logs/pipeline.log', level=logging.INFO, 
                    format='%(asctime)s - %(message)s')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/run_pipeline', methods=['POST'])
def run_pipeline():
    start_time = time.time()
    log = []
    
    try:
        # 1. Gerar roteiro
        roteiro = gerar_roteiro()
        log.append(f"Roteiro gerado: {roteiro['roteiro']}")
        logging.info(f"Roteiro gerado: {roteiro['roteiro']}")
        
        # 2. Gerar vídeo
        video = gerar_video(roteiro)
        log.append(f"Vídeo gerado: {video}")
        logging.info(f"Vídeo gerado: {video}")
        
        # 3. Gerar narração
        narracao = gerar_narracao(roteiro)
        log.append(f"Narração gerada: {narracao}")
        logging.info(f"Narração gerada: {narracao}")
        
        # 4. Editar vídeo
        video_final = editar_video(video, narracao)
        log.append(f"Vídeo editado: {video_final}")
        logging.info(f"Vídeo editado: {video_final}")
        
        # 5. Postar nas plataformas
        youtube_id = postar_youtube(video_final, roteiro['tema'])
        log.append(f"Vídeo postado no YouTube com ID: {youtube_id}")
        logging.info(f"Vídeo postado no YouTube com ID: {youtube_id}")
        
        postar_tiktok(video_final, roteiro['tema'])
        log.append(f"Vídeo postado no TikTok")
        logging.info(f"Vídeo postado no TikTok")
        
        log.append(f"Pipeline concluído em {time.time() - start_time:.2f} segundos")
        return jsonify({'status': 'success', 'log': log})
    
    except Exception as e:
        log.append(f"Erro: {str(e)}")
        logging.error(f"Erro no pipeline: {str(e)}")
        return jsonify({'status': 'error', 'log': log})

@app.route('/get_log', methods=['GET'])
def get_log():
    with open('logs/pipeline.log', 'r') as f:
        logs = f.readlines()
    return jsonify({'logs': logs[-10:]})  # Últimas 10 linhas

if __name__ == '__main__':
    app.run(debug=True)