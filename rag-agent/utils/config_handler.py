"""
yaml配置文件
"""

import yaml
from utils.path_tool import get_abs_path

def load_rag_cinfig(config_path:str = get_abs_path("config/rag.yml"), encoding: str="utf-8") -> dict:
    with open(config_path, 'r', encoding='utf-8') as file:
        config = yaml.load(file, Loader=yaml.FullLoader)
    return config

def load_chroma_cinfig(config_path:str = get_abs_path("config/chroma.yml"), encoding: str="utf-8") -> dict:
    with open(config_path, 'r', encoding='utf-8') as file:
        config = yaml.load(file, Loader=yaml.FullLoader)
    return config

def load_prompts_cinfig(config_path:str = get_abs_path("config/prompts.yml"), encoding: str="utf-8") -> dict:
    with open(config_path, 'r', encoding='utf-8') as file:
        config = yaml.load(file, Loader=yaml.FullLoader)
    return config

def load_agent_cinfig(config_path:str = get_abs_path("config/agent.yml"), encoding: str="utf-8") -> dict:
    with open(config_path, 'r', encoding='utf-8') as file:
        config = yaml.load(file, Loader=yaml.FullLoader)
    return config


rag_conf = load_rag_cinfig()
chroma_conf = load_chroma_cinfig()
prompts_conf = load_prompts_cinfig()
agent_conf = load_agent_cinfig()

if __name__ == "__main__":
    print(agent_conf["chat_model_name"])