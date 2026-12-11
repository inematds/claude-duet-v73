# Falhas corrigidas

| Data | O que quebrou | Menor correção | Tipo |
| --- | --- | --- | --- |
| 2026-12-11 | O teste de contexto tratava a fonte já conectada como erro mesmo quando ela sustentava a tarefa. | Priorizar a fonte que recebe atualizações e sustenta a tarefa, usando uma conexão existente quando possível. | prompt |
| 2026-12-11 | O botão exibia “Copiado” após o navegador negar acesso à área de transferência. | Selecionar o texto e orientar a cópia manual quando a cópia automática falhar. | infra |
| 2026-12-11 | Os comandos opcionais EN/ES liam entradas em português. | Usar os exemplos e skills localizados e capturar a saída dos comandos de cada idioma. | prompt |
| 2026-12-11 | A tradução ampliou dois enunciados de prática além do teto de 75 palavras. | Encurtar os enunciados no cache EN/ES, preservando os passos. | prompt |
| 2026-12-11 | Práticas de conexões e skills deixavam a origem dos exemplos e a segunda rodada implícitas. | Separar fonte real e ensaio, oferecer execução no papel e explicitar as duas rodadas. | prompt |
| 2026-12-11 | A aula 4 juntava login seguro e controle manual do navegador. | Ensinar um caminho por ação no diagrama, na prática e no quiz. | prompt |
| 2026-12-11 | Blocos e links do kit em inglês e espanhol levavam a material em português. | Sincronizar caminhos e blocos localizados pelas tags. | infra |
| 2026-12-11 | O tradutor alterou dois valores técnicos de direção das setas. | Fixar os valores originais no cache e comparar as direções entre idiomas. | infra |
| 2026-12-11 | O botão da abertura do curso em inglês e espanhol abria o guia em português. | Resolver o destino pelo mesmo seletor de idioma usado na barra lateral. | infra |
| 2026-12-11 | A segunda resposta certa sempre seguia a posição da primeira entre as alternativas. | Variar a ordem dos gabaritos mantendo as alternativas e explicações corretas. | prompt |
