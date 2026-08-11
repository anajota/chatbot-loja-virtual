# Definição do projeto

## 1. Visão geral

Uma pequena loja virtual recebe muitas perguntas repetitivas sobre produtos, pedidos, pagamentos e entregas.

O volume aumenta o tempo de espera dos consumidores e ocupa a equipe com solicitações simples.

A proposta é oferecer um primeiro nível de atendimento automatizado, sem eliminar a possibilidade de contato humano.

## 2. Público envolvido

### Cliente do projeto

Uma pequena loja virtual que busca tornar seu atendimento mais rápido, consistente e escalável.

### Pessoas afetadas

- Consumidores que precisam de informações;
- equipe responsável pelo suporte;
- gestão da loja;
- profissionais responsáveis pela tecnologia.

## 3. Proposta de valor

O chatbot fica disponível 24 horas e responde imediatamente às dúvidas cobertas pela base de conhecimento.

Assim, os consumidores não precisam aguardar o horário comercial para obter informações simples, enquanto a equipe pode concentrar seu tempo em solicitações mais complexas.

## 4. Requisitos do protótipo

### Requisitos funcionais

- Receber perguntas por uma interface web;
- responder dúvidas sobre produtos;
- responder dúvidas sobre pedidos;
- responder dúvidas sobre pagamentos;
- responder dúvidas sobre entregas e trocas;
- reconhecer pedidos de atendimento humano;
- encaminhar perguntas de baixa confiança;
- rejeitar mensagens vazias;
- limitar o tamanho das mensagens;
- alertar sobre dados sensíveis.

### Requisitos não funcionais

- Interface responsiva;
- baixo custo de execução;
- respostas rápidas;
- base de conhecimento simples de revisar;
- código modular;
- testes automatizados;
- acessibilidade básica.

## 5. Critérios de sucesso

| Indicador | Objetivo inicial |
|---|---:|
| Perguntas frequentes resolvidas automaticamente | 60% ou mais |
| Tempo médio da resposta automática | Menos de 2 segundos |
| Solicitações encaminhadas corretamente | 90% ou mais |
| Avaliação positiva após o atendimento | 80% ou mais |

Os valores representam hipóteses para uma fase piloto e devem ser ajustados com dados reais.

## 6. Arquitetura do protótipo

1. O navegador envia uma mensagem para `/api/chat`.
2. O servidor em Python valida o conteúdo.
3. O modelo TF-IDF transforma a pergunta em uma representação numérica.
4. A similaridade de cosseno compara a pergunta com exemplos conhecidos.
5. O sistema seleciona a resposta de maior pontuação.
6. Perguntas de baixa confiança são encaminhadas para atendimento humano.

## 7. Possível evolução na AWS

Uma versão na AWS poderia utilizar:

- Amazon S3 para hospedar o front-end;
- Amazon CloudFront para distribuição;
- Amazon API Gateway para disponibilizar a API;
- AWS Lambda para processar as mensagens;
- Amazon Bedrock para geração controlada de respostas;
- Amazon CloudWatch para métricas e logs;
- AWS IAM para controle de acesso.

O uso de serviços gerenciados permitiria escalar a solução, mas exigiria controles adicionais relacionados à segurança, privacidade, custos e qualidade das respostas.