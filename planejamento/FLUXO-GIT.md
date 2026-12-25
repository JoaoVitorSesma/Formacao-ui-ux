# Fluxo de trabalho e versões

## Branches e commits

O repositório é público. A inicialização mínima cria a base em `main`. As etapas seguintes passam por branches curtas e revisão por pull request. O mantenedor é o único responsável por integrar alterações.

| Escopo | Exemplo de branch |
|---|---|
| Estrutura e planejamento | `chore/estrutura-inicial`, `planejamento/matriz-hig` |
| Identidade editorial | `design/identidade-editorial` |
| Modelo e capítulos | `docs/padrao-capitulos`, `capitulo/14-concentricidade` |
| Prática | `exercicios/capitulo-14`, `lab/liquid-glass`, `derive/design-tokens` |
| Correções | `fix/cap14-legendas` |

Use `tipo(escopo): descrição` em português, com o tipo em inglês. Cada commit deve deixar uma alteração coerente que possa ser revisada isoladamente. Separe pesquisa, texto, diagramas e exercícios quando forem entregas distintas. Agrupe correções pequenas relacionadas. Não adicione trailers de coautoria nem assinaturas automáticas aos commits e PRs. Preserve os créditos de terceiros e a autoria registrada pelo Git.

| Tipos | Uso |
|---|---|
| `docs`, `design`, `style` | Conteúdo, decisões visuais e formatação |
| `feat`, `fix`, `refactor`, `perf` | Funcionalidade, correção, reorganização e desempenho |
| `test`, `build`, `ci` | Testes, compilação e integração contínua |
| `chore`, `revert` | Manutenção e reversão explícita |

Exemplos para o piloto

```text
docs(cap14): registra referências sobre cantos e espaçamento
design(cap14): compara curvas com a mesma distância interna
docs(cap14): inclui exercícios e gabaritos comentados
```

## Revisão e integração

1. Parta da versão atual de `main` e confira se há trabalho em andamento. Preserve alterações locais.
2. Publique os commits gradualmente na branch da etapa. Verifique o diff e os testes aplicáveis.
3. Abra um PR quando o conjunto estiver pronto para avaliação. Descreva objetivo, arquivos, decisões, evidências e pendências. Vincule a issue quando existir.
4. Faça ajustes no mesmo PR. Deixe o merge para o mantenedor, preferencialmente via **Create a merge commit** para preservar os commits. Squash fica reservado a alterações menores com histórico redundante.
5. Sem auto-merge, force push ou reescrita de histórico compartilhado. Evite alterar uma tag já publicada.

A configuração recomendada para `main` exige PR e bloqueia exclusão e force push. Enquanto houver um único mantenedor, não exigir a aprovação de um segundo revisor. Habilitar verificações obrigatórias depois de confirmar que executam no GitHub. Este documento descreve o fluxo acordado. A configuração técnica é feita nas regras do repositório.

## Produção editorial

O campo `estado` de [capitulos.csv](capitulos.csv) segue a sequência `planejado → pesquisa → rascunho → revisão → aprovado`. O campo `revisao` admite `pendente`, `em revisão`, `ajustes` ou `aprovada`. Uma revisão que pede mudanças pode trazer o capítulo de volta a rascunho. A aprovação depende da [lista de verificação](../templates/REVISAO.md) e da decisão do mantenedor.

## Tags e releases

Criar tags anotadas sobre commits validados de `main` depois do merge. As versões seguem uma convenção editorial. Uma correção usa o último número, uma ampliação usa o número intermediário e uma nova edição altera o primeiro. Abrir uma release quando houver uma entrega útil para os leitores, com notas de mudança e PDFs revisados quando disponíveis.

| Marco previsto | Entrega correspondente |
|---|---|
| `v0.1.0` | Estrutura inicial |
| `v0.2.0` | Identidade e modelo editorial |
| `v0.3.0` | Piloto do capítulo 14 |
| `v0.4.0` | Fundamentos, capítulos 1 a 12 |
| `v0.5.0` | Construção de interfaces, capítulos 13 a 35 |
| `v0.6.0` | Prática profissional, capítulos 36 a 60 |
| `v0.7.0` | Materiais complementares |
| `v0.8.0` | Laboratório interativo |
| `v0.9.0` | Auditoria geral |
| `v1.0.0` | Primeira edição completa |

Os marcos são previsões. Consulte as [releases publicadas](https://github.com/JoaoVitorSesma/Formacao-ui-ux/releases) para obter as versões disponíveis.

## Publicação da apostila

Depois do merge na `main`, o trabalho de publicação recupera o PDF da mesma execução validada e atualiza apenas `publicacao/Formacao_UI_UX_Volume_I.pdf`. A data de compilação da prévia é fixa para reduzir diferenças de metadados entre builds. Consulte o histórico do Git para saber quando o material mudou.

O trabalho de publicação exige permissão de escrita na `main` e não roda em pull requests. Se a branch avançar, a execução anterior não sobrescreve as mudanças novas. Se a proteção da branch bloquear o envio, inclua o PDF gerado em um PR de atualização da pasta `publicacao`. As alterações exclusivamente nessa pasta não iniciam nova publicação.
