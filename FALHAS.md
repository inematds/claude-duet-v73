# Falhas corrigidas

| Data | O que quebrou | Menor correção | Tipo |
| --- | --- | --- | --- |
| 2026-12-11 | O tradutor alterou dois valores técnicos de direção das setas. | Fixar os valores originais no cache e comparar as direções entre idiomas. | infra |
| 2026-12-11 | O botão da abertura do curso em inglês e espanhol abria o guia em português. | Resolver o destino pelo mesmo seletor de idioma usado na barra lateral. | infra |
| 2026-12-11 | A segunda resposta certa sempre seguia a posição da primeira entre as alternativas. | Variar a ordem dos gabaritos mantendo as alternativas e explicações corretas. | prompt |
