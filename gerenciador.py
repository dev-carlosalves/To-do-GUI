from tarefa import Tarefa
from utils import carregar_json, salvar_json

class GerenciadorTarefas:
    """
    Classe responsável pela lógica de negócios da lista de tarefas.
    
    Gerencia uma coleção interna de objetos Tarefa, executando operações
    de adição, edição, remoção, conclusão e pesquisa de tarefas, bem
    como a persistência destas no formato JSON.
    """
    
    def __init__(self, caminho_arquivo: str = "tarefas.json"):
        """
        Inicializa o gerenciador e carrega as tarefas salvas.
        
        Args:
            caminho_arquivo (str, optional): O arquivo JSON para persistência. O padrão é 'tarefas.json'.
        """
        self.caminho_arquivo = caminho_arquivo
        self.tarefas = []
        self.carregar_tarefas()

    def carregar_tarefas(self) -> None:
        """
        Carrega as tarefas estruturadas do arquivo JSON e popula a lista interna.
        """
        dados_json = carregar_json(self.caminho_arquivo)
        self.tarefas = [Tarefa.from_dict(d) for d in dados_json]

    def salvar_tarefas(self) -> None:
        """
        Serializa as tarefas atuais e as grava no arquivo JSON.
        """
        dados_json = [t.to_dict() for t in self.tarefas]
        salvar_json(self.caminho_arquivo, dados_json)

    def adicionar(self, descricao: str) -> None:
        """
        Adiciona uma nova tarefa pendente à lista e salva no JSON.
        
        Args:
            descricao (str): Descrição da nova tarefa.
        """
        # Validação de segurança básica na camada de lógica
        descricao_limpa = descricao.strip()
        if not descricao_limpa:
            raise ValueError("A descrição da tarefa não pode estar vazia.")
            
        nova_tarefa = Tarefa(descricao_limpa)
        self.tarefas.append(nova_tarefa)
        self.salvar_tarefas()

    def remover(self, indice: int) -> None:
        """
        Remove uma tarefa da lista com base no índice e salva.
        
        Args:
            indice (int): Índice da tarefa na lista interna.
        """
        if 0 <= indice < len(self.tarefas):
            self.tarefas.pop(indice)
            self.salvar_tarefas()
        else:
            raise IndexError("Índice de tarefa para remoção é inválido.")

    def editar(self, indice: int, nova_descricao: str) -> None:
        """
        Edita a descrição de uma tarefa existente e salva.
        
        Args:
            indice (int): Índice da tarefa na lista interna.
            nova_descricao (str): Nova descrição da tarefa.
        """
        nova_descricao_limpa = nova_descricao.strip()
        if not nova_descricao_limpa:
            raise ValueError("A descrição editada da tarefa não pode estar vazia.")
            
        if 0 <= indice < len(self.tarefas):
            self.tarefas[indice].descricao = nova_descricao_limpa
            self.salvar_tarefas()
        else:
            raise IndexError("Índice de tarefa para edição é inválido.")

    def concluir(self, indice: int) -> None:
        """
        Marca uma tarefa existente como concluída e salva.
        
        Args:
            indice (int): Índice da tarefa na lista interna.
        """
        if 0 <= indice < len(self.tarefas):
            self.tarefas[indice].concluida = True
            self.salvar_tarefas()
        else:
            raise IndexError("Índice de tarefa para conclusão é inválido.")

    def pesquisar(self, termo: str) -> list:
        """
        Pesquisa tarefas contendo o termo indicado na descrição.
        
        A busca ignora maiúsculas e minúsculas e espaços em branco extras.
        
        Args:
            termo (str): Termo de busca.
            
        Returns:
            list[tuple[int, Tarefa]]: Uma lista de tuplas contendo o índice original
            da tarefa e o objeto Tarefa correspondente.
        """
        termo_limpo = termo.lower().strip()
        resultados = []
        for indice, tarefa in enumerate(self.tarefas):
            if termo_limpo in tarefa.descricao.lower():
                resultados.append((indice, tarefa))
        return resultados
