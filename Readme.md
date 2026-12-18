1-e) Os validadores atuam como regras nos models logo para que essas regras sejam aplicadas tera que rodar as migracoes mesmo que ela nao altere as colunas. As regras passam a valer no admin pois no trecho "@admin.register(Projeto)" se voce for ver o admin herda de um class logo ela e atualizada automaticamente.

2-e) o csrf_token evita que o usuario envie dados maliciosos atraves do formulario, caso alguem faca uma requisicao post sem ele deixa a porta aberta para possiveis invasores.

4-f)Isso acontece porque as requisicoes GET nao sao seguras para esse tipo de caso pois ela nao tem o csrf_token que evita ataques maliciosos, caso deixasse o usuario apagar apenas acessando o url deixaria o site aberto a ataques.

5-h)1)Porque podera haver um acesso direto atraves da url
2)sessionid guarda dados do ususario