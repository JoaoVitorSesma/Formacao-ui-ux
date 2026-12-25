# Volume I · Apostila

## Ler e atualizar

[**Abrir o PDF atual**](../publicacao/Formacao_UI_UX_Volume_I.pdf). A pasta `publicacao` acompanha o repositório. Para ler, basta um visualizador de PDF.

No PowerShell, dentro da pasta clonada, execute depois que a publicação na `main` terminar

```powershell
git switch main
if ($LASTEXITCODE -eq 0) { git pull --ff-only origin main }
if ($LASTEXITCODE -eq 0) { Start-Process .\publicacao\Formacao_UI_UX_Volume_I.pdf }
```

Se o Git avisar sobre alterações locais, preserve seu trabalho antes de tentar novamente. Edite os fontes LaTeX. O arquivo em `publicacao` é gerado automaticamente.

## Conferir uma proposta antes do merge

1. Entre no GitHub e abra [Validar formação](https://github.com/JoaoVitorSesma/Formacao-ui-ux/actions/workflows/validar.yml).
2. Selecione a execução concluída com sucesso da branch desejada. A `main` contém o material integrado. A execução do PR mostra as edições propostas.
3. No resumo, clique em **Baixar prévia em PDF (ZIP)** ou procure **Apostila-Volume-I** na seção **Artifacts**. Extraia o arquivo `Formacao_UI_UX_Volume_I.pdf`.

A prévia fica disponível por 30 dias a cada nova execução com envio bem-sucedido. Execuções anteriores à inclusão dessa etapa não trazem o anexo. Baixe uma cópia se quiser guardar a prova por mais tempo. As edições consolidadas poderão ser disponibilizadas nas [releases](https://github.com/JoaoVitorSesma/Formacao-ui-ux/releases).

## Gerar no computador

Use Python 3.10 ou mais recente e uma instalação atual do TeX Live que inclua pdfLaTeX, latexmk, Latin Modern, Babel com português, PSNFSS, fancyhdr e PGF/TikZ. Consulte as dependências para Ubuntu no [workflow](../.github/workflows/validar.yml).

Na raiz do projeto, no PowerShell do Windows, execute

```powershell
py -3 scripts/previa.py
Start-Process .\volume-1\build\previa.pdf
```

Em Linux ou macOS, execute `python3 scripts/previa.py`. A saída é `volume-1/build/previa.pdf` em todos os sistemas.

O índice usa o [controle de produção](../planejamento/capitulos.csv) e o [sumário](../planejamento/SUMARIO.md). Todos os títulos aparecem no plano. Os textos em rascunho, revisão ou aprovados entram na íntegra com a numeração original e a indicação do estado. A amostra gráfica sai automaticamente quando o capítulo 14 recebe um texto próprio.

## Compilação de controle

Na raiz do projeto, use os comandos abaixo para verificar também as páginas reservadas aos capítulos em planejamento.

```sh
cd volume-1
latexmk -pdf -no-shell-escape -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

O arquivo de controle fica em `volume-1/build/main.pdf`. Verifique o sumário, os avisos de compilação e as páginas afetadas. Os arquivos de `build/` são gerados localmente e ficam fora do Git.

[Identidade editorial](../planejamento/IDENTIDADE-EDITORIAL.md) · [Como escrever um capítulo](../templates/README.md) · [Modelo LaTeX](../templates/capitulo.tex) · [Roteiro de revisão](../templates/REVISAO.md)
