# Chatbot inteligente para loja virtual

Projeto de portfólio desenvolvido a partir do módulo de Inteligência Artificial do programa **AWS re/Start**. A solução demonstra como uma pequena loja virtual pode automatizar perguntas frequentes, oferecer atendimento 24 horas e direcionar solicitações complexas para a equipe humana.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Dependências](https://img.shields.io/badge/depend%C3%AAncias-zero-000000)
![Machine Learning](https://img.shields.io/badge/ML-TF--IDF-6C4CFF)
![License](https://img.shields.io/badge/licen%C3%A7a-MIT-25A56A)

## Demonstração

O usuário conversa com a **Assistente Aurora** por uma interface web responsiva. O sistema identifica dúvidas sobre produtos, pedidos, pagamentos, entregas e trocas.

Se a pergunta estiver fora da base ou o usuário pedir um atendente, a conversa é encaminhada para atendimento humano.

Perguntas que podem ser testadas:

- “Qual é o prazo de entrega?”
- “Posso pagar com Pix?”
- “Como acompanho meu pedido?”
- “Quero falar com um atendente.”

## Problema e oportunidade

| Questão | Definição |
|---|---|
| Cliente | Pequena loja virtual que deseja melhorar o atendimento |
| Pessoas afetadas | Consumidores e equipe de suporte |
| Problema | Alto volume de perguntas repetitivas e demora nas respostas |
| Solução | Chatbot com IA integrado ao site da loja |
| Benefício | Atendimento rápido 24 horas e redução da sobrecarga da equipe |
| Escalonamento | Solicitações não resolvidas são direcionadas a uma pessoa |

## Como a solução funciona

```mermaid
flowchart TD
    A[Cliente envia pergunta] --> B[API Python valida a mensagem]
    B --> C[Modelo TF-IDF calcula similaridade]
    C --> D{Confiança suficiente?}
    D -- Sim --> E[Resposta da base de conhecimento]
    D -- Não --> F[Encaminhamento humano]
    E --> G[Resposta exibida no chat]
    F --> G
```

O chatbot transforma a pergunta e os exemplos cadastrados em vetores **TF-IDF**.

Em seguida, utiliza similaridade de cosseno para encontrar a intenção mais próxima. Uma resposta automática só é enviada quando a pontuação ultrapassa o limite de confiança definido no projeto.

## Tecnologias

- Python e biblioteca padrão para aplicação e API;
- implementação didática de TF-IDF;
- similaridade de cosseno;
- HTML, CSS e JavaScript;
- JSON como base de conhecimento;
- Unittest para testes automatizados;
- Docker para execução em contêiner.

## Estrutura do projeto

```text
chatbot-loja-virtual/
├── app.py
├── chatbot.py
├── data/
│   └── knowledge_base.json
├── docs/
│   ├── projeto.md
│   └── ia-responsavel.md
├── static/
│   ├── script.js
│   └── style.css
├── templates/
│   └── index.html
├── tests/
│   └── test_chatbot.py
├── .gitignore
├── Dockerfile
├── LICENSE
├── README.md
└── requirements.txt
```

## Executando localmente

### 1. Clone o repositório

```bash
git clone https://github.com/anajota/chatbot-loja-virtual.git
cd chatbot-loja-virtual
```

### 2. Crie e ative o ambiente virtual

No Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

No Linux ou macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Inicie o chatbot

```bash
python app.py
```

Acesse no navegador:

```text
http://localhost:5000
```

## Executando os testes

```bash
python -m unittest discover -s tests -v
```

## Executando com Docker

```bash
docker build -t chatbot-loja-virtual .
docker run --rm -p 5000:5000 chatbot-loja-virtual
```

## Decisões de IA responsável

- O chatbot informa seu papel como assistente virtual;
- não solicita senhas, documentos ou dados bancários;
- respostas com baixa confiança não são apresentadas como verdadeiras;
- existe encaminhamento para atendimento humano;
- a base de conhecimento pode ser revisada e auditada;
- o protótipo não toma decisões de crédito ou reembolso.

Veja a análise completa em [docs/ia-responsavel.md](docs/ia-responsavel.md).

## Limitações atuais

- A base de conhecimento contém um conjunto limitado de perguntas;
- não há integração real com pedidos ou pagamentos;
- o encaminhamento humano é simulado;
- TF-IDF considera semelhança textual;
- o protótipo não utiliza um modelo generativo.

## Próximas melhorias

- Integrar o chatbot ao **Amazon Bedrock**;
- armazenar conteúdos no **Amazon S3**;
- utilizar **AWS Lambda** e **Amazon API Gateway**;
- registrar métricas com **Amazon CloudWatch**;
- integrar o status real dos pedidos;
- criar um painel de perguntas não respondidas.

## Autora

**Ana Caroline Rodrigues Jota**

Formada em Análise e Desenvolvimento de Sistemas, pós-graduada em Engenharia de Software e estudante do programa AWS re/Start.

- [LinkedIn](https://www.linkedin.com/in/ana-caroline-jota/)
- [GitHub](https://github.com/anajota)

---

Este projeto possui finalidade educacional e demonstra a aplicação prática de Inteligência Artificial em uma necessidade de negócio.