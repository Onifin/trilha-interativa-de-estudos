from typing import Any
from jinja2.environment import Template
from jinja2 import FileSystemLoader, Environment
from services.agents import generate_agent

# 1. Defina a pasta onde estão os templates
file_loader: FileSystemLoader = FileSystemLoader(searchpath='app/prompts')
env: Environment = Environment(loader=file_loader)

# 2. Carregue o arquivo específico (o nome do arquivo dentro da pasta)
template: Template = env.get_template(name='narrador_trilha.j2')

system_prompt: str = template.render(assunto="algoritmos")

agente_narrador: Any = generate_agent(
    system_prompt=system_prompt,
    tools=[]
)  
