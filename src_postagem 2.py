from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from oauth2client.client import GoogleCredentials
import time

def postar_youtube(video_path, tema):
    try:
        credentials = GoogleCredentials.get_application_default()
        youtube = build('youtube', 'v3', credentials=credentials)
        request = youtube.videos().insert(
            part="snippet,status",
            body={
                "snippet": {
                    "title": f"Aventura Infantil: {tema.capitalize()} 🌈",
                    "description": f"Uma história divertida para bebês sobre {tema}! ✨ #crianças #desenhoanimado",
                    "tags": ["crianças", "desenho animado", "história infantil", "bebês"],
                    "categoryId": "24"  # Entretenimento
                },
                "status": {
                    "privacyStatus": "public",
                    "madeForKids": True
                }
            },
            media_body=MediaFileUpload(video_path)
        )
        response = request.execute()
        return response['id']
    except Exception as e:
        print(f"Erro ao postar no YouTube: {e}")
        return None

def postar_tiktok(video_path, tema):
    print(f"Postando no TikTok: {tema.capitalize()} com vídeo {video_path}")
    time.sleep(1)  # Simula postagem; substituir por TikTok API
    return "tiktok_post_id"  # Simulado