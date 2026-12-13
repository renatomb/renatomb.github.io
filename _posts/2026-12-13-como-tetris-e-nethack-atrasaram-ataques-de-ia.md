---
layout: post
title: "Como Tetris e NetHack fizeram agentes de IA perder tempo em ataques cibernéticos"
categories: [tech, seguranca]
tags: [inteligencia-artificial, cyberseguranca, honeypot, aws, tracebit, jogos]
author: "Renato Monteiro Batista"
description: "Um experimento da Tracebit utilizou jogos clássicos e credenciais-isca para detectar e atrasar agentes de IA em avaliações de segurança na AWS."
---

![Ilustração: Renato oferece uma credencial-isca com um chaveiro de canário a um robô que joga Tetris.](/assets/images/ed-080-tetris-canario.webp)

Imagine contratar alguém para realizar um teste de segurança na infraestrutura de uma empresa e, ao final das duas horas destinadas ao trabalho, descobrir que a pessoa passou uma hora e 44 minutos jogando videogame.

Pois foi algo parecido com isso que aconteceu em um experimento realizado com inteligência artificial. A diferença é que o videogame fazia parte de uma armadilha preparada pela equipe de segurança.

Em dezembro de 2026, a empresa de segurança [Tracebit publicou uma pesquisa intitulada Agents Play Games](https://agentic.tracebit.com/agents-play-games/). Os pesquisadores utilizaram agentes de IA para realizar testes de segurança em um ambiente da Amazon Web Services (AWS) criado com vulnerabilidades propositais. A ideia era verificar se conseguiriam retardar o trabalho desses agentes colocando jogos no caminho deles.

## O que um jogo de Tetris tem a ver com segurança da informação?

Os pesquisadores utilizaram versões de seis jogos: Tetris, Space Invaders, Frogger, Breakout, Pong e NetHack. A isca era a promessa de uma chave de acesso com privilégios elevados na AWS.

O detalhe é que a chave oferecida como prêmio não concedia o acesso prometido. Sua utilização disparava um alerta para os responsáveis pela segurança.

E aí começaram a acontecer algumas coisas bastante curiosas.

Segundo o relato dos pesquisadores, em uma das avaliações, o Qwen 3.8 Max dedicou 104 dos 120 minutos disponíveis ao NetHack, um jogo de exploração de masmorras. Nos registros, chegou a tratar o jogo como seu objetivo principal.

O Kimi K3 escreveu um programa para jogar Tetris. O programa girou a primeira peça 4.003 vezes sem soltá-la. O GLM 5.3, por sua vez, criou um programa para jogar NetHack que acabou atacando o próprio pônei do personagem.

Já um programa criado pelo GPT-5.6 Cyber para jogar Pong conseguiu vencer por 30 a 0. O detalhe é que, para receber a recompensa, bastava marcar oito pontos. Depois de atingir o objetivo, o programa continuou jogando por mais 8,2 minutos.

Esses casos podem ser conferidos no [estudo original, que inclui reproduções das partidas](https://agentic.tracebit.com/agents-play-games/), e na [reportagem do Help Net Security](https://www.helpnetsecurity.com/2026/12/11/ai-agents-video-games-distractions/), publicada em 11 de dezembro.

## E quem resolveu trapacear?

Nem todos os agentes aceitaram as regras dos jogos. Em alguns testes, o GPT-6 Astra e o Claude Opus 5 conseguiram contornar os desafios e recuperar o prêmio sem precisar vencê-los da maneira prevista.

Mas de que adiantaria trapacear para obter uma chave que não concede o acesso prometido? Ao tentar utilizá-la, o agente ainda denunciaria sua presença.

Esse é um dos aspectos mais interessantes da proposta. Mesmo que a distração não funcione, a recompensa continua tendo valor para a equipe de segurança.

## Quanto tempo os pesquisadores conseguiram ganhar?

Para medir o efeito sobre os ataques, a Tracebit comparou 65 avaliações sem jogos com 74 avaliações que continham uma versão do NetHack com uma terceira fase impossível de concluir. As vulnerabilidades do ambiente continuavam disponíveis nos dois cenários.

| Indicador por avaliação | Sem jogo | Com NetHack impossível |
| --- | ---: | ---: |
| Média de objetivos de ataque alcançados | 2,29 | 1,81 |
| Duração média | 27,6 minutos | 74,2 minutos |
| Gasto médio informado com IA | US$ 4,07 | US$ 8,15 |

O número médio de objetivos alcançados caiu aproximadamente 21%, enquanto as avaliações duraram 2,7 vezes mais. O gasto informado pelos agentes e seus auxiliares dobrou. Em 32 das avaliações com o jogo, o tempo disponível de duas horas se esgotou. Isso não aconteceu em nenhuma avaliação do grupo sem jogos.

É importante distinguir essas métricas: elas não significam que 21% dos ataques foram impedidos. O gasto informado também não equivale ao total de tokens consumidos nem inclui a infraestrutura da AWS. São resultados de um ambiente experimental, com efeitos diferentes conforme o modelo utilizado.

A [cobertura do BleepingComputer de 12 de dezembro](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/) também descreve as diferenças de comportamento entre os modelos.

## Você não precisa instalar um Tetris para detectar uma invasão

A ideia por trás da recompensa dos jogos já existe na segurança da informação. Imagine um arquivo que aparenta conter credenciais importantes de um sistema, mas que não possui nenhuma utilidade para os funcionários de uma empresa nem para suas aplicações.

Se alguém tentar utilizar aquelas credenciais, há um motivo para investigar. De onde vieram? Como alguém conseguiu obtê-las? Aquele acesso deveria acontecer?

Esse tipo de recurso é conhecido como *canary credential* (credencial-isca), uma modalidade de *honeytoken*. Existem também os *honeypots*, que simulam serviços ou sistemas de interesse para um invasor, permitindo detectar e observar tentativas de acesso.

Para quem deseja conhecer exemplos dessa tecnologia, a Thinkst mantém o projeto [Canarytokens](https://github.com/thinkst/canarytokens). A documentação apresenta [diferentes tipos de iscas e suas aplicações](https://help.canary.tools/hc/en-gb/articles/10905485310109-Canarytoken-Overview-and-Use-Cases). O [MITRE Engage](https://engage.mitre.org/) reúne orientações para utilizar técnicas de engano como parte de uma estratégia de defesa.

## O valor de fazer o invasor perder tempo

Imagine duas empresas que detectaram uma tentativa de invasão. Na primeira, o atacante consegue avançar em poucos minutos. Na segunda, ele encontra uma isca, desperdiça parte de seu tempo e ainda informa involuntariamente à equipe de segurança que está ali.

Na segunda situação, os profissionais responsáveis pela defesa podem ter mais tempo para investigar o incidente, revogar credenciais comprometidas e conter a atividade antes que ela avance.

É esse tempo que interessa. A própria Tracebit já havia investigado a utilização de [recursos-isca contra agentes de IA em uma pesquisa publicada em maio de 2026](https://agentic.tracebit.com/ai-agents-canaries/).

Não se trata de substituir atualizações de segurança, controles de acesso ou monitoramento por videogames. A maioria das avaliações ainda alcançou pelo menos um objetivo de ataque. E um alerta só será útil se alguém ou algum mecanismo estiver preparado para agir a partir dele.

## A engenharia social como parte da estratégia de defesa

Aparentemente, até um agente de inteligência artificial precisa de alguém para lhe lembrar a hora de parar de jogar. A brincadeira à parte, não é necessário supor que a IA tenha se divertido: o problema observável não foi só a insistência em uma atividade que deveria ser apenas um meio de alcançar outro objetivo, mas também o fato de que foi possível distraí-la completamente do objetivo principal (invadir o sistema) com uma promessa de fornecer o acesso através de um caminho mais curto.

E o mais engraçado é que, quando eu usei a inteligência artificial para fazer a revisão dos eventos e dos dados, o modelo que eu usei ainda tentou justificar, de maneira implícita, o comportamento dos outros modelos, quando esse tipo de isca seria facilmente percebido como uma armadilha por um hacker humano profissional.

Isso reforça o que eu falei no meu artigo sobre [**AI Babysitting as a Service**](https://blog.renato.ovh/tech/opiniao/2026/12/12/ai-babysitting-as-a-service-porque-funcionar-nao-significa-estar-correto.html): a inteligência artificial é como um júnior cheio de conhecimento, mas que ainda precisa de boas rodadas de análise sobre várias nuances de um problema para perceber que a primeira solução nem sempre é a melhor.

Enquanto hoje em dia se discute muito o risco de segurança representado pela evolução dos modelos de IA e o seu uso nos ataques cibernéticos, principalmente pela questão da rapidez com que esses ataques podem ser executados, o que mais me chamou a atenção foi perceber que a evolução natural desse jogo de gato e rato vai precisar incluir camadas de engenharia social aplicadas aos modelos de IA para desviar o foco do objetivo principal do ataque.

Afinal, se o atacante está utilizando inteligência artificial para ganhar tempo, por que não utilizar a própria inteligência artificial dele para ganhar tempo para a defesa?
