# Identidade editorial do Volume I

Proposta para avaliar a capa, a leitura em A4 e as comparações do capítulo 14. A [prévia](../volume-1/README.md) usa a mesma base tipográfica da compilação integral.

## O que vale conferir na prova

1. **Capa.** Em tamanho de miniatura, ainda dá para identificar a obra? A grade de construção se transforma em um ícone de navegação azul. A imagem introduz o estudo das proporções e dos materiais.
2. **Comparação.** Antes de ler a resposta, acompanhe a borda do evento nos dois desenhos. As laterais retas devem coincidir e o canto deve mudar. Na ampliação, identifique os centros sem depender da cor.
3. **Leitura.** Compare as páginas em largura de tela, a 100% e em impressão A4. Verifique se o corpo, as legendas e a equação se distinguem e se o azul conserva contraste em tons de cinza.
4. **Navegação.** Siga o link do fim do capítulo para o segundo nível e volte ao texto pelo título do capítulo 14.

## Especificação da proposta

| Elemento | Escolha | Motivo |
|---|---|---|
| Página | A4 vertical, uma coluna, 22 mm nas laterais, 28 mm no topo e 26 mm na base | A largura útil de 166 mm comporta duas figuras de 79,2 mm com intervalo de 7,6 mm. |
| Fonte | Família sem serifa do pacote `helvet` com Nimbus Sans no PDF gerado pelo TeX Live. Latin Modern nas fórmulas. | Mantém a leitura próxima à dos exemplos de interface sem distribuir fontes proprietárias da Apple. |
| Escala em pontos TeX | 40 na capa, 29 nos títulos, 16 nos intertítulos, 13 nas aberturas, classe de 11 no corpo, 10 nas notas e 9 na navegação | Separa as perguntas de estudo das explicações e das fontes. |
| Texto e links | Tinta `#101B31`, texto secundário `#47566D`, azul `#214FCA` sobre branco | Os links também são identificados pelo contexto e pelos números de página. |
| Figuras | Uma variável por comparação, condições iguais e identificação A/B | O leitor pode atribuir a diferença ao parâmetro estudado. |
| Legendas | Medidas, unidades e condições de comparação junto à imagem | A figura continua útil em uma consulta isolada. |

## Alternativas avaliadas

A estrutura inicial usava Latin Modern com serifas e margens laterais de 25 mm. A proposta usa uma fonte sem serifa e amplia em 6 mm a largura de composição. A mudança permite manter as duas ilustrações e suas descrições lado a lado. A capa usa um PNG de 1536 × 1024 pixels a 210 mm de largura. O detalhe do canto continua vetorial em TikZ.

[Estilo compartilhado](../volume-1/editorial/estilo.tex) · [Capa](../volume-1/editorial/capa.tex) · [Comparações](../volume-1/capitulos/14-curvas-arredondamentos-e-concentricidade.tex) · [Registro de recursos](../referencias/recursos.csv)

## Próxima revisão

O [piloto](../volume-1/capitulos/14-curvas-arredondamentos-e-concentricidade.tex) aplica o [modelo de capítulo](../templates/README.md) e introduz a distinção entre cantos circulares e contínuos. As figuras permitem comparar o arco circular com um modelo de curvatura contínua. A impressão física e a leitura em um telefone real ainda precisam ser avaliadas.
