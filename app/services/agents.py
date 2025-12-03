from typing import Any, Callable

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model

from dotenv import load_dotenv

load_dotenv()

def generate_agent(
    system_prompt: str = None,
    tools: list[Callable] | None = None
) -> Any: 
    model = init_chat_model("google_genai:gemini-2.5-flash-lite")
    agent = create_agent(
        model=model,
        system_prompt=system_prompt
    )

    return agent

# if __name__ == "__main__":
#     nivel_aluno = "iniciante"  # Defina o nível do aluno aqui
#     system_prompt = f"""Você é um agente professor que deve avaliar a resposta de um aluno de acordo com o seu nível de conhecimento. 

# O seu aluno é {nivel_aluno}. Você receberá a pergunta feita ao aluno, a resposta do aluno e uma lista de respostas esperadas, consideradas corretas.
# """
#     agent = generate_agent(system_prompt=system_prompt)
#     # Passar um dicionário com 'messages' como chave
#     response = agent.invoke({
#         "messages": [
#             {"role": "user", "content": "Pergunta: O que é uma função em matemática?\nResposta do aluno: Uma função é uma relação entre dois conjuntos onde cada elemento do primeiro conjunto está associado a exatamente um elemento do segundo conjunto.\nRespostas esperadas: 1. Uma função é uma relação que associa cada elemento de um conjunto a exatamente um elemento de outro conjunto.\n2. Em matemática, uma função é uma regra que atribui a cada elemento de um conjunto um único elemento de outro conjunto."}
#         ]
#     })
#     print(response)