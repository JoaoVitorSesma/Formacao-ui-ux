# Como escrever um capítulo do Volume I

Comece pela decisão que o leitor precisa tomar. No [capítulo 14](../volume-1/capitulos/14-curvas-arredondamentos-e-concentricidade.tex), a tarefa é manter uma moldura regular. Na atividade, a pessoa precisa escolher uma forma que continue funcionando quando o texto cresce.

## [INÍCIO] Localize o trabalho

1. Confira a linha do capítulo em [capitulos.csv](../planejamento/capitulos.csv), os subtópicos no [sumário](../planejamento/SUMARIO.md) e o arquivo indicado na coluna `arquivo`.
2. Ao iniciar a pesquisa, atualize o estado e registre as [fontes](../referencias/README.md). A [matriz](../planejamento/MATRIZ-DE-COBERTURA.md) distingue o que já foi verificado do que falta investigar.
3. Para iniciar a redação, conserve o título e a etiqueta `cap:...` existentes. Substitua o aviso de planejamento pelo corpo do [modelo LaTeX](capitulo.tex). Atualize o comentário de estado e o CSV para `rascunho`. Substitua os textos entre colchetes, os desenhos de teste e o identificador da figura.

## [LEITURA] Construa a explicação

| Momento | Pergunta de quem estuda | Exemplo do Dérive |
|---|---|---|
| Entrada | O que vou conseguir decidir? O que preciso saber? | Manter a espessura de uma moldura. Relembrar o significado de raio. |
| Observação | Onde devo olhar antes de ler a conclusão? | Seguir a lateral até a diagonal do canto. |
| Explicação | Por que isso acontece e onde a explicação deixa de valer? | Construir dois arcos a partir de um centro. Delimitar o modelo circular. |
| Aplicação | Como escolher quando a tarefa muda? | Distinguir um botão independente de uma curva que acompanha o contêiner. |
| Prática | O que posso mudar e como vou conferir o resultado? | Prever as medidas para outra altura e testar um rótulo longo. |
| Revisão | Consigo repetir o raciocínio sem rever o exemplo? | Explicar por que a primeira captura é insuficiente. |

Use títulos que respondam ao assunto do capítulo. A sequência pode ocupar uma seção ou várias páginas. Um aprofundamento técnico deve declarar hipóteses, unidades e limites. A explicação principal precisa continuar compreensível para quem pular a demonstração ou estiver offline.

## [FONTES] Identifique a origem da decisão

- **Apple.** Cite a seção, a plataforma e a versão pertinente. Distinga a apresentação de design, a orientação das HIG e o comportamento documentado de uma API.
- **Fundamento.** Mostre a construção e as condições em que o resultado vale. No exemplo, 28 e 12 são medidas didáticas.
- **Comparação.** Preserve conteúdo, tarefa, escala e estado. Se comparar sistemas com várias diferenças, descreva o conjunto e evite atribuir o resultado a uma única causa.
- **Dérive.** Diga qual necessidade motivou a escolha, como testá-la e em que situação seria melhor rever a decisão.

Use o termo em inglês na primeira ocorrência quando isso ajudar a consultar a documentação. Inclua a referência perto da afirmação com `\fonteEstudo{URL}{Título e seção}`. Registre fonte e direitos de reprodução separadamente.

## [FIGURAS] Faça a comparação sobreviver à impressão

O [estilo](../volume-1/editorial/capitulo.tex) mantém os dois desenhos e a legenda na mesma página. Cada lado dispõe de 79,2 mm. Use uma etiqueta exclusiva e cite a figura com `\ref{fig:...}`. A numeração, as letras A e B e o destino do link de retorno são automáticos.

Se o texto interno ficar pequeno, mostre o detalhe em uma nova figura. Identifique a diferença também por palavras, contornos ou marcas. Em capítulos de movimento, compare o início, a transição e o resultado. Mostre como concluir a mesma tarefa com menos movimento. Em estudos com IA, registre o pedido, o modelo, a data e as condições, e teste a tarefa no resultado produzido.

## [UX] Leve a hipótese ao teste

Consulte a [pauta de revisão dos textos existentes](../planejamento/AUDITORIA-CURRICULAR.md) ou o [percurso de produção](../planejamento/PERCURSO-DERIVE.md). Diga quem está tentando fazer o quê, qual pista muda entre A e B e qual resultado justificaria rever a proposta. Separe a conclusão com ajuda do acerto na primeira tentativa. Identifique exemplos inventados antes de apresentar resultados.

Para movimento, escolha o que se precisa ver. Se o ritmo importa, marque os instantes, a posição e a curva. Se a dúvida é de profundidade, separe planos e recomponha a imagem. Confira o que ocorre se a pessoa parar ou voltar. Observe a tarefa com e sem efeitos. Os [quadros](../planejamento/quadros-ingresso.svg) e a [vista explodida](../planejamento/planos-ingresso.svg) são referências de método.

## [PRÁTICA] Feche a explicação

Inclua uma pergunta para recuperar a ideia principal e outra situação em que seja preciso adaptá-la. Se houver atividade, mantenha o mesmo identificador nos dois arquivos do Volume III, como em [cap14-q01](../volume-3/exercicios/cap14-q01.md) e no [gabarito](../volume-3/gabaritos/cap14-q01.md). Explique como avaliar uma alternativa válida.

Conclua com `\voltarAoPlano`. [Compile as duas edições](../volume-1/README.md), percorra os links em ambos os sentidos e use a [lista de revisão](REVISAO.md). Registre os testes e os limites no PR. A aprovação cabe ao mantenedor.
