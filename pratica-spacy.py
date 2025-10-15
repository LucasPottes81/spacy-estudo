
# --- Bloco 1: Configuração Inicial ---

# Importa a biblioteca spaCy, que nos dá acesso a todas as ferramentas de PLN.
import spacy

# Carrega o modelo de linguagem pré-treinado para português.
# "pt" = português
# "core" = modelo principal (para tarefas comuns como POS tagging, NER, etc.)
# "news" = treinado em textos de notícias
# "lg" = large (grande), o modelo mais preciso.
# A variável "nlp" é uma convenção e se torna o nosso objeto principal para processar textos.
print("Carregando modelo de linguagem...")
nlp = spacy.load("pt_core_news_lg")
print("Modelo carregado com sucesso!")


# --- Bloco 2: Processamento do Texto ---

# Define a string de texto que queremos analisar.
texto = "O que a vida quer da gente é coragem. A coragem de ser quem a gente é."

# Passa o texto para o objeto "nlp". O spaCy processa o texto e retorna um objeto "doc" (documento).
# O objeto "doc" não é apenas o texto, ele contém toda a análise: tokens, sentenças, classes gramaticais, etc.
doc = nlp(texto)


# --- Bloco 3: Primeira Análise (Tokens do Documento Inteiro) ---

print("\n--- Análise de Tokens ---")

# Acessa o texto original contido no objeto "doc".
print(f"texto: {doc.text}")
print(f"\n Tokens e suas classes gramaticais:")

# Inicia um loop "for" que itera sobre cada token (palavra, pontuação) dentro do objeto "doc".
for token in doc:
    # Para cada token, imprime seu texto original (.text) e sua classe gramatical (.pos_).
    print(f"Palavra: {token.text} || Classe gramatical: {token.pos_}")
    
    # Imprime o objeto token diretamente. Por padrão, isso mostra o texto do token,
    # então esta linha tem um resultado visual semelhante a "print(token.text)".
    print(token)


# --- Bloco 4: Segunda Análise (Iterando por Sentenças e depois por Palavras) ---

# Itera sobre as sentenças que o spaCy identificou no documento usando o atributo ".sents".
for sent in doc.sents:
    # Imprime a sentença inteira. "sent" é um objeto do tipo Span, não uma string.
    # Imprimi-lo diretamente mostra seu conteúdo textual.
    print(sent)  
    
    # Inicia um segundo loop, aninhado dentro do primeiro.
    # Para cada sentença ("sent"), este loop itera sobre cada palavra ("word") dentro dela.
    for word in sent:
        # Imprime a palavra (que é um objeto token) e, ao lado, sua classe gramatical (.pos_).
        # Isso demonstra como analisar o conteúdo de cada sentença individualmente.
        print(word, word.pos_)
