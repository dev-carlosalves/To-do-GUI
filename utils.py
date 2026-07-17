import json
import os

def carregar_json(caminho_arquivo: str) -> list:
    """
    Carrega uma lista de dados a partir de um arquivo JSON de forma segura.
    
    Caso o arquivo não exista ou esteja corrompido/vazio, ele será
    inicializado automaticamente com uma lista vazia `[]` e retornará `[]`.
    
    Args:
        caminho_arquivo (str): Caminho do arquivo JSON a ser carregado.
        
    Returns:
        list: Lista contendo os dados carregados ou uma lista vazia em caso de erro/arquivo inexistente.
    """
    if not os.path.exists(caminho_arquivo):
        salvar_json(caminho_arquivo, [])
        return []
    
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()
            if not conteudo:
                # Arquivo existe mas está vazio
                salvar_json(caminho_arquivo, [])
                return []
            
            dados = json.loads(conteudo)
            if isinstance(dados, list):
                return dados
            else:
                # Caso a raiz do JSON não seja uma lista, reinicializa para segurança do fluxo
                salvar_json(caminho_arquivo, [])
                return []
    except (json.JSONDecodeError, IOError):
        # Em caso de JSON inválido ou falha de leitura, reinicia de forma segura
        salvar_json(caminho_arquivo, [])
        return []


def salvar_json(caminho_arquivo: str, dados: list) -> None:
    """
    Salva uma lista de dados estruturados em um arquivo JSON.
    
    O arquivo será salvo com recuo (indentação) de 4 espaços e suporte
    a caracteres especiais e acentuações (ensure_ascii=False).
    
    Args:
        caminho_arquivo (str): Caminho do arquivo JSON de destino.
        dados (list): Lista de dicionários a ser gravada no arquivo.
    """
    try:
        with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f"Erro ao salvar arquivo JSON em {caminho_arquivo}: {e}")
