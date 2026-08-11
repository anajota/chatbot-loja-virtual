# Práticas de Inteligência Artificial responsável

## Transparência

A interface identifica o sistema como uma assistente virtual.

O projeto não deve levar os consumidores a acreditar que estão conversando com uma pessoa.

Em uma implantação real, também seriam disponibilizadas informações claras sobre o tratamento e a retenção dos dados.

## Privacidade e segurança

O chatbot orienta o usuário a não fornecer:

- senhas;
- documentos;
- números de cartão;
- dados bancários;
- outras informações sensíveis.

O protótipo não armazena as conversas e não possui acesso a pedidos reais.

Uma versão de produção precisaria aplicar autenticação, criptografia, controle de acesso, política de retenção e remoção de dados sensíveis dos registros.

## Supervisão humana

O atendimento automatizado não substitui completamente a equipe.

Perguntas desconhecidas, respostas de baixa confiança e pedidos explícitos de ajuda são encaminhados para uma pessoa.

Decisões sobre reembolsos, crédito, bloqueios ou direitos do consumidor devem permanecer sob responsabilidade humana.

## Confiabilidade

O sistema responde a partir de uma base de conhecimento limitada e revisável.

Um limite de confiança reduz o risco de apresentar uma associação fraca como resposta correta.

Antes do uso real, o modelo deve ser avaliado com:

- perguntas variadas;
- erros de digitação;
- regionalismos;
- perguntas incompletas;
- situações adversas;
- tentativas de manipulação.

## Equidade e acessibilidade

A linguagem deve ser simples, respeitosa e inclusiva.

Os testes devem considerar diferentes formas de escrever a mesma dúvida e consumidores com diferentes níveis de familiaridade digital.

A interface utiliza elementos semânticos, rótulos e contraste visual, mas ainda precisaria de uma auditoria completa de acessibilidade.

## Responsabilidade e melhoria contínua

Uma implantação real deve registrar apenas os dados necessários para medir erros, encaminhamentos e satisfação.

As perguntas não respondidas podem orientar a atualização da base de conhecimento.

As novas respostas devem passar por revisão humana antes da publicação.

## Riscos e medidas de redução

| Risco | Medida proposta |
|---|---|
| Resposta incorreta | Limite de confiança e encaminhamento humano |
| Exposição de dados pessoais | Avisos e minimização de dados |
| Usuário confundir bot com pessoa | Identificação como assistente virtual |
| Base de conhecimento desatualizada | Ciclo periódico de revisão |
| Automação excessiva | Manter decisões sensíveis com pessoas |
| Falhas com diferentes formas de escrita | Testes variados e análise contínua |