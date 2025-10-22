# importações
import os
from dotenv import load_dotenv
from scraper import fetch_website_contents
from openai import OpenAI

load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')

# Verifique a chave

if not api_key:
    print("Nenhuma chave de API foi encontrada - por favor, vá até o notebook de solução de problemas nesta pasta para identificar e corrigir!")
elif not api_key.startswith("sk-proj-"):
    print("Uma chave de API foi encontrada, mas ela não começa com sk-proj-; verifique se você está usando a chave correta - consulte o notebook de solução de problemas")
elif api_key.strip() != api_key:
    print("Uma chave de API foi encontrada, mas parece que ela pode ter caracteres de espaço ou tab no início ou no fim - remova-os, por favor - consulte o notebook de solução de problemas")
else:
    print("Chave de API encontrada e, até aqui, parece tudo certo!")

# message = "Olá, GPT! Esta é minha primeira mensagem para você! Oi!"
# messages = [{"role": "user", "content": message}]
# messages

openai = OpenAI()
# response = openai.chat.completions.create(model="gpt-5-nano", messages=messages)
# response.choices[0].message.content

# san = fetch_website_contents("https://santclear.santsoft.com")
# print(san)

# messages = [
#     {"role": "system", "content": "Você é um assistente prestativo"},
#     {"role": "user", "content": "Quanto é 2 + 2?"}
# ]
# response = openai.chat.completions.create(model="gpt-5-nano", messages=messages)
# print(response.choices[0].message.content)


# # Prompt de sistema

system_prompt = """
Você é um assistente sarcástico que analisa o conteúdo de um site,
e fornece um resumo curto, sarcástico e bem-humorado, ignorando textos que possam estar relacionados à navegação.
Responda em markdown. Não coloque o markdown dentro de um bloco de código - responda apenas com o markdown.
"""

# Prompt de usuário

user_prompt_prefix = """
Aqui está o conteúdo de um site.
Forneça um resumo curto deste site.
Se ele incluir notícias ou anúncios, então resuma-os também.
"""

def messages_for(website):
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt_prefix + website}
    ]

# print(messages_for(san))

def summarize(url):
    website = fetch_website_contents(url)
    response = openai.chat.completions.create(
        model = "gpt-5-mini",
        messages = messages_for(website)
    )
    return response.choices[0].message.content

# summarize("https://santclear.santsoft.com")

def display_summary(url):
    summary = summarize(url)
    print(summary)

display_summary("https://santclear.santsoft.com")