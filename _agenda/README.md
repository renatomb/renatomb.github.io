# Manutenção da agenda

O diretório `_data/agenda/` contém um objeto JSON por edição de evento. O nome do arquivo é o ID. Manter esse ID ao corrigir nome, data ou local. O Jekyll lê o diretório diretamente. A apresentação usa `_layouts/agenda.html` e os includes `agenda-*.html`. A navegação principal é compartilhada pelos layouts da home e do tema Hacker.

## Campos

Consultar os cinco registros iniciais como exemplos. Usar datas ISO locais e fuso IANA. Incluir `start_time` e `end_time` apenas quando o organizador informar o horário. Para eventos online, informar o fuso anunciado, e identificar em `country` a abrangência divulgada ou “Online” quando inteiramente virtual. A edição anual segue o ano de início. Os valores aceitos para modalidade, preço, inscrição e situação constam de `validar.py`.

`site` aponta para a organização ou página oficial, `register` para inscrições. Em `sources` manter evidências da edição, da tabela de preços e das chamadas. `verified` identifica o dia da conferência editorial. Em `tickets`, cada ingresso aceita nome, preço numérico, moeda, status de venda e datas locais opcionais `from` e `until` para o lote. `registration_open` e `registration_close` se aplicam às inscrições para participantes. As datas em `calls` pertencem às chamadas de trabalhos identificadas pelo nome. Prazos sem hora informada são destacados até o fim do dia local. Confirmar a hora limite na fonte.

Campo opcional ausente significa desconhecido. Usar `field_states` para indicar explicitamente `desconhecido`, `nao_divulgado` (a fonte consultada ainda não informa) ou `nao_aplicavel`. Lista vazia indica ausência de itens cadastrados. Preço zero só pode representar entrada gratuita confirmada. Uma feira gratuita com trilhas pagas usa “Parcialmente gratuita”.

## Alteração e validação

1. Pesquisar nome, URL e local antes de atribuir ID. Atualizar o mesmo JSON para alterações factuais. Preservar registros antigos. Para evento adiado sem novas datas, preservar as datas anteriores e usar “Adiado”. Quando houver novas datas confirmadas, atualizar o intervalo e o status.
2. Conferir as fontes primárias e executar `python3 _agenda/validar.py` na raiz do repositório. O validador verifica IDs, possíveis duplicidades, contratos de dados, URLs, datas, lotes, estados dos campos e correspondência com as páginas anuais.
3. Para abrir um ano, copiar `agenda/2027/index.html` para o novo ano e atualizar ano, título, descrição e permalink junto com o primeiro registro. A página permanente descobre as edições pela base.
4. Executar o build normal do GitHub Pages em ambiente local. Conferir links da navegação, fichas com e sem JavaScript, filtros combinados, prazos, acervo, canonical e sitemap. Revisar o diff no PR. O Pages compila as fontes após a integração autorizada.

## URLs e indexação

A página permanente orienta a consulta. Cada ano concentra as fichas em HTML estático, com filtros compartilháveis, por exemplo `/agenda/2027/?local=RN`, `?categoria=Software+livre` e `?cfp=sim`. A canonical aponta para a edição limpa. O sitemap e o Open Graph aproveitam os plugins do site. Categorias com volume e texto editorial próprios poderão ganhar páginas. Reservar Schema.org/Event para futuras páginas individuais elegíveis. IDs estáveis permitem reutilizar os dados em ICS, RSS, widgets ou JSON público.
