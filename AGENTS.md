# Instruções para agentes

## [CORE] Antes de editar

Leia este arquivo curto e consulte [STATUS](planejamento/STATUS.md). Confira a base, a branch, as alterações locais e as instruções do diretório afetado. Preserve o trabalho existente. Este repositório é público. Use dados fictícios e mantenha fora do Git segredos, arquivos privados do Dérive e recursos sem permissão de redistribuição.

## [NAV] Leitura por tarefa

| Tarefa | Consultar |
|---|---|
| Capítulo | [Modelo de capítulo](templates/README.md), [instruções do Volume I](volume-1/AGENTS.md), linha em [capitulos.csv](planejamento/capitulos.csv) e trecho do [sumário](planejamento/SUMARIO.md) |
| Edição do PDF | [Identidade editorial](planejamento/IDENTIDADE-EDITORIAL.md) e [compilação](volume-1/README.md) |
| Laboratório | [Instruções do laboratório](laboratorio/AGENTS.md) e exemplo correspondente |
| Revisão, exercícios ou Dérive | README do volume e capítulo de origem |
| Escopo ou decisão de projeto | Seções relevantes do [documento mestre](planejamento/DOCUMENTO-MESTRE.md) e [decisões](planejamento/DECISOES.md) |
| Contribuições e versões | [Fluxo Git](planejamento/FLUXO-GIT.md) e [guia de contribuição](CONTRIBUTING.md) |

Para localizar o piloto, busque `**14.` no sumário e `^14,` no CSV. Aprofunde a leitura apenas nas referências necessárias à tarefa.

## [GIT] Histórico e integração

- Trabalhe em uma branch temática a partir de `main`. Continue na mesma branch ao corrigir o PR.
- Faça commits progressivos por mudança lógica, com `tipo(escopo): descrição em português`. Confira o diff de cada etapa.
- Não acrescente trailers de coautoria, assinaturas automáticas ou publicidade a commits e PRs. Preserve autoria real e créditos obrigatórios.
- Abra um PR por entrega revisável, com evidências e limites. O mantenedor faz o merge. Não use auto-merge, force push, reescrita de histórico compartilhado ou publicação antecipada de versões.

## [EDIT] Conteúdo

Escreva em português brasileiro e apresente termos técnicos em inglês quando ajudarem a consultar a documentação. O sumário descreve o plano. O CSV registra o andamento.

## [DESIGN] Critérios visuais

Priorize as diretrizes da Apple, a legibilidade, a acessibilidade e o propósito de cada interação. Crie exemplos originais e compare a mesma tarefa sob condições equivalentes.

## [SOURCE] Evidências

Registre fontes, versões, datas e direitos de uso em [referencias](referencias/). Diferencie diretriz oficial, fundamento, interpretação e decisão do Dérive. Não invente medidas, testes ou resultados.

## [AI] Revisão de interfaces

Confira o comportamento real, os estados de erro e a coerência com os componentes definidos. Remova ornamentos sem função, texto genérico e repetições. Evite deduzir a autoria de uma interface pela aparência.

## [QA] Verificação

Execute `python3 scripts/validar.py` na raiz. Para LaTeX, [compile](volume-1/README.md) e inspecione as páginas afetadas. Para interfaces, teste os fluxos relevantes. Informe verificações pendentes no PR.

## [HANDOFF] Continuidade

Ao concluir uma etapa, atualize STATUS e CHANGELOG. Registre decisões duradouras em DECISOES e alterações de capítulo no CSV. Informe o que mudou, como foi validado e o próximo passo.
