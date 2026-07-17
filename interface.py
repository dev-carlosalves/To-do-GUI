import tkinter as tk
from tkinter import messagebox
from gerenciador import GerenciadorTarefas

class DialogoTexto(tk.Toplevel):
    """
    Uma janela modal de diálogo personalizada para inserção de texto.
    
    Substitui as caixas de diálogo genéricas do sistema por uma interface
    mais alinhada com o estilo do aplicativo.
    """
    
    def __init__(self, parent, titulo: str, prompt: str, valor_inicial: str = ""):
        super().__init__(parent)
        self.title(titulo)
        self.transient(parent)
        self.grab_set()
        
        # Centraliza a janela em relação ao pai
        largura = 400
        altura = 160
        x_pai = parent.winfo_rootx()
        y_pai = parent.winfo_rooty()
        largura_pai = parent.winfo_width()
        altura_pai = parent.winfo_height()
        
        x = x_pai + (largura_pai // 2) - (largura // 2)
        y = y_pai + (altura_pai // 2) - (altura // 2)
        self.geometry(f"{largura}x{altura}+{x}+{y}")
        self.resizable(False, False)
        self.configure(bg="#f5f6fa")
        
        self.resultado = None
        
        # Layout Principal
        container = tk.Frame(self, bg="#f5f6fa", padx=20, pady=15)
        container.pack(fill=tk.BOTH, expand=True)
        
        # Prompt
        lbl = tk.Label(
            container, 
            text=prompt, 
            font=("Segoe UI", 10), 
            bg="#f5f6fa", 
            fg="#2c3e50"
        )
        lbl.pack(anchor="w", pady=(0, 8))
        
        # Campo de Entrada
        self.entry = tk.Entry(
            container, 
            font=("Segoe UI", 11), 
            bd=1, 
            relief="solid", 
            highlightthickness=0
        )
        self.entry.insert(0, valor_inicial)
        self.entry.pack(fill=tk.X, pady=(0, 15))
        self.entry.focus_set()
        self.entry.selection_range(0, tk.END)
        
        # Frame de Botões
        btn_frame = tk.Frame(container, bg="#f5f6fa")
        btn_frame.pack(anchor="e")
        
        # Botão Confirmar
        btn_ok = tk.Button(
            btn_frame, 
            text="Confirmar", 
            font=("Segoe UI", 9, "bold"),
            bg="#2ecc71", 
            fg="white", 
            activebackground="#27ae60", 
            activeforeground="white", 
            relief="flat", 
            padx=15, 
            pady=5,
            cursor="hand2",
            command=self.on_ok
        )
        btn_ok.pack(side=tk.LEFT, padx=(0, 8))
        
        # Botão Cancelar
        btn_cancel = tk.Button(
            btn_frame, 
            text="Cancelar", 
            font=("Segoe UI", 9, "bold"),
            bg="#e74c3c", 
            fg="white", 
            activebackground="#c0392b", 
            activeforeground="white", 
            relief="flat", 
            padx=15, 
            pady=5,
            cursor="hand2",
            command=self.on_cancel
        )
        btn_cancel.pack(side=tk.LEFT)
        
        # Atalhos do Teclado
        self.bind("<Return>", lambda e: self.on_ok())
        self.bind("<Escape>", lambda e: self.on_cancel())
        
        # Bloqueia a execução do código pai até que esta janela seja fechada
        self.wait_window()

    def on_ok(self):
        self.resultado = self.entry.get().strip()
        self.destroy()

    def on_cancel(self):
        self.destroy()


class InterfaceGUI:
    """
    Classe responsável exclusiva pela renderização e comportamento
    da Interface Gráfica da aplicação To-Do GUI.
    """
    
    def __init__(self, root: tk.Tk, gerenciador: GerenciadorTarefas):
        """
        Inicializa a GUI principal.
        
        Args:
            root (tk.Tk): Janela raiz do Tkinter.
            gerenciador (GerenciadorTarefas): O gerenciador de lógica de tarefas.
        """
        self.root = root
        self.gerenciador = gerenciador
        
        # Configuração da Janela Principal
        self.root.title("To-Do GUI")
        self.root.geometry("680x480")
        self.root.minsize(600, 400)
        self.root.configure(bg="#f5f6fa")
        
        # Mapeamento do índice exibido na Listbox para o índice real na memória
        self.indices_exibidos = []
        
        self.criar_widgets()
        self.atualizar_lista()
        
        # Protocolo para salvar ao fechar a janela pelo 'X' nativo
        self.root.protocol("WM_DELETE_WINDOW", self.sair)

    def criar_widgets(self):
        """
        Cria e posiciona todos os componentes visuais na tela.
        """
        # --- CABEÇALHO ---
        self.header_frame = tk.Frame(self.root, bg="#2c3e50", height=60)
        self.header_frame.pack(fill=tk.X, side=tk.TOP)
        self.header_frame.pack_propagate(False) # Mantém a altura fixa de 60px
        
        self.title_label = tk.Label(
            self.header_frame, 
            text="To-Do GUI", 
            font=("Segoe UI", 16, "bold"), 
            bg="#2c3e50", 
            fg="white"
        )
        self.title_label.pack(expand=True)
        
        # --- PAINEL PRINCIPAL ---
        self.main_frame = tk.Frame(self.root, bg="#f5f6fa", padx=15, pady=15)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Coluna da Esquerda (Lista de Tarefas)
        self.lista_frame = tk.Frame(self.main_frame, bg="#f5f6fa")
        self.lista_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.scrollbar = tk.Scrollbar(self.lista_frame)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.listbox = tk.Listbox(
            self.lista_frame, 
            yscrollcommand=self.scrollbar.set, 
            font=("Segoe UI", 11), 
            selectbackground="#3498db", 
            selectforeground="white", 
            bd=1, 
            relief="solid",
            highlightthickness=0
        )
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.config(command=self.listbox.yview)
        
        # Eventos do mouse/teclado na lista
        self.listbox.bind("<Double-Button-1>", lambda e: self.concluir_tarefa())
        
        # Coluna da Direita (Ações/Botões)
        self.botoes_frame = tk.Frame(self.main_frame, bg="#f5f6fa", width=150)
        self.botoes_frame.pack(side=tk.RIGHT, fill=tk.Y)
        self.botoes_frame.pack_propagate(False)
        
        # Definição e empacotamento dos botões com estilos modernos
        self.criar_botoes()
        
        # --- BARRA DE STATUS INFERIOR ---
        self.status_frame = tk.Frame(self.root, bg="#ecf0f1", bd=1, relief=tk.SUNKEN)
        self.status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = tk.Label(
            self.status_frame, 
            text="Pronto", 
            font=("Segoe UI", 9), 
            bg="#ecf0f1", 
            fg="#7f8c8d", 
            anchor="w", 
            padx=10, 
            pady=3
        )
        self.status_label.pack(fill=tk.X)

    def criar_botoes(self):
        """
        Define o design e empacota os botões de ação na coluna lateral.
        """
        botoes = [
            ("Adicionar", "#2ecc71", "#27ae60", self.adicionar_tarefa),
            ("Editar", "#f39c12", "#d35400", self.editar_tarefa),
            ("Concluir", "#1abc9c", "#16a085", self.concluir_tarefa),
            ("Remover", "#e74c3c", "#c0392b", self.remover_tarefa),
            ("Pesquisar", "#3498db", "#2980b9", self.pesquisar_tarefa),
            ("Atualizar", "#9b59b6", "#8e44ad", self.atualizar_visualizacao),
            ("Salvar", "#34495e", "#2c3e50", self.salvar_dados),
            ("Sair", "#7f8c8d", "#626f70", self.sair)
        ]
        
        for texto, bg, bg_active, comando in botoes:
            btn = tk.Button(
                self.botoes_frame, 
                text=texto, 
                font=("Segoe UI", 10, "bold"),
                bg=bg, 
                fg="white", 
                activebackground=bg_active, 
                activeforeground="white", 
                relief="flat",
                cursor="hand2", 
                pady=6,
                command=comando
            )
            btn.pack(fill=tk.X, pady=(0, 8))

    def atualizar_lista(self, tarefas_para_exibir=None):
        """
        Atualiza a Listbox com base em uma lista opcional de tarefas fornecida.
        
        Caso nenhuma lista seja passada, exibe todas as tarefas do gerenciador.
        """
        self.listbox.delete(0, tk.END)
        self.indices_exibidos.clear()
        
        if tarefas_para_exibir is None:
            # Padrão: exibir todas as tarefas estruturadas
            tarefas_para_exibir = list(enumerate(self.gerenciador.tarefas))
            
        for indice_original, tarefa in tarefas_para_exibir:
            marcador = "☑" if tarefa.concluida else "☐"
            linha = f" {marcador}   {tarefa.descricao}"
            self.listbox.insert(tk.END, linha)
            self.indices_exibidos.append(indice_original)
            
        # Atualiza a barra de status
        total_tarefas = len(self.gerenciador.tarefas)
        exibidas = len(self.indices_exibidos)
        
        if total_tarefas == 0:
            self.atualizar_status("Nenhuma tarefa cadastrada. Use 'Adicionar'.")
        else:
            self.atualizar_status(f"Exibindo {exibidas} de {total_tarefas} tarefa(s) cadastrada(s).")

    def atualizar_status(self, mensagem: str):
        """
        Modifica o texto exibido na barra de status inferior.
        """
        self.status_label.config(text=mensagem)

    def obter_indice_selecionado(self) -> int:
        """
        Retorna o índice mapeado da tarefa selecionada ou exibe aviso se nada estiver selecionado.
        """
        selecionado = self.listbox.curselection()
        if not selecionado:
            messagebox.showwarning(
                "Nenhuma Seleção", 
                "Por favor, selecione uma tarefa na lista antes de realizar esta ação."
            )
            return -1
        # Mapeia o índice visual para o índice original
        return self.indices_exibidos[selecionado[0]]

    def obter_descricao_valida(self, titulo: str, prompt: str, valor_inicial: str = "") -> str:
        """
        Abre o diálogo de inserção e garante que uma descrição não vazia seja fornecida.
        
        Caso o usuário cancele, retorna None.
        """
        while True:
            dialogo = DialogoTexto(self.root, titulo, prompt, valor_inicial)
            if dialogo.resultado is None:
                return None  # Usuário cancelou a operação
            
            if dialogo.resultado.strip():
                return dialogo.resultado.strip()
            
            messagebox.showwarning(
                "Descrição Inválida", 
                "A descrição da tarefa não pode ser vazia ou conter apenas espaços em branco. Digite novamente."
            )

    # --- AÇÕES DOS BOTÕES ---

    def adicionar_tarefa(self):
        """
        Solicita a descrição e adiciona uma nova tarefa ao gerenciador.
        """
        descricao = self.obter_descricao_valida(
            "Adicionar Tarefa", 
            "Escreva a descrição da nova tarefa:"
        )
        if descricao is not None:
            self.gerenciador.adicionar(descricao)
            self.atualizar_lista()
            self.atualizar_status(f"Tarefa '{descricao}' adicionada com sucesso.")

    def editar_tarefa(self):
        """
        Edita a descrição da tarefa selecionada.
        """
        indice = self.obter_indice_selecionado()
        if indice == -1:
            return
            
        tarefa_atual = self.gerenciador.tarefas[indice]
        nova_descricao = self.obter_descricao_valida(
            "Editar Tarefa", 
            "Altere a descrição da tarefa selecionada:", 
            tarefa_atual.descricao
        )
        
        if nova_descricao is not None:
            self.gerenciador.editar(indice, nova_descricao)
            self.atualizar_lista()
            self.atualizar_status(f"Tarefa editada com sucesso para '{nova_descricao}'.")

    def concluir_tarefa(self):
        """
        Conclui a tarefa selecionada.
        """
        indice = self.obter_indice_selecionado()
        if indice == -1:
            return
            
        tarefa = self.gerenciador.tarefas[indice]
        if tarefa.concluida:
            messagebox.showinfo("Informação", "Esta tarefa já está marcada como concluída.")
            return
            
        self.gerenciador.concluir(indice)
        self.atualizar_lista()
        self.atualizar_status(f"Tarefa '{tarefa.descricao}' concluída!")

    def remover_tarefa(self):
        """
        Remove a tarefa selecionada, solicitando confirmação de segurança.
        """
        indice = self.obter_indice_selecionado()
        if indice == -1:
            return
            
        tarefa = self.gerenciador.tarefas[indice]
        confirmar = messagebox.askyesno(
            "Confirmar Remoção", 
            f"Deseja realmente remover esta tarefa?\n\n'{tarefa.descricao}'"
        )
        
        if confirmar:
            self.gerenciador.remover(indice)
            self.atualizar_lista()
            self.atualizar_status("Tarefa removida com sucesso.")

    def pesquisar_tarefa(self):
        """
        Pesquisa tarefas contendo um termo de busca e atualiza a exibição.
        """
        dialogo = DialogoTexto(
            self.root, 
            "Pesquisar Tarefas", 
            "Digite o termo de texto para pesquisa:"
        )
        termo = dialogo.resultado
        
        if termo is not None:
            if not termo.strip():
                messagebox.showwarning("Aviso", "O termo de pesquisa não pode ser vazio.")
                return
                
            resultados = self.gerenciador.pesquisar(termo)
            if not resultados:
                messagebox.showinfo(
                    "Pesquisa Concluída", 
                    f"Nenhuma tarefa contendo '{termo}' foi encontrada."
                )
                self.atualizar_status(f"Sem resultados para a busca: '{termo}'")
            else:
                self.atualizar_lista(resultados)
                self.atualizar_status(
                    f"Resultados para '{termo}': {len(resultados)} correspondência(s) encontrada(s)."
                )

    def atualizar_visualizacao(self):
        """
        Restaura a exibição de todas as tarefas cadastradas.
        """
        self.atualizar_lista()
        self.atualizar_status("Visualização atualizada com todas as tarefas.")

    def salvar_dados(self):
        """
        Salva explicitamente as tarefas no arquivo JSON (como salvamento manual).
        """
        self.gerenciador.salvar_tarefas()
        messagebox.showinfo("Sucesso", "Todas as tarefas foram salvas com sucesso no arquivo tarefas.json.")
        self.atualizar_status("Tarefas salvas em tarefas.json manualmente.")

    def sair(self):
        """
        Salva as tarefas automaticamente e finaliza o aplicativo de forma limpa.
        """
        self.gerenciador.salvar_tarefas()
        self.root.destroy()
