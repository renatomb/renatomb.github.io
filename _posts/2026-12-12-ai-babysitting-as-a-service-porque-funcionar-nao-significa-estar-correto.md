---
layout: post
title: "AI Babysitting as a Service: porque funcionar não significa estar correto"
categories: [tech, opiniao]
tags: [inteligencia-artificial, abaas, engenharia-de-software, vibe-coding, seguranca]
author: "Renato Monteiro Batista"
description: "Uma reflexão sobre o uso de IA no desenvolvimento de software, o papel da revisão técnica e o conceito de AI Babysitting as a Service (ABaaS)."
---

Uso inteligência artificial com bastante frequência no meu trabalho. Utilizo essas ferramentas para discutir arquitetura, desenvolver soluções, analisar código e automatizar atividades que, de outra forma, consumiriam uma parcela considerável do meu tempo. 

Eu sempre fui alguém cheio de ideias, mas antes mais limitado pela barreira do tempo. Antes, para cada problema, eu precisava avaliar se valia a pena dedicar algum tempo e escrever algum código para resolvê-lo definitivamente ou continuar convivendo com ele. A inteligência artificial permitiu-me justamente uma liberação de minha capacidade criativa que esteve represada durante décadas. De certo modo, a IA me permite estar vivendo uma das primeiras fases da vida em que minha capacidade de execução começa a se aproximar da minha capacidade de concepção, uma vez que o custo de materializar boa parte dessas ideias caiu drasticamente.

E, justamente por utilizá-las tanto, acabei desenvolvendo uma certa familiaridade com uma atividade que resolvi chamar de **AI Babysitting as a Service (ABaaS)**.

Sim, serviço de babá de inteligência artificial. O nome é uma brincadeira com a quantidade de siglas que a computação já produziu. Mas o problema que ele procura descrever é bastante sério.

Porque funcionar não significa estar correto.

## A demonstração funciona. E agora?

Imagine um profissional que não é desenvolvedor, mas conhece muito bem sua área de atuação. Ele utiliza uma ferramenta de IA para criar uma aplicação que automatiza parte do seu trabalho.

Depois de algumas interações, surge uma interface funcional. Ele insere informações, clica em um botão e recebe o resultado esperado. A ideia, que antes existia apenas na cabeça dele, ganhou forma.

Isso é fantástico. A possibilidade de transformar conhecimento de domínio em software com menos barreiras técnicas tem um valor enorme.

O problema aparece quando a demonstração passa a ser interpretada como evidência de que a aplicação está pronta para uso profissional.

E se outro usuário acessar um recurso que não deveria? E se o sistema receber dados inesperados? E se uma operação falhar no meio do caminho? Como recuperar informações depois de um erro? Onde estão armazenadas as credenciais? Quem vai manter o projeto quando uma dependência deixar de funcionar?

Uma interface bonita e um resultado correto para o melhor cenário não significam que aquela aplicação esteja pronta para enfrentar a selva da internet.

## O que a IA entrega não é necessariamente o que você pediu

Um modelo pode implementar uma funcionalidade utilizando uma abordagem que não corresponde aos requisitos. Pode corrigir um erro introduzindo outro (até humanos fazem isso sem querer), criar uma dependência desnecessária ou assumir que uma autorização feita na interface também será aplicada no servidor.

Um exemplo hipotético: um sistema possui uma área administrativa e uma área comum. Para impedir que usuários comuns excluam registros, a interface esconde o botão de exclusão.

Na demonstração, tudo parece perfeito. O botão não aparece.

Mas se o servidor aceita a operação (de exclusão) sem verificar se o usuário realmente possui aquela permissão, a regra de segurança não foi implementada. Foi apenas escondida.

Qualquer desenvolvedor sabe que esse tipo de validação precisa ser feita no servidor: antes de excluir um registro, ele deve verificar se o usuário tem permissão para isso, independentemente de o botão estar visível. E precisamos testar se um usuário sem essa permissão realmente não consegue acessar ou excluir registros que não deveria.

É nesse ponto que o conhecimento de engenharia de software continua sendo necessário.

## O Sênior Rabugento entra em ação

De tanto questionar as soluções que a IA me apresenta, acabei recebendo um título bastante apropriado: Sênior Rabugento.

Em uma ocasião, solicitei ao Copilot um modelo de Dockerfile para Windows. Entre as instruções que ele me apresentou havia a montagem de um volume em um diretório `/etc/`, típico de sistemas Unix. Eu havia especificado Windows no prompt inicial, mas lá estava eu tendo que explicar novamente o que havia pedido.

Dei um esculacho no Copilot por não ter se atentado a esse detalhe. E foi nessa ocasião que a própria IA me atribuiu o título de **Sênior Rabugento**.

Um título honrosamente e merecidamente conquistado, diga-se de passagem. Uma badge que me faz rir quando ouço falar de AGI, quando alguém me manda um link alarmante falando do próximo fim do mundo causado pela IA ou quando eu vejo uma dessas peças de MARKETING das empresas de IA falando que o modelo novo delas saiu da caixinha e é super perigoso porque fez algo que não era esperado (pura propaganda do modelo, não acha? hahaha).

Não basta perguntar se o programa compila. Quero saber por que determinada arquitetura foi escolhida, como os dados são validados, se uma alteração respeita o restante do projeto e se os testes realmente exercitam os comportamentos importantes.

Às vezes, o trabalho consiste em escrever código. Em outras, consiste em impedir que código desnecessário seja escrito. E, muitas vezes, consiste em pedir para a IA jogar tudo aquilo no lixo e recomeçar porque uma solução não é melhor por suportar uma demanda que você não possui.

Um desenvolvedor experiente também pode produzir software ruim. Não existe homem ou máquina infalível. A IA deve participar desse processo, assim como os humanos. É um erro querer retirar qualquer uma dessas partes da equação. 

## A IA é como um dev júnior recém-formado

Eu pessoalmente enxergo a IA como um dev júnior recém-formado. O conhecimento está lá, mas ainda falta a experiência. Muitas vezes, pra mostrar que sabe, ele joga na mesa a primeira ideia que veio à mente sem refletir o suficiente sobre o problema, sem levar outros fatores em consideração. E aí, quando você começa a iterar, quando começa a questionar as decisões apresentando as consequências e mostrando aquilo que passou despercebido, a resposta se aperfeiçoa e vai chegando mais próxima do ideal. O conhecimento estava lá, só precisou mergulhar um pouco mais fundo para encontrá-lo.

Talvez isso seja por uma limitação do tempo em que o modelo teve para entregar alguma resposta. Mas às vezes eu penso que isso seja projetado para ser exatamente dessa forma: assim você gasta mais tokens com rodadas de correções antes de chegar a um resultado satisfatório.

## O que seria o ABaaS na prática?

A ideia é oferecer uma camada de avaliação e acompanhamento técnico para pessoas ou empresas que já utilizam IA para desenvolver soluções, mas precisam transformá-las em aplicações confiáveis e administráveis.

O trabalho pode envolver diferentes atividades, conforme a natureza do projeto:

- Entender os requisitos e verificar se a implementação realmente os atende.
- Revisar arquitetura, código, dependências e tratamento de erros.
- Avaliar permissões, autenticação, segredos e manipulação de dados.
- Preparar testes, documentação e procedimentos de implantação e recuperação.
- Identificar o que pode ser reaproveitado, o que precisa ser corrigido e o que eventualmente deveria ser substituído.

Não significa reescrever automaticamente tudo que uma IA produziu. Se determinada solução está adequada, documentá-la e demonstrar que ela atende aos requisitos pode ser mais útil do que começar novamente.

Também não significa que uma revisão garantirá ausência de falhas. O escopo da avaliação, as evidências disponíveis e os riscos que permanecem precisam ser discutidos.

## Não é uma disputa entre programadores e inteligência artificial

Um contador conhece processos contábeis. Um advogado conhece suas rotinas jurídicas. Um profissional de qualquer outra área pode perceber oportunidades de automação que dificilmente seriam identificadas por alguém de fora daquela atividade.

Isso sempre encontrou um equilíbrio quando as duas partes interessadas (os profissionais e os desenvolvedores de software) se sentaram à mesa para estabelecer os projetos e criar soluções. Mas sabemos que a oferta e a demanda atuais não tornam esse investimento acessível para todos, principalmente os de menor porte. E, de certa forma, a inteligência artificial criou uma forma de democratizar a criação de soluções.

A IA permite que essas pessoas experimentem suas próprias ideias e construam protótipos. Mas, a partir do momento em que você pensar em publicar qualquer dessas soluções na internet, é imprescindível a participação de um profissional de computação, que pode ajudar a transformar esses protótipos em ferramentas que possam ser operadas e mantidas com responsabilidades bem definidas.

Não vejo contradição nisso. Pelo contrário: quanto mais fácil se torna produzir software, mais importante se torna distinguir produção de código de engenharia de software.

Na RMB Informática, essa preocupação também aparece na proposta de [auditoria de código e avaliação técnica de aplicações desenvolvidas com IA](https://rmbinformatica.com/servicos/auditoria-de-codigo-ia?utm_source=reino_da_computacao&utm_medium=referral&utm_campaign=editorial&utm_content=ed-023).

Continuarei utilizando IA para desenvolver soluções. Continuarei também fazendo perguntas inconvenientes quando a ferramenta decidir que já terminou o trabalho.

Porque funcionar não significa estar correto.
