# Sistema de Triagem Clínica (Árvore Binária de Busca)

Aplicação de linha de comando (CLI) desenvolvida em Python para gerenciar o fluxo de atendimento clínico de pacientes — da recepção até a alta médica — utilizando uma **Árvore Binária de Busca (BST)** implementada do zero em memória, indexada pelo CPF.

Projeto desenvolvido para a disciplina de **Estrutura de Dados** do curso de **Engenharia de Software** (UniCatólica — Palmas, TO).

---

## Funcionalidades

O sistema opera através de um menu interativo no terminal dividido em cinco etapas clínicas:

1. **Cadastrar Paciente (Recepção):** registra nome, idade e telefone vinculados a um CPF único, bloqueando cadastros duplicados antes da inserção na árvore.
2. **Pré-Consulta (Triagem):** localiza o paciente pelo CPF e registra os sinais vitais e queixas iniciais (peso, altura, pressão arterial, temperatura e sintomas).
3. **Consulta Médica:** exibe o histórico da triagem ao médico e anexa anamnese, diagnóstico e prescrição ao mesmo objeto do paciente na árvore.
4. **Consultar Prontuário:** recupera e exibe todos os dados cadastrais, vitais e clínicos do paciente.
5. **Dar Alta (Remover Paciente):** remove o registro da Árvore Binária de Busca mantendo a integridade dos ponteiros nos três cenários estruturais:
   * Remoção de nó folha (sem filhos).
   * Remoção de nó com apenas um filho (esquerda ou direita).
   * Remoção de nó com dois filhos (substituição pelo sucessor *in-order* via menor valor da subárvore direita).

---

## Estrutura do Projeto

```text
sistema-triagem/
├── main.py          # Menu interativo (CLI) e regras de fluxo do atendimento
├── binary_tree.py   # Implementação da Árvore Binária de Busca (inserção, busca e remoção)
├── patient.py       # Classe Patient com atributos cadastrais, de triagem e consulta
├── .gitignore       # Exclusão de cache do Python (__pycache__)
├── LICENSE          # Licença Apache-2.0
└── README.md        # Documentação do projeto
```

---

## Como Executar

O projeto utiliza apenas a biblioteca padrão do **Python 3** (não requer instalação de pacotes externos).

1. Clone o repositório:
   ```bash
   git clone [https://github.com/Gabriel-Arraes/sistema-triagem.git](https://github.com/Gabriel-Arraes/sistema-triagem.git)
   cd sistema-triagem
   ```

2. Execute a aplicação:
   ```bash
   python main.py
   ```

---

## Autor

**Gabriel Lima Arraes**  
Graduando em Engenharia de Software — Centro Universitário Católico do Tocantins (UniCatólica)  
GitHub: [@Gabriel-Arraes](https://github.com/Gabriel-Arraes)