class Tarefa:
    """
    Classe que representa uma tarefa individual no aplicativo.
    
    Esta classe encapsula os dados e comportamentos básicos de uma tarefa,
    permitindo que ela seja instanciada, modificada e serializada para JSON.
    """
    
    def __init__(self, descricao: str, concluida: bool = False):
        """
        Inicializa uma nova tarefa com descrição e status de conclusão.
        
        Args:
            descricao (str): O texto descritivo da tarefa.
            concluida (bool, optional): Indica se a tarefa já foi feita. O padrão é False.
        """
        self.descricao = descricao
        self.concluida = concluida

    def to_dict(self) -> dict:
        """
        Converte a instância da tarefa para um dicionário Python.
        
        Útil para realizar a persistência em formatos estruturados como JSON.
        
        Returns:
            dict: Representação estruturada da tarefa.
        """
        return {
            "descricao": self.descricao,
            "concluida": self.concluida
        }

    @classmethod
    def from_dict(cls, dados: dict) -> "Tarefa":
        """
        Cria uma instância de Tarefa a partir de um dicionário.
        
        Args:
            dados (dict): Dicionário contendo as chaves 'descricao' e 'concluida'.
            
        Returns:
            Tarefa: Uma nova instância da classe Tarefa.
        """
        descricao = dados.get("descricao", "")
        concluida = dados.get("concluida", False)
        return cls(descricao, concluida)
