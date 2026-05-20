import pandas as pd
import json

from google import genai
from google.genai import types

df = pd.read_csv('usuarios.csv')

client = genai.Client(api_key="COLOQUE SUA CHAVE DE API DO GEMINI AQUI ")

usuarios_final = []

# Percorre usuários
for _, usuario in df.iterrows():

    usuario = usuario.to_dict()

    prompt = f"""
    Analise esse usuário e diga:
    - o que pode melhorar
    - próximos passos

    Nome: {usuario['nome']}
    Área: {usuario['area']}
    Nível: {usuario['nivel']}
    Dificuldade: {usuario['dificuldade']}

    Máximo 350 caracteres.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",

        config=types.GenerateContentConfig(
            system_instruction="""
            Você é um professor de TI especialista
            em desenvolvimento de carreira.
            """
        ),

        contents=prompt
    )

    usuario["mensagem_ia"] = response.text

    usuarios_final.append(usuario)

# Exporta JSON
with open("usuarios.json", "w", encoding="utf-8") as arquivo:

    json.dump(
        usuarios_final,
        arquivo,
        ensure_ascii=False,
        indent=4
    )

print("Arquivo JSON criado.")