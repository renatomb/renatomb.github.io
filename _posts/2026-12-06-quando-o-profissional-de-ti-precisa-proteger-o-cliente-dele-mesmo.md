---
layout: post
title: "Quando o profissional de TI precisa proteger o cliente dele mesmo"
categories: [tech, experiencia-profissional]
tags: [seguranca-da-informacao, menor-privilegio, governanca, administracao-de-sistemas]
author: "Renato Monteiro Batista"
description: "Uma reflexão sobre autonomia do cliente, responsabilidade técnica e os incidentes que uma boa administração de TI evita."
---

Existe uma situação peculiar na prestação de serviços de TI: às vezes, o profissional precisa proteger o ambiente que administra das consequências de decisões tomadas pelo próprio cliente.

Isso não significa que o cliente seja incapaz de tomar decisões ou que o profissional de TI deva decidir tudo por ele. Significa que existe uma diferença entre tomar uma decisão de negócio e compreender todas as implicações técnicas dessa decisão.

## Uma decisão comercial pode atravessar várias fronteiras técnicas

Imagine uma pequena pousada que possua um único site e utilize a mesma conta de hospedagem cPanel para seus serviços de e-mail. A pousada contrata um fornecedor para desenvolver um novo site, e ele solicita a senha do painel de hospedagem.

Por que um profissional contratado para desenvolver um site precisaria ter acesso aos e-mails do cliente?

Nessas caixas de e-mail podem existir reservas, documentos de identificação, telefones, endereços e outras informações pessoais dos hóspedes. Ao compartilhar indiscriminadamente a credencial principal da hospedagem, a pousada pode conceder ao fornecedor acesso a informações que nada têm a ver com o serviço contratado. E isso é apenas a ponta do iceberg.

Quando analisamos essa situação à luz da [Lei Geral de Proteção de Dados (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm), o problema deixa de ser exclusivamente técnico. A concessão desnecessária de acesso a dados pessoais contraria os princípios da necessidade, da segurança e da prevenção previstos no art. 6º da lei. O art. 46 também exige medidas de proteção contra acessos não autorizados.

Não é necessário esperar que ocorra um vazamento de dados para reconhecer que existe um problema na forma como esses acessos estão sendo concedidos.

Já me deparei com solicitações de acesso à hospedagem cuja finalidade era muito mais restrita. Em um caso, a necessidade real era modificar registros DNS; em outro, disponibilizar uma instalação de WordPress. Em ambos, foi possível atender ao objetivo sem entregar o acesso administrativo à hospedagem.

Não houve incidente de segurança nesses episódios. O risco estava naquilo que poderia ocorrer caso a solução mais abrangente fosse adotada sem avaliação.

## O cliente não contratou apenas alguém para executar comandos

Quando assumo a administração de uma infraestrutura, não considero que minha responsabilidade seja simplesmente executar todas as solicitações recebidas.

Uma alteração tecnicamente possível pode não ser uma alteração tecnicamente adequada. Uma solicitação legítima pode envolver um método desnecessariamente arriscado.

Se o cliente contrata um fornecedor para uma atividade específica, não decorre automaticamente dessa decisão uma autorização para o fornecedor administrar todos os recursos associados à infraestrutura.

A minha função é identificar essa diferença, apresentar as consequências e oferecer uma alternativa que permita executar o trabalho.

Em alguns casos, será necessário explicar por que determinado acesso não deve ser concedido. Em outros, basta disponibilizar uma solução melhor antes mesmo que a discussão sobre senhas comece.

Se, mesmo depois de esclarecido, o cliente insistir em uma decisão contrária à recomendação técnica, pode ser necessário formalizar, por meio de um termo de ciência de riscos e responsabilidade, que ele foi informado das possíveis consequências e decidiu assumir os riscos daquela escolha.

Mas existe um limite. Um termo assinado não transforma uma conduta ilegal em legal, nem afasta automaticamente as responsabilidades previstas na legislação, inclusive na LGPD. Quando a decisão implica descumprir obrigações legais ou é incompatível com a responsabilidade profissional de quem vai executá-la, há de se considerar que  existem situações em que a recusa em executar determinado procedimento é a postura profissional mais adequada, independentemente da existência de um termo assinado.

## Confiança não substitui controle de acesso

Não preciso desconfiar da honestidade de um fornecedor para aplicar o princípio do menor privilégio.

Um profissional competente pode receber uma mensagem de phishing. Uma agência pode sofrer um vazamento de credenciais. Um funcionário pode sair da empresa sem que todos os seus acessos sejam identificados e revogados.

O fator humano não deve ser tratado como sinônimo de falha, mas a possibilidade de falha humana precisa ser considerada em qualquer política de segurança. A segurança não pode depender exclusivamente da capacidade de todas as pessoas envolvidas de evitar erros o tempo inteiro.

E não faz sentido colocar seu emprego, seu contrato de prestação de serviços ou sua reputação profissional em risco pela concessão DESNECESSÁRIA de privilégios a terceiros.

Se existe uma maneira mais segura de permitir que outro profissional execute seu trabalho, por que não adotá-la?

A concessão de acessos individuais, a delimitação de permissões, o isolamento entre aplicações e a revogação de credenciais são mecanismos que reduzem a dependência dessa expectativa.

É por isso também que uma credencial de administrador de WordPress não deve ser tratada como um acesso inofensivo. Ela é mais restrita que a credencial principal da hospedagem em termos de interface, mas pode permitir alterações profundas na aplicação e até execução de código. A arquitetura precisa complementar o controle de acesso.

## Mas quem protege o cliente do administrador?

Há um limite importante para essa ideia de proteger o cliente dele mesmo: o administrador de TI também pode errar, abusar de privilégios ou tomar decisões inadequadas.

O cliente deve manter a titularidade e o controle de seus ativos, conhecer as responsabilidades delegadas, dispor de procedimentos de recuperação e poder substituir seus fornecedores. A gestão de acessos não pode se transformar em uma estratégia para aprisionar o cliente ou tornar a operação dependente de uma única pessoa. Até porque NINGUÉM é eterno.

Se houver divergência sobre uma decisão técnica, cabe ao profissional explicar o risco, documentar as alternativas e respeitar o processo de autorização e os limites contratuais. Proteger a infraestrutura não equivale a assumir unilateralmente a autoridade sobre o negócio.

O princípio do menor privilégio vale para o desenvolvedor, para os funcionários do cliente e para mim também.

## O trabalho que ninguém vê

Um incidente resolvido costuma deixar evidências: um chamado, um relatório, uma recuperação de backup, um serviço que voltou a funcionar.

Um incidente evitado não deixa necessariamente nada disso.

Mas são justamente os incidentes **evitados** que ajudam a distinguir um bom profissional de administração de TI. Há empresas que valorizam quem resolve rapidamente um problema, mas não conseguem **reconhecer o trabalho de quem impede que ele aconteça**.

Se a empresa em que você trabalha não consegue reconhecer o valor do seu trabalho porque os problemas não acontecem, existe uma falha na percepção da empresa, e não necessariamente na execução do seu trabalho.

O profissional de tecnologia não precisa atuar como um bombeiro, apagando incêndios todos os dias, para demonstrar sua competência. Muito pelo contrário: se existe uma necessidade constante de apagar incêndios, talvez seja o momento de investigar por que tantos incêndios estão acontecendo.

A ausência de problemas não é, necessariamente, ausência de trabalho. Pode ser justamente o resultado de um trabalho bem executado.

Quando uma solicitação de acesso é interpretada corretamente e atendida com permissões limitadas, o resultado pode parecer trivial para quem acompanha apenas o desfecho. O site foi desenvolvido. O sistema foi configurado. O chamado foi encerrado.

É precisamente esse o resultado esperado.

Na administração de TI, parte do nosso trabalho é garantir que uma decisão comercial possa ser implementada sem expor, desnecessariamente, todo o restante do negócio.

E às vezes isso significa atuar como uma espécie de firewall humano: não para bloquear o cliente, mas para que suas decisões atravessem a fronteira técnica da maneira mais segura possível.
