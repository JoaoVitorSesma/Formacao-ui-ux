# Volume I · Produção editorial

Aplique também as [regras gerais](../AGENTS.md). Leia a linha do capítulo no [controle de produção](../planejamento/capitulos.csv) e os subtópicos correspondentes no [sumário](../planejamento/SUMARIO.md).

## [TEX] Edição

- Preserve o identificador `cap:...`, o número e a ordem de inclusão em `main.tex`. Ao renomear, sincronize os índices.
- Parta do [roteiro de escrita](../templates/README.md) e do [modelo LaTeX](../templates/capitulo.tex). Relacione a explicação a uma tarefa concreta, compare alternativas e inclua uma aplicação no Dérive quando pertinente.
- Remova o aviso de capítulo planejado ao iniciar a redação. Atualize o CSV na mesma entrega. Marque aprovação apenas após a revisão do mantenedor.
- Identifique a origem de fórmulas, recomendações, figuras e exemplos de código. Trate aproximações matemáticas e efeitos web como modelos didáticos. Registre exercícios e soluções em diretórios separados no Volume III.

## [PDF] Revisão

Gere a prévia de leitura e a compilação de controle conforme a [receita de compilação](README.md). Confira o estado do capítulo no CSV e o destino dos links da prévia. Inspecione sumário, texto, equações, margens, legendas, imagens e referências cruzadas. Use a [lista de revisão](../templates/REVISAO.md) e registre no PR as páginas verificadas e as limitações. Mantenha PDFs intermediários em `build/`.
