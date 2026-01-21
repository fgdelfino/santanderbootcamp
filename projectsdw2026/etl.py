import pandas as pd
from groq import Groq


#Extração
movies = pd.read_csv('HBO_Content.csv').to_dict(orient='records')
for movie in movies:
    movie['comments'] = ''


#Transformação e Enriquecimento com IA
client = Groq(api_key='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')
def generate_ai_review(movie):
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Você é um crítico de cinema especializado em resenhas concisas."},
            {"role": "user", "content": f"Escreva uma resenha curta e envolvente para o filme '{movie['title']}' (máximo de 100 caracteres)."}
        ],
        temperature=1,
        max_completion_tokens=200,
        top_p=1,
        stream=True
    )
    
    review = ""
    for chunk in completion:
        review += chunk.choices[0].delta.content or ""
    return review.strip()

for movie in movies:
    review = generate_ai_review(movie)
    print(f"Resenha para {movie['title']}: {review}")
    movie['comments'] = review


#Load(Carregamento)
def update_movie(movies_list):
    df = pd.DataFrame(movies_list)
    df.to_csv('HBO_Content.csv', index=False)
    return True

success = update_movie(movies)
print(f"Atualização do CSV {'bem-sucedida' if success else 'falhou'}")
