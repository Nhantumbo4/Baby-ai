import random

TEMAS = [
    "gatinho aprendendo formas",
    "ursinho descobrindo cores",
    "elefante fazendo amigos",
    "coelho explorando a floresta",
]

def gerar_roteiro():
    tema = random.choice(TEMAS)
    personagem = tema.split()[0].capitalize()
    roteiro = f"Era uma vez um {personagem} chamado {personagem}. "
    roteiro += f"Ele estava {tema.split()[-1]} e aprendeu algo novo! "
    roteiro += f"Com muita alegria, {personagem} voltou para casa sorrindo. Fim!"
    return {"tema": tema, "roteiro": roteiro}