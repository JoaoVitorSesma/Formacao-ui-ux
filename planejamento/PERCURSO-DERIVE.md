# Dérive · Da identidade ao teste final

**Roteiro de produção para os capítulos 19 a 60.** Cada linha sugere um exemplo a preparar e um modo de avaliar a compreensão. A [auditoria](AUDITORIA-CURRICULAR.md) identifica os fundamentos das páginas já escritas. Consulte os títulos completos no [sumário](SUMARIO.md) e a disponibilidade no [controle de capítulos](capitulos.csv).

Use uma mesma viagem fictícia. Pela manhã, a pessoa consulta o roteiro. Às 15h, participa da Oficina de azulejos na sala Sol. Depois, pretende conhecer a Estufa de Orquídeas. A reserva da oficina é distinta da anotação da visita ao jardim. Os dados vêm dos capítulos 12 e 15 a 18. Essa continuidade é uma escolha editorial, sem uso de dados reais.

## Como escolher o formato

- **Página impressa.** Quando a diferença é de forma, ordem, texto ou contraste, mostrar A e B no mesmo tamanho. Pedir uma previsão antes de revelar a explicação. Oferecer legendas que funcionem sem cor.
- **Sequência de quadros.** Quando o caminho importa, marcar origem, transformação e destino. Para estudar ritmo, usar cinco instantes de tempo e indicar também a posição. Para um gesto, separar distância percorrida de tempo decorrido.
- **Vista explodida.** Quando um elemento encobre outro, decompor os planos e depois recompor a tela. Marcar quais áreas aceitam toque, quais ficam inativas e o que o leitor de tela encontra.
- **Laboratório.** Quando a prova depende de agir, interromper, repetir ou mudar uma variável, oferecer controles, restauração, resultado textual e alternativa em papel. Testar a mesma decisão com movimento reduzido desde a primeira demonstração.
- **Vídeo oficial.** Quando o comportamento depende de uma implementação Apple, indicar o trecho e uma pergunta de observação. Explicar o essencial também no PDF. Diferenciar o que se observa na apresentação do que foi testado em aparelho.
- **Protocolo de pesquisa.** Quando a pergunta depende da percepção de alguém, registrar hipótese, tarefa neutra, resposta, ajuda e critério de revisão. Uma captura ou teste de software sozinho não demonstra compreensão.

## Nível II · Construção de interfaces

### Módulo 4 · A identidade que permite reconhecer

| Capítulo | Exemplo e formato | O que o leitor deve demonstrar |
|---|---|---|
| 19 · Identidade | Prancha do ícone do app, da marca da oficina e da ação de ver horários. Segundo ensaio em tamanhos de uso. | Identificar qual abre o Dérive, qual identifica o local e qual mostra a agenda. Relatar a pista utilizada. |
| 20 · Aparência | Pares claro e escuro da agenda com o mesmo conteúdo e os mesmos estados. | Distinguir vaga, seleção e confirmação nas duas aparências, inclusive sem a cor de destaque. |

**Primeira atividade do 19.** Apresente três silhuetas originais no contexto em que serão usadas. Peça “Abra o aplicativo da viagem e descubra o horário da estufa”. Registre a primeira ação em cada tela. Depois compare dois ícones candidatos para a mesma posição, mantendo tamanho, nome e vizinhos. Uma primeira escolha correta não demonstra preferência estética ou identidade memorável. Para investigar memória, repita o reconhecimento após uma tarefa intermediária, com a ordem dos vizinhos alterada.

### Módulo 5 · Onde está o ingresso?

| Capítulo | Exemplo e formato | O que o leitor deve demonstrar |
|---|---|---|
| 21 · Conteúdo | Duas listas de sessões, uma por sala e outra por horário. | Localizar Sol às 15h e explicar qual agrupamento atende quem conhece apenas a sala. |
| 22 · Controles | Laboratório com abrir, selecionar e salvar. | Alterar a seleção sem gravar e reconhecer o valor salvo após cancelar. |
| 23 · Navegação | Agrupar cartões com nomes trazidos das entrevistas. Depois testar a árvore de menus só com texto. | Distinguir a organização sugerida pelas pessoas da facilidade de encontrar o ingresso na proposta. Anotar primeiro caminho e retornos. |
| 24 · Formulários | Editor com dia e hora incompatíveis. Comparar mensagem no campo e resumo. | Corrigir o dado sem perder o restante e alcançar o campo pelo teclado. |
| 25 · Apresentação | Diagrama da folha de edição sobre a agenda. Abrir, arrastar, desistir e sair. | Dizer quando há rascunho, quem recebe foco e quando pedir confirmação. |
| 26 · Experiência | Mapa da jornada no hotel, trajeto e entrada. Incluir equipe da oficina, aplicativo e emissor. | Escolher onde prevenir a falta da cópia, quem pode resolver e como dispensar um lembrete. |
| 27 · Estados | Sequência de download iniciado, falha, resultado incerto e cópia verificada. Ensaiar sem som ou tato. | Indicar quando conferir o estado, quando tentar de novo e o que pode ser anunciado como sucesso. |

**Entrega da oficina 2.** Levar ao Volume IV o mapa com o ponto de prevenção e a condição que obrigaria a mudar a proposta. Reutilizar os requisitos da [Etapa I](../volume-4/01-diagnostico.md). A falha no download precisa continuar separada da escolha da sessão.

### Módulo 6 · O caminho entre duas telas

| Capítulo | Exemplo e formato | O que o leitor deve demonstrar |
|---|---|---|
| 28 · Gestos | Abrir e recolher o detalhe por gesto e por botão. Identificar início, limiar, soltura e cancelamento. | Repetir sem arrastar e prever a ação após soltar antes do limiar. |
| 29 · Microinterações | Cinco quadros do ingresso com elemento compartilhado. Comparar corte, zoom e transformação de forma. | Apontar o elemento que mantém a referência e retirar um movimento que concorre com a leitura. |
| 30 · Física | Sobrepor posição e velocidade à sequência. Alterar duração, curva e amortecimento separadamente. | Explicar por que a metade do tempo pode não coincidir com a metade do percurso e o que muda ao soltar o gesto. |
| 31 · Comportamento | Tabela de transições e ensaio da abertura interrompida, volta cancelada e barra adaptada à rolagem. | Restaurar sessão, foco e posição corretos. Interromper uma segunda vez sem duplicar a ação. |

**Perguntas para os vídeos.** Na [WWDC24, 1min34s](https://developer.apple.com/videos/play/wwdc2024/10145/?time=94), procure o elemento que permanece reconhecível durante o zoom. Na [WWDC23, 1min36s](https://developer.apple.com/videos/play/wwdc2023/10158/?time=96), observe o que ocorre com a velocidade após a soltura. Represente as duas respostas com setas e um gráfico antes de abrir o laboratório.

### Módulo 7 · Como recuperar a mesma tarefa

| Capítulo | Exemplo e formato | O que o leitor deve demonstrar |
|---|---|---|
| 32 · UX Writing | Dois avisos para “sem conexão” e “sem cópia”. Teste de compreensão em voz alta. | Explicar, com palavras próprias, se já pode apresentar o documento e qual é a próxima ação. |
| 33 · Acessibilidade | Roteiro de foco, voz, texto ampliado, redução de movimento e de transparência. | Concluir sem exigir gesto preciso, cor, vibração ou movimento. Registrar separadamente simulador e aparelho real. |
| 34 · Informação | A mesma visita na agenda, no mapa e na linha do tempo. Disponibilizar lista textual equivalente. | Identificar horário, duração e trajeto sem depender do gráfico. |
| 35 · Adaptação | Recuperar a sessão depois de mudar a orientação, dividir a janela e trocar de aparelho. | Distinguir seleção sincronizada de documento armazenado só no primeiro aparelho. |

**Entrega da Etapa II.** Guardar no Volume IV um fluxo principal, um percurso interrompido e uma alternativa acessível. Anotar origem, destino, o que permanece, o que depende de rede e como confirmar a recuperação.

## Nível III · Prática profissional

### Módulo 8 · Liquid Glass e profundidade

| Capítulo | Exemplo e formato | O que o leitor deve demonstrar |
|---|---|---|
| 36 · Materiais | Vista explodida da agenda e recomposição sem efeitos ópticos. | Localizar a navegação e prever o que cada plano pode encobrir. |
| 37 · Liquid Glass | Observar [a adaptação do material na WWDC25](https://developer.apple.com/videos/play/wwdc2025/219/?time=360) sobre dois fundos. | Justificar onde usar um controle flutuante e onde manter o conteúdo livre de vidro. |
| 38 · Óptica | Diagrama de luz, fundo, distorção e contorno. Alterar um parâmetro por vez. | Separar fenômeno físico, ilustração e comportamento descrito pela Apple. |
| 39 · Geometria | Quadros de expansão e união de ações. Marcar o centro, o recuo e os alvos antes e depois. | Apontar quando os desenhos parecem unidos e se as ações ainda podem ser distinguidas. |
| 40 · Aplicação | Deslizar o nome e a hora sob uma barra, com fundo claro, escuro e fotográfico. | Indicar o trecho crítico e manter a última linha legível com superfície opaca. |
| 41 · Implementação nativa | Prova no SDK documentado, com registro do ambiente e do caminho alternativo. | Verificar interação no sistema compatível e concluir a tarefa quando o efeito não está disponível. |
| 42 · Aproximação web | Mesma tarefa com e sem desfoque no navegador. | Identificar as diferenças da simulação e verificar foco, contraste e custo de renderização. |

### Módulo 9 · A página que apresenta a viagem

| Capítulo | Exemplo e formato | O que o leitor deve demonstrar |
|---|---|---|
| 43 · Direção de arte | Comparar uma página de divulgação e a tela operacional do ingresso. | Dizer onde a narrativa convida a explorar e onde atrasaria uma ação urgente. |
| 44 · Rolagem | Apresentar o percurso do dia por paralaxe, fixação e revelação. Incluir leitura linear. | Encontrar a informação sem percorrer toda a animação e voltar ao ponto anterior. |
| 45 · Cursor e toque | Revelar uma prévia ao passar o ponteiro, focar com teclado e tocar. | Abrir e fechar a mesma informação nos três modos, sem ativação acidental. |
| 46 · Experiência cinematográfica | Sequência tipográfica de chegada com pausa e composição estática. | Recuperar o nome e o horário mesmo ao pular a reprodução ou manter o áudio desligado. |
| 47 · 3D | Passeio virtual com ponto de vista fixo e alternativa em planta. | Identificar a entrada correta mesmo sem renderização 3D. Explicar a escolha de câmera. |

### Módulo 10 · Avaliar uma proposta gerada por IA

| Capítulo | Exemplo e formato | O que o leitor deve demonstrar |
|---|---|---|
| 48 · Homogeneização | Ocultar a origem e comparar duas telas pelo texto, estados e organização. | Identificar um padrão genérico e demonstrar o custo na tarefa sem inferir autoria. |
| 49 · Direção e instruções | Repetir o pedido com a mesma tarefa e variar apenas a instrução sobre cópia ausente. | Relacionar uma mudança no pedido ao comportamento observado e registrar limitações da comparação. |
| 50 · Componentes | Gerar a lista com componentes e estados permitidos. | Localizar uma variante inventada, uma transição incoerente ou uma promessa indevida de acesso offline. |
| 51 · Auditoria | Reproduzir a sessão das 15h no resultado gerado, com teclado, falha e movimento reduzido. | Demonstrar uma falha reproduzível, corrigir e repetir o teste sem regressão na outra sessão. |

### Módulo 11 · Da intenção à implementação

| Capítulo | Exemplo e formato | O que o leitor deve demonstrar |
|---|---|---|
| 52 · Sistema de design | Matriz de variantes do ingresso e regras de mudança. | Decidir se uma nova condição exige componente, variante ou apenas conteúdo. |
| 53 · Tokens | Associar cada valor de tempo e cor a uma intenção e a uma alternativa. | Alterar uma preferência sem quebrar a distinção entre disponível e pendente. |
| 54 · Figma | Protótipo com saída, cancelamento, falha e retorno. | Entregar a outra pessoa uma tarefa que possa ser iniciada sem revelar o caminho. |
| 55 · Especificação | Anotar dimensões, estados, sequência, foco e unidades na passagem para código. | Conferir o comportamento em execução e registrar divergências com o protótipo. |
| 56 · Ecossistema Apple | Abrir uma visita a partir de um widget ou atalho, inclusive com sessão vencida. | Recuperar o destino após autenticação sem expor o ingresso numa superfície pública. |

### Módulo 12 · Fechar a investigação

| Capítulo | Exemplo e formato | O que o leitor deve demonstrar |
|---|---|---|
| 57 · Desempenho | Linha do tempo de toque, primeira resposta, ação disponível e arquivo verificado. | Distinguir espera percebida de entrega e registrar equipamento e condições. |
| 58 · Pesquisa avançada | Protocolo moderado, síntese de registros e plano de experimento em separado. | Calcular autonomia, erros e abandono. Explicar por que uma amostra exploratória não decide um teste A/B. |
| 59 · Auditoria | Tabela de problemas com evidência, impacto, alcance e teste de retorno. | Justificar por que um ingresso trocado tem prioridade sobre uma hesitação estética. |
| 60 · Dérive | Dossiê com necessidade, alternativa, decisão, protótipo, teste e estado de validação. | Defender a solução, apresentar uma hipótese refutada e explicitar o que ainda precisa ser medido. |

**Entrega da Etapa III.** A equipe deve conseguir rastrear a decisão até a observação que a motivou. Para um estudo exclusivamente didático, marcar hipóteses, dados simulados e avaliações pendentes. Se não houve refutação observada, apresentar um resultado hipotético que levaria a rever a decisão e identificá-lo como tal.
