# Volume I · Apostila

O [sumário analítico](../planejamento/SUMARIO.md) apresenta os conteúdos previstos. Nesta fase, a compilação serve para conferir títulos, ordem, referências internas e paginação. Cada arquivo em `capitulos/` começa com um aviso de planejamento, que deve ser removido quando o texto for escrito.

## Compilação local

Use uma instalação recente do TeX Live com pdfLaTeX, latexmk, Latin Modern e Babel com suporte a português. No Windows com TeX Live, os mesmos comandos funcionam em um terminal na raiz do projeto.

```sh
cd volume-1
latexmk -pdf -no-shell-escape -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

O PDF de trabalho fica em `volume-1/build/main.pdf`. Confira o sumário, as páginas alteradas e os avisos de `main.log`. O PDF consolidado será disponibilizado nas releases depois da revisão.

Consulte o [modelo de capítulo](../templates/capitulo.tex) e o [roteiro de revisão](../templates/REVISAO.md).
