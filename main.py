import tkinter as tk
from gerenciador import GerenciadorTarefas
from interface import InterfaceGUI

def main():
    """
    Função principal que atua como ponto de entrada do aplicativo To-Do GUI.
    
    Instancia a classe de lógica de negócios (GerenciadorTarefas) e, em seguida,
    cria a janela raiz do Tkinter para inicializar a interface do usuário (InterfaceGUI).
    """
    # 1. Instancia o gerenciador de tarefas (faz a leitura automática do tarefas.json)
    gerenciador = GerenciadorTarefas("tarefas.json")
    
    # 2. Cria a janela raiz do Tkinter
    root = tk.Tk()
    
    # 3. Inicializa a interface gráfica passando a janela raiz e o gerenciador
    InterfaceGUI(root, gerenciador)
    
    # 4. Inicia o loop principal de eventos do Tkinter
    root.mainloop()

if __name__ == "__main__":
    main()
