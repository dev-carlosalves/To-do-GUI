# To-Do GUI

Uma aplicação desktop moderna e organizada para o gerenciamento de tarefas pessoais. Este projeto é o **14º e último projeto** da trilha de desenvolvimento em Python, consolidando conhecimentos avançados de lógica, Programação Orientada a Objetos (POO), persistência de dados em arquivos JSON e construção de interfaces gráficas.

---

## Descrição

O **To-Do GUI** é um gerenciador de tarefas intuitivo com interface gráfica integrada. Ele foi projetado usando um padrão de arquitetura modularizado (inspirado em MVC) para separar completamente as responsabilidades da interface gráfica das responsabilidades da lógica de manipulação e persistência de dados. 

As tarefas são carregadas automaticamente ao iniciar o programa e salvas ao sair, além de persistirem em tempo real a cada alteração em um arquivo JSON local.

---

## Funcionalidades

- **Cadastro de Tarefas:** Insira novas tarefas através de uma caixa de diálogo elegante e intuitiva.
- **Edição:** Altere o texto de tarefas previamente criadas.
- **Remoção:** Delete tarefas indesejadas, contando com confirmação prévia para evitar exclusões acidentais.
- **Pesquisa:** Filtre tarefas facilmente por palavras-chave relevantes.
- **Conclusão:** Marque tarefas realizadas com indicadores visuais claros (`☐` para pendentes e `☑` para concluídas).
- **Persistência em JSON:** Gravação estruturada em formato de arquivo JSON com recuo e codificação corretos.
- **Interface Gráfica:** Ambiente visual limpo, com botões coloridos de estilo plano, barra de rolagem e barra de status responsiva.

---

## Tecnologias

- **Python 3** (Linguagem principal)
- **Tkinter** (Interface gráfica nativa do Python)
- **JSON** (Mecanismo de persistência de dados)

---

## Como Executar

Certifique-se de que possui o Python 3 instalado no seu computador. Abra o terminal na raiz do projeto e execute:

```bash
python main.py
```

*Nenhuma biblioteca externa é necessária, pois o projeto utiliza apenas pacotes padrão do Python.*

---

## Estrutura do Projeto

O projeto foi dividido em módulos com responsabilidades únicas:

```
ToDo-GUI/
├── main.py            # Ponto de entrada e inicialização do sistema
├── tarefa.py          # Modelo de dados da tarefa (Classe Tarefa)
├── gerenciador.py     # Controlador lógico das tarefas (Classe GerenciadorTarefas)
├── interface.py       # Exibição e comportamento visual (Classes InterfaceGUI e DialogoTexto)
├── utils.py           # Funções de suporte de leitura e escrita do JSON
├── tarefas.json       # Arquivo de persistência física das tarefas
├── README.md          # Documentação do projeto
├── .gitignore         # Configuração de arquivos ignorados no repositório
└── LICENSE            # Licença padrão MIT do repositório
```

---

## Conceitos Praticados

Este projeto consolida todos os tópicos abordados ao longo da trilha educacional:

1. **Lógica de Programação:** Estruturas condicionais, laços de repetição e manipulação de listas.
2. **Modularização:** Organização da aplicação em múltiplos arquivos independentes, facilitando a legibilidade e manutenção.
3. **Programação Orientada a Objetos (POO):** Uso estruturado de classes (`Tarefa`, `GerenciadorTarefas`, `InterfaceGUI`), encapsulamento de atributos, métodos de instância, métodos de classe e injeção de dependências.
4. **Interface Gráfica com Eventos:** Uso avançado de Tkinter (Frames, Listbox, Scrollbars, Dialogs customizados), vinculação de atalhos e manipulação de eventos de teclado e mouse.
5. **Persistência de Dados:** Serialização/deserialização manual e leitura/gravação segura de arquivos em formato JSON utilizando tratamento de exceções (`try-except`).
6. **Organização de Projetos de Portfólio:** Criação de documentação profissional, gerenciamento de arquivos de licença e gitignore.
