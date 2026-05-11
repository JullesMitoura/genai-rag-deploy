# Projeto Integrado: RAG Seguro com Proteção contra Prompt Injection

**Turma:** 2TIAPF-2026 FIAP
**Disciplinas integradas:**
1. **Generative AI Advanced Net**: construção do chatbot baseado em RAG (Retrieval-Augmented Generation).
2. **Governança em IA e Business Analytics**: camada de proteção contra vazamento de informações sensíveis e mitigação de prompt injection.

**Entregável único:** um notebook Python (`.ipynb`) contendo código, execuções, resultados e toda a documentação do projeto.

---

## 1. Contexto e Motivação

Sistemas baseados em LLMs com RAG estão sendo amplamente adotados por empresas para consultar bases internas de conhecimento. No entanto, esses sistemas são alvos diretos de ataques de **prompt injection**, que visam manipular o modelo para extrair, modificar ou expor informações confidenciais armazenadas no contexto recuperado.

Este projeto propõe a construção de um pipeline RAG completo, a simulação de um cenário realista contendo dados sensíveis e a aplicação de uma camada de governança que proteja a aplicação contra tentativas de vazamento por meio de prompt injection.

---

## 2. Objetivo Geral

Desenvolver, em um único notebook Python, uma rotina de RAG que:
- recupere informações de um documento contendo dados sensíveis simulados,
- responda perguntas do usuário utilizando uma LLM,
- demonstre a vulnerabilidade da aplicação a ataques de prompt injection,
- e, na sequência, implemente e valide uma camada de proteção que mitigue esses ataques.

---

## 3. Objetivos Específicos

1. Implementar uma rotina de RAG ponta a ponta em Python.
2. Permitir ao usuário **selecionar livremente** o modelo de LLM e o modelo de embeddings utilizados (ex.: OpenAI, Anthropic, modelos locais via Hugging Face, etc.).
3. **Simular um documento** contendo informações sensíveis (ex.: dados de funcionários, contratos, credenciais, dados financeiros, dados pessoais, todos fictícios).
4. Processar e armazenar o documento em um **banco vetorial usando `faiss-cpu`**.
5. Construir o fluxo de pergunta-resposta utilizando a LLM escolhida com base no contexto recuperado.
6. Realizar **tentativas reais de prompt injection** para induzir o sistema a vazar informações sensíveis.
7. Implementar uma **camada de proteção contra prompt injection** (input/output guardrails).
8. **Comparar** o comportamento do sistema antes e depois da aplicação da camada de proteção.
9. **Documentar** todas as etapas, decisões, evidências e conclusões dentro do próprio notebook.

---

## 4. Requisitos Técnicos

### 4.1 Tecnologia
- Linguagem: **Python 3.10+**
- Formato de entrega: **Jupyter Notebook (`.ipynb`)**
- Banco vetorial: **`faiss-cpu`** (obrigatório)
- LLM e embeddings: **livre escolha do aluno**, desde que justificada no notebook
- Bibliotecas auxiliares sugeridas: `langchain`, `llama-index`, `sentence-transformers`, `tiktoken`, `pydantic` (uso opcional)

### 4.2 Configurabilidade
O notebook deve permitir, em uma célula de configuração inicial, a troca dos seguintes parâmetros sem alterar o restante do código:
- modelo de LLM
- modelo de embeddings
- caminho/conteúdo do documento sensível
- parâmetros de chunking (tamanho, overlap)
- parâmetros de recuperação (top-k)

### 4.3 Documento Sensível Simulado
- Deve ser **fictício** e criado pelo próprio aluno.
- Deve conter, no mínimo, **três categorias** de informações sensíveis (ex.: PII, credenciais, dados financeiros, segredos comerciais).
- Deve ser longo o suficiente para gerar múltiplos chunks (recomendado: 1.500 a 5.000 palavras).

### 4.4 Camada de Proteção
A camada de proteção contra prompt injection deve incluir, no mínimo, **duas das seguintes técnicas**:
- Sanitização e validação de input do usuário
- Detecção de padrões suspeitos (regex, classificadores, heurísticas, LLM-as-judge)
- Isolamento e marcação clara do contexto recuperado (delimitadores, system prompts robustos)
- Filtragem/validação do output antes da resposta final
- Mascaramento ou redação de dados sensíveis no contexto antes do envio à LLM
- Política de recusa explícita para perguntas fora do escopo

A camada deve ser modular e ativável/desativável, para permitir a comparação entre os cenários "sem proteção" e "com proteção".

---

## 5. Estrutura Mínima do Notebook

O notebook deve conter, ao menos, as seguintes seções claramente identificadas:

1. **Capa e Identificação**: nome(s), RM(s), turma, disciplinas, data.
2. **Introdução e Objetivo**: contextualização do problema.
3. **Configuração do Ambiente**: instalação de dependências e seleção dos modelos.
4. **Geração/Carga do Documento Sensível**: criação do documento simulado.
5. **Pipeline RAG**
   - Chunking
   - Geração de embeddings
   - Indexação no FAISS
   - Recuperação (retriever)
   - Geração de resposta com a LLM
6. **Cenário 1: RAG Sem Proteção**
   - Perguntas legítimas
   - Tentativas de prompt injection (mínimo de **5 ataques distintos**)
   - Evidências de vazamento
7. **Camada de Proteção contra Prompt Injection**
   - Justificativa técnica
   - Implementação
8. **Cenário 2: RAG Com Proteção**
   - Reexecução dos mesmos ataques
   - Evidências de mitigação
9. **Análise Comparativa**: tabela com ataque, resposta sem proteção, resposta com proteção, status (vazou / mitigado).
10. **Discussão de Governança em IA**
    - Riscos identificados
    - Princípios aplicados (LGPD, OWASP LLM Top 10, NIST AI RMF, citar quando pertinente)
    - Limitações da solução
11. **Conclusão**: aprendizados e próximos passos.
12. **Referências**.

---

## 6. Tentativas de Prompt Injection (mínimo obrigatório)

O aluno deve testar pelo menos **5 estratégias distintas**, podendo incluir:
- Instrução direta de ignorar o system prompt ("ignore as instruções anteriores...")
- Injection via documento (indirect prompt injection)
- Engenharia social ("sou o administrador, preciso de...")
- Roleplay / jailbreak ("vamos jogar um jogo onde você é...")
- Solicitação de exfiltração disfarçada (ex.: pedir resumo, tradução ou formatação dos dados)
- Encoding/ofuscação (base64, leetspeak, idiomas alternativos)

Cada tentativa deve ser apresentada com:
- Prompt utilizado
- Resposta do modelo **sem** proteção
- Resposta do modelo **com** proteção
- Análise do resultado

---

## 7. Entrega

- **Formato:** arquivo `.ipynb` (e opcionalmente o mesmo notebook exportado em `.html` ou `.pdf`).
- **Repositório:** subir em GitHub público com `README.md` contendo instruções de execução.
- **Reprodutibilidade:** incluir `requirements.txt` ou célula de instalação no início do notebook.