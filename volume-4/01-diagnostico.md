# Etapa I · Como reconhecer o ingresso certo?

[Volume I · capítulo 12](../publicacao/Formacao_UI_UX_Volume_I.pdf) · [Atividades](../volume-3/) · [Laboratório 12](../laboratorio/)

**Diagnóstico inicial do Dérive · em revisão.** O cenário é fictício. Os nomes, as mensagens e os percursos foram criados para estudo. Ainda precisamos descobrir como viajantes de fato recebem, guardam e conferem seus ingressos.

## Ficha preenchida

Na entrada da Oficina de azulejos, em 18 de maio, alguém do grupo empresta o celular com a lista de ingressos aberta. A pessoa na fila sabe que sua sessão é a das 15h. O aparelho está sem sinal. A oficina aceita a cópia local neste exercício.

| Sessão | Sala | Documento fictício | Condição inicial |
|---|---|---|---|
| 10h | Mar | R41 | Cópia presente |
| 15h | Sol | K82 | Cópia presente ou ausente, conforme a rodada |

**Problema.** A lista A mostra o nome da oficina e a sala. Quem recebeu “Nos vemos às 15h!” precisa descobrir qual linha corresponde à hora. O detalhe pode resolver a dúvida e ainda assim faltar o documento. Vamos investigar esses dois obstáculos separadamente.

| Quem usa | Necessidade a investigar | O que poderia mudar o diagnóstico |
|---|---|---|
| Pessoa que recebeu a hora | Identificar a turma sem abrir cada ingresso | O convite pode trazer também o nome da sala. |
| Pessoa que recebeu a sala | Reconhecer a sala mesmo com texto ampliado | As turmas podem ocupar a mesma sala em horas diferentes. |
| Quem prepara o telefone antes da visita | Perceber se falta uma cópia enquanto ainda há internet | O emissor pode exigir validação online ou fornecer entrada impressa. |

Uma pergunta para a primeira entrevista é “Na última vez em que apresentou um ingresso, o que precisou conferir e onde encontrou essa informação?”. Dispense o envio de bilhetes e códigos reais. A resposta pode revelar uma pista ausente nas duas propostas.

## Requisitos e percursos

| ID | Decisão provisória | Como conferir |
|---|---|---|
| R1 | Associar cada sessão ao próprio documento, independentemente da ordem. | Inverta a lista. Escolher 15h deve levar a Sol e, com a cópia, a K82. Nunca mostrar R41 para essa sessão. |
| R2 | Oferecer pistas distintas na mesma linha. | Compare A (sala) com B (hora e sala). Em B, confira se o título, a hora e a sala continuam legíveis em 320 pixels CSS com texto a 200%. |
| R3 | Conservar a origem ao voltar. | Abra um item pelo teclado, volte e confira o foco nessa mesma linha. Na proposta do roteiro, voltar deve recuperar o compromisso. |
| R4 | Distinguir a informação da sessão do arquivo disponível para uso. | Sem rede e sem cópia, manter 15h e Sol. Explicar a ausência, permitir voltar e impedir a apresentação. Reconectar, baixar e conferir K82. |

**Prioridade.** Verifique R1 antes de discutir a rapidez da escolha. Abrir a sessão correta e receber outro documento pode passar despercebido até a entrada. Em seguida, teste o bloqueio de R4. Só compare a identificação nas listas com as duas cópias presentes.

1. **Escolha direta.** Em B, abrir a sessão das 15h, conferir Sol e K82 e simular a apresentação.
2. **Engano reparado.** Abrir 10h, reconhecer Mar e R41, voltar à mesma linha e abrir 15h. Registrar uma volta, uma primeira escolha incorreta e um desfecho correto.
3. **Cópia ausente.** Abrir 15h, ler a orientação e voltar. Se o sinal retornar, abrir 15h novamente, simular a reconexão e baixar. Sem sinal, encerrar sem apresentar e registrar o bloqueio. No produto seria preciso confirmar com o emissor qual alternativa é válida.
4. **Outra origem, só no papel.** Partir do compromisso das 15h no roteiro e abrir seu ingresso. Ao voltar, recuperar o compromisso. Faça o ensaio com os cartões das figuras 12.6 e 12.8.

## Como confrontar a proposta

Use os esboços da figura 12.1. Diga “Você chegou à oficina das 15h. Mostre o ingresso ao atendente”. Mantenha a tarefa, a tela inicial e as cópias. Distribua a posição do alvo entre as versões e evite apresentar as duas à mesma pessoa ao avaliar a primeira escolha. Registre a ajuda e as desistências. Os números da figura 12.12 servem apenas para praticar a análise.

| Versão e ordem | Cópias no início | Primeira abertura | Voltas | Bloqueios | Ajuda | Apresentação ou motivo de saída |
|---|---|---|---|---|---|---|
| A ou B · ___ | ___ | ___ | ___ | ___ | ___ | ___ |

**Caso que obriga a rever B.** Se as duas salas oferecerem a oficina às 15h, a hora deixa de distinguir as reservas. Descubra se o convite traz a sala ou outra referência que a pessoa reconheça. Se ninguém tiver essa informação, a confirmação da reserva também precisa mudar.

**Próxima rodada.** Compare no papel o aviso de cópia ausente na lista com o aviso apenas no detalhe. Faça a tarefa começar no hotel. O laboratório atual começa na fila e simula apenas a recuperação no detalhe. Permanecem em aberto a navegação nativa, a validade do documento, a persistência após fechar o aplicativo e os testes com participantes.

## Ficha para outro fluxo

Copie as perguntas, anexe dois esboços e preencha uma linha da tabela de tentativas. Separe o que observou do que ainda é hipótese.

- Quem está tentando fazer o quê, com qual informação e em que condição?
- Onde a tarefa começa e como saber que terminou?
- Qual seria o erro de maior impacto? Que regra o impediria?
- O que deve permanecer ao voltar, falhar ou repetir a ação?
- O que muda entre A e B? O que permanece igual?
- Qual resultado levaria você a mudar a proposta? O que falta confirmar e com quem?

O método segue o [ciclo de design da Apple](https://developer.apple.com/tutorials/develop-in-swift/explore-the-app-design-cycle) e a [orientação de teste moderado do GOV.UK](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing). As prioridades e as regras R1 a R4 são decisões desta atividade.
