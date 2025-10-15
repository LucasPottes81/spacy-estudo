# Projeto de Análise de Texto com spaCy

Este é um projeto simples em Python para demonstrar as funcionalidades básicas da biblioteca `spaCy`.

## Pré-requisitos

Garanta que você tenha o **Python 3.8 ou superior** instalado.

## 🚀 Como Instalar e Rodar

### 1. Baixe os Arquivos

Baixe os arquivos do projeto para uma pasta no seu computador e abra um terminal nessa pasta.

### 2. Crie e Ative um Ambiente Virtual

```bash
# 1. Crie o ambiente
python -m venv venv

# 2. Ative o ambiente (use o comando para o seu sistema)
# Windows: .\venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
```

### 3. Instale o spaCy

Com o ambiente `(venv)` ativado, instale a biblioteca `spacy`:

```bash
pip install spacy
```

### 4. Baixe o Modelo de Linguagem

O script precisa do modelo de português para funcionar. Baixe-o com o comando:

```bash
python -m spacy download pt_core_news_lg
```

### 5. Execute o Script

```bash
python pratica-spacy.py
```

Se tudo correu bem, você verá a análise do texto no seu terminal.
