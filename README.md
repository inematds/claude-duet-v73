# Claude Duet

[![Curso Claude Duet](assets/img/capa.jpg)](https://inematds.github.io/claude-duet-v73/)

**[Português](https://inematds.github.io/claude-duet-v73/) · [English](https://inematds.github.io/claude-duet-v73/en/) · [Español](https://inematds.github.io/claude-duet-v73/es/)**

Sete aulas abertas do INEMA Learning v7.3. Aprenda a passar contexto, conectar fontes autorizadas, definir aprovações, testar habilidades e planejar o ritmo de trabalho do Claude Duet.

## O processo, do início ao fim

1. 🧠 Abra o [curso](https://inematds.github.io/claude-duet-v73/) e percorra o mapa das peças.
2. 🧠 Siga as práticas com os arquivos das tags `aula1` a `aula7` no [kit](https://inematds.github.io/claude-duet-kit/guia/).
3. ⚙️ Para conferir as saídas localmente, rode `bash captura/capturar.sh ../claude-duet-kit`.
4. ⚙️ Se atualizar os textos, rode `python3 ~/.agents/skills/formato-curso-v73/scripts/traduzir.py . en es` e `python3 scripts/localizar-kit.py` com as tags do kit atualizadas.
5. ⚙️ Gere pelo JSON com `python3 gerar.py`, `python3 gerar.py --lang en` e `python3 gerar.py --lang es`.
6. ⚙️ Confira com `python3 validar.py --links` e repita com `--lang en` e `--lang es`. Rode o portão da skill `formato-curso-v73` com `node ~/.agents/skills/formato-curso-v73/scripts/conferir-tela.cjs .`.

[Documentação oficial da Anthropic](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) · INEMA.CLUB, aberto e gratuito.

## Mais no INEMA.CLUB

- [Ficha completa deste curso](https://www.inema.club/cursos/399-claude-duet-o-claude-que-adianta-o-trabalho-sem-decidir-por-voce/)
- [Guia: como aprender inteligência artificial](https://www.inema.club/aprender-inteligencia-artificial/)
- [Todos os cursos](https://www.inema.club/cursos/)
