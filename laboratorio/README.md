# Laboratório interativo

## 1 · Editar uma visita

Baixe [01-roteiro.html](01-roteiro.html) e abra o arquivo em um navegador. A simulação usa horários fictícios, não envia dados e mantém a edição apenas enquanto a página estiver aberta.

1. Observe o bilhete das 10h. No campo **Início**, escolha **11h30**. Antes de acionar o botão, registre o que espera que aconteça.
2. Salve, leia a resposta e selecione **Ver roteiro**. Compare os dois horários. Use **Editar novamente** para voltar.
3. Selecione **Restaurar valores**. Em **Preparar a demonstração**, marque a versão B. Feche o painel e repita o percurso. Somente o texto do botão de salvar muda entre A e B.
4. Restaure o exemplo, marque **Simular uma falha na próxima gravação** e altere o horário. Tente salvar. Observe o que permanece no campo e escolha **Tentar novamente**.

Use Tab para percorrer os controles, setas para escolher opções e espaço ou Enter para acionar os botões. A espera é de 900 milissegundos nas duas versões. O tempo é fictício e serve para observar o estado de gravação. O botão de restauração cancela a espera e volta à versão A, com o roteiro às 10h.

### Como conferir a interação

A função `gravar` em [01-roteiro.html](01-roteiro.html) copia o horário do campo para o roteiro somente após o sucesso. O estado de falha conserva a escolha. O bilhete é independente. O caso de resposta incerta proposto na [atividade 03](../volume-3/exercicios/cap01-q03.md) é uma extensão no papel.

Sem JavaScript, use a alternativa textual no arquivo. Sem computador, copie os cartões das figuras 1.1 e 1.3 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). Mostre o primeiro cartão, peça uma previsão e revele um dos dois desfechos. Para avaliar um rótulo, evite mostrar a outra versão antes da resposta.

## 2 · Ponto de encontro

Baixe [02-encontro.html](02-encontro.html) e abra a cópia local no navegador. O mapa é um desenho fictício, sem escala. O protótipo não acessa a localização do aparelho, não precisa de conexão e não envia convites.

1. Comece na Saída Norte, junto à Praça do Relógio. Use Tab para mover o foco até a Sul. Observe que a marca de seleção continua em Norte.
2. Ative **Saída Sul** com Enter, espaço ou toque. Confira o Jardim do Lago, o marcador abaixo da estação e a hora de 17h30. Abra **Ver convite** e confira a frase inteira.
3. Desfaça e refaça a troca na prévia. Volte à edição. Escolher de novo a mesma saída preserva o histórico. Uma nova escolha após desfazer substitui as etapas seguintes.
4. Marque **Ocultar o mapa** e repita a tarefa. Amplie a fonte ou ative a redução de movimento no sistema. O texto deve bastar para explicar o lugar. Use **Restaurar valores** para recomeçar.

A função `renderizar` lê a escolha atual e atualiza o marcador, o resumo e o convite. O marcador se desloca em 220 ms quando a preferência do sistema permite movimento. O texto muda imediatamente. A duração é uma escolha do protótipo. A animação não representa uma rota. A página não reproduz resposta tátil nativa.

Sem JavaScript, leia o exercício alternativo no arquivo. Sem navegador, use as fichas da figura 2.7 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf) e o quadro de observação da [atividade 03](../volume-3/exercicios/cap02-q03.md). O histórico fica na memória e desaparece ao recarregar a página.

## 3 · O bilhete de Serra Azul

Baixe [03-bilhete.html](03-bilhete.html) e abra a cópia local em um navegador. Os horários, as pessoas e o embarque são fictícios. O arquivo funciona sem conexão e não armazena dados de viagem.

1. Com **Papel** selecionado, procure a plataforma antes de abrir o bilhete. Use **Abrir bilhete**. Compare o número da plataforma com o do assento no documento.
2. Mude para **Plano**. O destino e o estado aberto devem permanecer. Compare **Minimalismo**, **Brutalismo** e **Neumorfismo**. As variantes mudam conjuntos de características. Para isolar o efeito de uma pista, repita a [atividade 01](../volume-3/exercicios/cap03-q01.md).
3. Em **Vidro fosco**, compare a paisagem sob o cartão com **Usar base opaca**. O exercício usa CSS. O fundo fica sólido em navegadores sem o filtro ou sem indicação de que a transparência é permitida. A simulação não implementa Liquid Glass nem avalia o visionOS.
4. Na segunda parte, alterne o fundo e a opacidade. A amostra com o rótulo “Abrir bilhete” é uma ilustração, separada do botão interativo. Uma combinação tem contraste deliberadamente baixo. O resultado numérico aparece em texto separado. Confira a [atividade 03](../volume-3/exercicios/cap03-q03.md).
5. Use **Restaurar valores** para fechar o bilhete, voltar ao papel e recuperar o fundo branco com 40% de preto.

Com o teclado, use Tab para mudar de grupo, as setas para mudar de opção e espaço para acionar controles. O detalhe do bilhete aparece com um deslocamento breve de 180 ms se o sistema permitir movimento. Essa duração é uma decisão do exercício.

A função `calcular` compõe cada canal em sRGB no modelo da página 30 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). Como os três canais são iguais, a luminância é o valor linearizado de um canal. O parecer usa a razão sem arredondamento. O exercício não mede os pixels da paisagem nem testa a acessibilidade de uma tela completa.

Sem navegador, compare as figuras 3.1 a 3.6 em papel e refaça as quatro contas do exercício. Sem JavaScript, a página mostra uma atividade alternativa.

## 4 · O ponto de embarque

Baixe [04-embarque.html](04-embarque.html) e abra o arquivo no navegador. O exemplo usa dados fictícios e funciona sem conexão. Todos os controles pertencem ao mesmo formulário web. As cinco interpretações visuais são desenhos didáticos em CSS, sem os componentes nativos das plataformas.

1. Escolha **Museu de Arte** e alterne as referências. Observe a posição do indicador, o agrupamento e a ação principal nas figuras 4.3 a 4.6 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). A seleção deve permanecer. Marque **Mostrar a entrada do teatro** e toque na segunda linha. Confira qual opção ficou ativa.
2. Mantenha uma referência. Em **Compare o início**, acione **A · Estação marcada** e continue sem mudar de ponto. Volte com **Alterar**. Repita com **B · Sem resposta**. Cada ensaio reinicia o rascunho e mantém a aparência. Os botões de ensaio saem da tela depois da primeira gravação para preservar a edição.
3. Avance com o grupo vazio. O resumo de erro recebe o foco. Use Tab e Enter no link. A estação recebe o foco e continua desmarcada. A seta para baixo seleciona o museu. Tab leva a **Continuar**. Reproduza a [atividade 03](../volume-3/exercicios/cap04-q03.md).
4. Na revisão, confira o que ainda está no roteiro. Use **Salvar no roteiro**, depois **Editar ponto**. Escolha o teatro e continue. Use **Alterar** e confira o rascunho. Volte à revisão. O museu continua salvo até uma nova confirmação.
5. Use **Restaurar valores** para voltar à aparência de iPhone e limpar a seleção, os erros e o valor salvo. A simulação mantém tudo na memória da página e se perde ao recarregar.

A função `marcado` lê a escolha atual. Apenas a confirmação copia essa escolha para `salvo`. As referências mudam o desenho e a pista de leitura. A regra de seleção, a ordem das opções e a navegação ficam constantes. A demonstração dispensa animações.

Sem JavaScript, consulte a atividade no próprio arquivo. Sem navegador, copie as figuras 4.7, 4.8 e 4.10. Desloque uma moldura de papel para representar o foco e use duas fichas para separar a escolha em edição do valor salvo.

## 5 · Baldeação em Vila Nova

Baixe [05-baldeacao.html](05-baldeacao.html) e abra a cópia local no navegador. Os três experimentos funcionam offline, sem coleta de respostas. São exemplos independentes de animação e de recursos nativos do iOS.

1. Procure a plataforma da partida das 10h18. Alterne **8 px**, **16 px** e **20 px**. Mantenha o texto e os controles restantes como estão. Observe a posição da plataforma 2 antes de consultar a figura 5.11 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf).
2. Mova o controle de 4 a 20 pixels CSS, de um em um, com o dedo ou as setas. A função `repartir` reserva dois vãos internos de tamanho d e um vão central de 48 − 2d. O total de 48 px exclui a altura das linhas e as margens externas. Compare com a [atividade 01](../volume-3/exercicios/cap05-q01.md).
3. Com 20 px, marque **Contornar as etapas**. O que as bordas sugerem quando a distância favorece outro agrupamento? Use **Ampliar o texto do roteiro** e **Simular mudança de plataforma**. A chegada permanece na plataforma 2 e a partida passa da 5 para a 8. Desative a mudança para voltar ao início da viagem.
4. Observe os quadrados e selecione **Usar o mesmo fundo**. Depois compare os círculos e marque **Ocultar os vizinhos**. Os discos centrais mantêm o raio de 5 unidades em desenhos SVG de 60 por 60 unidades. Confira a [atividade 03](../volume-3/exercicios/cap05-q03.md). A aparência dos estímulos pode mudar se o dispositivo ou o navegador modificar as cores.
5. Use Tab e espaço para percorrer e acionar os controles. **Restaurar valores** repõe os três vãos de 16 px, os fundos e os discos vizinhos, retira a atualização e devolve o foco ao botão de 16 px.

Sem JavaScript, o arquivo apresenta uma tarefa em papel. Sem navegador, disponha quatro tiras com os horários e plataformas em ordem. Use milímetros no lugar de pixels para comparar as proporções. Cubra os fundos e os vizinhos das figuras 5.7 e 5.8 com folhas recortadas.

## 6 · O lembrete da balsa

Baixe [06-lembrete.html](06-lembrete.html) e abra no navegador. O relógio fica às 15h20 e a partida é às 16h. A simulação dura até recarregar a página e não solicita permissões nem envia notificações.

1. Abra **Editar lembrete**. Selecione 45 min. Confira por que o aviso das 15h15 é inválido. **Rever horários** move o foco para uma opção válida e mantém a seleção até você escolher outra.
2. Selecione 30 min, marque **Simular falha na próxima gravação** e salve. A escolha continua em 15h30 e o valor salvo em 15h45. Use **Tentar novamente**. A preferência muda para 15h30. A falha só é consumida na tentativa de gravar uma mudança válida.
3. Edite, marque 15 min e use **Cancelar edição**. O valor salvo continua em 15h30. **Desfazer alteração** recupera 15h45. Há uma única posição no histórico.
4. Desmarque **Mostrar a hora calculada**. Repita a tarefa e compare as contas necessárias. Mantenha o relógio, a lista e o objetivo iguais.
5. Na segunda experiência, compare D = 144 e W = 48 com D = 72 e W = 24. A distância vai até o centro da faixa e a largura segue a direção do movimento. Os dois pares resultam em 2 bits. **Restaurar valores** reinicia os dois exercícios.

### Alternativa no papel

Use as três fichas da [atividade 3](../volume-3/exercicios/cap06-q03.md) e confira o momento em que o horário anterior é registrado. Para comparar alvos, marque o início e um centro a 144 mm dele. Desenhe primeiro 24 mm de largura e depois 48 mm em torno do mesmo centro. Calcule log₂(1 + D/W). Os valores são índices de dificuldade, sem unidade de tempo.

## 7 · O armário do terminal

Baixe [07-armario.html](07-armario.html) e abra no navegador. O Dérive começa com o armário B12 anotado. Use os códigos fictícios do exercício. A página não controla portas nem armazena dados fora da aba.

1. Use Tab para entrar na grade. A partir de B12, pressione a seta direita três vezes. Veja B15 na escolha e B12 no registro salvo. Se preferir, toque em B15.
2. Cubra a opção com o dedo e leia a linha acima. Use **Fazer uma pausa** e **Retomar edição**. O foco volta à opção marcada. A pausa simula uma interrupção com a pessoa parada.
3. Passe o mouse sobre B16 sem clicar e confira se a escolha continua em B15. Pressione o botão de salvar e solte sobre a margem. Confira o número salvo. Volte ao botão e conclua o clique. Repita por teclado com Tab e Espaço.
4. Altere **Largura da grade**. Com texto padrão e espaço disponível, 240 px CSS comportam três colunas de 72 px, 216 px comportam três de 64 px e 156 px comportam duas de 72 px. Amplie o texto e observe a largura efetiva e a redistribuição dos itens. O espaço de 12 px permanece.
5. Na segunda experiência, alterne o vão de 2 para 8 px. Os alvos ilustrativos de 20 px ficam com os centros a 22 e 28 px, respectivamente. O desenho não altera a grade acionável. **Restaurar valores** reinicia os dois ensaios e retorna a B12.

### Alternativa no papel

Desenhe uma grade de seis portas e mantenha duas fichas, uma para o número escolhido e outra para o salvo. Faça a [atividade 3](../volume-3/exercicios/cap07-q03.md) e mova um clipe para indicar o foco. Para comparar o espaçamento, desenhe dois quadrados de 20 mm com cada vão e círculos de 12 mm de raio nos centros. A escala no papel é apenas didática.

## 8 · Encontro na estação

Baixe [08-encontro.html](08-encontro.html) e abra o arquivo no navegador. Os convites e as oito fichas são fictícios. O ensaio não coleta respostas.

1. Escolha A ou B e selecione **Iniciar ensaio** antes de passar a tela a outra pessoa. O modo de ensaio oculta a configuração e os exercícios. Leia a tarefa. Depois de **Consultar convite**, pergunte o que orientou a escolha. Use **Encerrar ensaio** para voltar.
2. Em outra rodada, marque **Simular falha na primeira consulta**. A captura da praça continua visível quando a consulta falha. Use **Tentar novamente** para obter o convite do jardim. Registre a recuperação separadamente da compreensão do convite.
3. No painel de comparação, use **Ver versão B** e **Ver versão A**. A função `cartao` troca apenas o título entre os convites do jardim. Essa comparação é para estudo posterior. Na primeira exposição, mostre uma só versão por pessoa.
4. Classifique as três notas. Depois, conte as fichas da figura 8.11. Marque **Incluir escolhas com ajuda** e verifique o que muda em cada grupo. A função `recontar` preserva as quatro fichas de cada versão. Compare com a [atividade 03](../volume-3/exercicios/cap08-q03.md), que usa outros dados.

Use Tab para navegar, setas para escolher a versão ou classificar a nota, espaço para marcar e Enter nos botões. **Restaurar valores** volta à versão A, sem falha, à primeira nota e à contagem sem ajuda.

### Alternativa no papel

Copie a captura da figura 8.1 e os dois convites da figura 8.10 em folhas separadas. Entregue a captura e leia a tarefa da página “Como conduzir a primeira sessão?”. Quando a pessoa pedir o convite, entregue uma das outras folhas. Para simular a falha, apresente primeiro a mensagem “Não foi possível conferir o local atual” com a opção de tentar novamente. Há instruções no arquivo para leitura sem JavaScript.

## 9 · Travessia da Ilha do Farol

Baixe [09-travessia.html](09-travessia.html) e abra no navegador. O bilhete é fictício. A página funciona offline e não grava respostas.

1. Leia a situação e responda antes de consultar a explicação. Em **Escala**, alterne as versões A e B. Confira se o prazo e a partida continuam associados aos rótulos ao ampliar o texto.
2. Em **Botões**, repita a comparação. Abra a passagem e consulte o trajeto. Ao escolher **Voltar**, verifique se o foco retorna ao botão de origem. A função `comparar` muda apenas o tamanho do prazo ou o estilo de “Ver trajeto” dentro de cada comparação.
3. Em **Largura**, selecione 320, 335 e 336 px CSS. O controle vai de 288 a 416 em passos de 1 px CSS. A função `medir` reserva 16 px nas laterais e entre as colunas. Abaixo de 144 px por coluna, os elementos se empilham. O diagrama representa o cálculo em escala. A largura real do cartão de cima acompanha a janela e o texto do navegador.
4. Use Tab para percorrer os controles, setas para os grupos e o controle de largura, espaço ou Enter nos botões. **Restaurar valores** fecha os detalhes e volta à escala A e à largura simulada de 320 px.

### Alternativa no papel

Copie a figura 9.3 em duas folhas. Mantenha o tamanho da página e mude só a escala de 14h20. Depois use a figura 9.9 para testar os botões. Desenhe o esquema da figura 9.8 com uma quadrícula a cada 8 px e confira a [atividade 02](../volume-3/exercicios/cap09-q02.md) com outras medidas. Há instruções no HTML para leitura sem JavaScript.

## 10 · Editar evento

Baixe [10-editar-evento.html](10-editar-evento.html) e abra no navegador. O ensaio compara a saída com e sem alteração em uma visita fictícia. Nenhuma ação altera uma reserva real. A ficha mostra até 12 passos em memória.

1. Abra **Editar evento**, escolha **19h30** e use **Simular gesto de fechar**. Selecione **Continuar editando**. O horário salvo ainda é 19h00. Acione **Cancelar** e **Descartar alterações**. Confira o roteiro e a ficha.
2. Reabra a visita. Mude para 19h30, volte a 19h00 e saia. A função `pedirSaida` compara o valor atual com o salvo. Apenas uma diferença pendente exige confirmação.
3. Ative **Simular falha na próxima gravação**. Edite o horário e salve. A falha confirmada conserva o rascunho e o dado anterior. Escolha **Tentar novamente** e reabra o evento. Salvar sem mudanças preserva a falha para a próxima gravação efetiva.
4. Percorra os controles com Tab e Shift + Tab, selecione o horário com as setas e use espaço ou Enter nos botões. Escape no editor pede a saída. Escape na confirmação mantém a edição. Ao voltar ao roteiro, use **Restaurar valores** para limpar a ficha e recomeçar.

O botão de simulação dispara um pedido de saída. O teste no navegador cobre a lógica do exemplo e os diálogos HTML. Gesto, VoiceOver e apresentação nativa devem ser avaliados no dispositivo.

### Alternativa no papel

Use um cartão para o roteiro e outro para o editor. Anote 19h00 no primeiro e 19h30 no segundo. Faça as quatro rodadas da [atividade 03](../volume-3/exercicios/cap10-q03.md). Na falha, conserve os dois cartões. Copie o novo horário para o roteiro apenas após o sucesso. Há instruções no HTML para leitura sem JavaScript.

## 11 · Ponto de encontro

Baixe [11-encontro.html](11-encontro.html) e abra no navegador. O Dérive deste exercício usa dois portões fictícios. O desenho mostra a disposição geral. Para a conta, imagine uma alameda reta de 300 m entre Lago e Sol. A posição é um valor de teste. Nenhuma etapa acessa a localização, envia dados ou chama um modelo de IA.

1. Escolha **Portão Lago** pela lista. Confira o contador de consultas em zero. Abra a prévia e use **Voltar** ou Escape. A mensagem ainda deve estar apenas no seu rascunho.
2. Com **Sem acesso**, acione **Simular consulta**. Verifique que o Lago permanece selecionado. Revise o convite e simule o envio. Na vista do grupo, confira a frase, sem coordenadas.
3. Escolha o Sol, apague o rascunho e desfaça. Observe o grupo antes e depois de confirmar o segundo envio. O primeiro convite deve continuar visível. A cópia para desfazer é descartada ao recuperar a frase, escolher outra entrada ou restaurar a simulação.
4. Restaure os valores. Teste as estimativas de 90, 140, 205 e 110 m. O laboratório compara os extremos de uma faixa de 40 m para cada lado com o meio da alameda. Se houver empate possível, deixa a decisão com você. Uma sugestão nunca altera a seleção. Compare com a [atividade 01](../volume-3/exercicios/cap11-q01.md).

Use Tab para percorrer controles, setas para escolher um portão e Enter ou espaço para os botões. A consulta só acontece ao acionar o botão. Os dados permanecem na página até a restauração ou o recarregamento. A lista do grupo representa uma entrega idealizada. Em um produto real, aceitação pelo servidor e entrega às pessoas podem ocorrer em momentos diferentes.

Sem JavaScript ou sem computador, desenhe duas colunas, “Meu rascunho” e “Grupo”. Escreva na primeira e copie para a segunda apenas ao confirmar o envio. Apagar o rascunho não deve alterar a segunda coluna. Repita o cenário da [atividade 02](../volume-3/exercicios/cap11-q02.md).

## 12 · Oficina de azulejos

Baixe [12-ingressos.html](12-ingressos.html) e abra o arquivo no navegador. A tarefa começa com a lista de ingressos do Dérive. O objetivo é apresentar o ingresso das 15h. Os dois horários, as salas e as referências são fictícios.

1. Com A e as duas cópias, escolha **Iniciar tentativa**. Abra uma linha. Confira o documento, volte se precisar e use **Simular apresentação**. Compare a primeira abertura com o desfecho.
2. Anote o registro e selecione **Nova tentativa**. Marque B. Mantenha a mesma ordem para comparar o texto das linhas. Depois inverta a ordem e confira se Sala Sol ainda abre K82. A repetição serve para verificar o comportamento do protótipo. Quem já conhece a resposta pode escolher de memória.
3. Ative **Sem cópia das 15h**. Abra a sessão da tarde e volte. Abra de novo, escolha **Simular reconexão** e confira o que falta. Só depois de **Baixar ingresso** a referência fica disponível. Também é possível encerrar sem apresentar.
4. **Restaurar valores** apaga a tentativa, volta a A e repõe as duas cópias na ordem inicial. **Nova tentativa** preserva as opções de partida, descarta o registro anterior e reinicia a condição de rede e de cópias.

Use Tab para percorrer os controles, as setas para escolher a versão, espaço para marcar uma opção e Enter para acionar um botão. Ao voltar, confira o foco na linha de origem. Cada abertura sem cópia conta uma vez, mesmo quando a mesma sessão é aberta de novo. O download e a conexão são simulados em memória.

Sem JavaScript, siga o ensaio em papel. Use as figuras 12.1 e 12.8 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf) e guarde a primeira abertura, as voltas e o desfecho na [ficha do Dérive](../volume-4/01-diagnostico.md). A entrada pelo roteiro e o aviso de cópia ausente na lista são propostas para testar no papel.

### Estudo complementar · Do roteiro ao ingresso

A [oficina de movimento](../planejamento/AUDITORIA-CURRICULAR.md) usa um diagrama em movimento para estudar o capítulo 12. Baixe [estudo-movimento.html](estudo-movimento.html) e abra o arquivo localmente. Os controles ficam fora da tela ilustrada. O estudo não altera ingressos.

1. Selecione **4 s**. Abra o ingresso, pause, retome e acione **Voltar à lista** antes de a abertura terminar. A direção muda a partir da posição atual. A curva não simula inércia.
2. No controle de tempo, use as setas para examinar os [cinco instantes](../planejamento/quadros-ingresso.svg). Para a fração de tempo `t` entre 0 e 1, a fração do percurso é `t²(3 − 2t)`. Com 25% do tempo, o cartão percorreu 15,625% do caminho. A borda superior vai de 116 a 4 unidades, portanto já subiu 17,5 unidades. A tela arredonda os percentuais.
3. Marque **Reduzir movimento**. Abrir e voltar devem trocar de estado diretamente. Se a redução já estiver ativa no sistema, a opção local não a desliga. **Restaurar** volta à lista, mantém a preferência do sistema e devolve o foco ao controle de abertura.

Sem JavaScript ou em papel, cubra a sessão das 15h com o ingresso e retire a folha para recuperar a origem. Compare com os [planos da interface](../planejamento/planos-ingresso.svg). O tempo de demonstração não é uma recomendação de duração para o produto.

Para o [estudo de movimento](../scripts/testar_estudo_movimento.py), execute `python3 scripts/testar_estudo_movimento.py` no ambiente Python descrito no fim deste arquivo. O teste compara os cinco quadros com o SVG da oficina e verifica o retorno durante a abertura, a pausa e a preferência do sistema para redução de movimento.

## 13 · Geometria do guia de áudio

Baixe [13-geometria.html](13-geometria.html) e abra o arquivo no navegador. Compare a posição do triângulo dentro do disco. As versões simulam o mesmo guia do Farol da Enseada. Nenhum som é reproduzido.

1. Antes de revelar as medidas, escolha A, B ou “não vejo diferença”. Mova **Deslocamento de B** entre −3 e +6 unidades de desenho. A começa com a caixa centralizada e B com um deslocamento de +3.
2. Marque **Mostrar guias**. Compare os alvos de 48 por 48 pixels CSS com as ampliações. O controle deslizante muda o triângulo de B em passos de 1 unidade. As duas folgas somadas à largura de 18 devem dar 48. O ponto marca o centroide da figura preenchida.
3. Acione um botão. Os dois passam a oferecer pausa. As barras são simétricas e conservam a posição original mesmo quando o controle deslizante muda. Ao pausar, o triângulo de B volta com o ajuste escolhido.
4. Alterne **Ajustar** e **Preencher e cortar**. Verifique onde a antena desaparece. **Restaurar valores** repõe o enquadramento integral, o deslocamento de +3, as guias ocultas e o estado inicial, com foco em A.

Use Tab para percorrer os controles, espaço para marcar a caixa, setas para alterar o deslocamento ou o enquadramento e Enter para acionar os botões. O protótipo estuda posições, sem reprodução real, interface nativa ou identificação da preferência de quem o usa.

Sem JavaScript, consulte o ensaio em papel. Desenhe os triângulos das figuras 13.2 e 13.3 numa grade, mude a posição de B uma casa por vez e confira o recorte com a figura 13.8 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf).

## 14 · Quanto mede a faixa no canto?

Baixe [14-concentricidade.html](14-concentricidade.html) pelo botão de download do arquivo no GitHub ou abra a cópia da pasta clonada em um navegador. Tudo funciona localmente. O exercício acompanha as figuras 14.1 e 14.2 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf) e a [atividade 02](../volume-3/exercicios/cap14-q02.md).

1. Comece com o raio externo em 28 e o recuo em 12. Observe a faixa sem as guias. Ative **Mostrar centros e raios** e conte os pontos em cada figura.
2. Altere o recuo para 20. Compare a largura da faixa reta com a medida na diagonal. Mantenha o recuo e reduza o raio externo até 20. O que aconteceu com o segundo arco?
3. Use **Restaurar valores**. Agora teste a previsão da atividade 02. Tab percorre os controles. Use as setas nos seletores, espaço na caixa de seleção e Enter no botão.

### Como o desenho funciona

O raio externo R varia de 12 a 48 e o recuo uniforme d vai de 2 a 24, em unidades de desenho. Os dois painéis têm a mesma escala. A única diferença é a regra para calcular o raio interno.

```js
const raioA = R;
const raioB = Math.max(0, R - d);
```

Em A, o deslocamento entre centros é d em cada direção e a faixa na diagonal mede d × √2. Em B, enquanto d for menor que R, a faixa mede d. Quando d alcança R, o arco interno desaparece. O vértice passa a ficar a d de cada lado. A distância sobre a diagonal é então R + (d − R) × √2. Veja a função `atualizar` no arquivo para acompanhar a conta.

O exemplo usa arcos circulares com o mesmo recuo nos dois eixos. As curvas contínuas e os recuos desiguais são discutidos no capítulo. A demonstração não reproduz uma API nativa.

### Alternativa no papel

Em duas folhas quadriculadas, trace uma horizontal e uma vertical. Posicione o centro externo a 28 quadrículas de cada linha e desenhe o quarto de círculo. Recue as linhas em 12. Trace o arco interno com centro em (40, 40) e raio 28 na primeira folha, depois com centro em (28, 28) e raio 16 na segunda. Compare as interseções com a diagonal. Uma explicação textual permanece disponível no arquivo com JavaScript desligado.

## 15 · Jardim de Vidro

Baixe [15-jardim.html](15-jardim.html) e abra o arquivo no navegador. A agenda fictícia mantém a escolha atual enquanto a página está aberta. Adicionar a visita mostra uma confirmação local e não reserva ingresso.

1. Com a fonte raiz em 16 px, use as setas no controle de largura para comparar 347 e 348 px **medidos**. A largura pedida vai de 320 a 480 px. A grade pode receber menos se a janela for estreita ou se a barra de rolagem ocupar largura.
2. As margens medem 16 px cada e o intervalo é de 12 px. Duas opções de 9,5 rem exigem 32 + 12 + 304 = 348 px. Em uma janela menor que o mínimo da opção, a coluna usa o espaço interno disponível. A altura acompanha o nome do portão.
3. Acione **Restaurar valores**. O foco volta ao ajuste de largura. Passe pelos ajustes e pelo botão de restauração com Tab. Entre no grupo às 9h e avance com a seta para a direita até 16h30. Confira se Portão Sul está visível. Tab leva à ação e Shift com Tab retorna à escolha.
4. Marque **Janela baixa** e **Texto em dobro nas opções**. A lista passa de 15 para 10,5 rem de altura. O texto das visitas e o mínimo de coluna dobram. Desmarque a faixa inferior e compare a posição da última linha com a barra. A ação tem espaço próprio fora da lista. O fim do conteúdo inclui apenas a folga de 12 px.
5. Adicione a visita ao roteiro simulado, confira a hora e o portão na resposta e restaure os valores. Repita por toque e gire a janela. Anote os resultados separados por dimensão, escala e forma de entrada.

A faixa de 20 px é uma ilustração. O exemplo web não consulta os recuos nativos do sistema nem implementa Liquid Glass ou Dynamic Type. O fundo é sólido e o exemplo não usa animações.

### Alternativa no papel

Trace um retângulo de 80 mm de altura na escala de 4 px por milímetro. Cubra os 21 mm inferiores com uma tira. Deslize outra folha por baixo dela até que a última opção termine 3 mm antes da tira. A base deve ficar a 56 mm do topo. O arquivo também oferece instruções com JavaScript desligado.

## 16 · Duas estufas, dois portões

Baixe [16-tipografia.html](16-tipografia.html) e abra o arquivo em um navegador. A tarefa é confirmar o Portão Sul da Estufa de Orquídeas às 16h30. O outro destino começa com as mesmas palavras. As duas visitas são fictícias.

1. Anote o tamanho da fonte e a quantidade de linhas que cada nome ocupa. Acione **Fonte com serifa**. Compare a largura do texto e as quebras. A escolha entre `system-ui` e `serif` depende das fontes disponíveis no navegador.
2. Restaure os valores. Use as setas no controle de tamanho para ampliar o texto de 100% a 200% em passos de 5 pontos percentuais. A ficha parte de 1,25 rem. A escala é uniforme e não reproduz as curvas de Dynamic Type da figura 16.9.
3. Volte a 100% e marque **Espaçamento ampliado**. A ficha usa altura de linha de 1,5, vão de 2 em depois do nome, 0,12 em entre letras e 0,16 em entre palavras. Confira os nomes, o horário e a ação. Em outro ensaio, restaure e reduza a largura da janela a 320 px CSS.
4. Entre no grupo de opções com Tab, confirme Bromélias com o botão e volte ao grupo com Shift e Tab. Avance com a seta para a direita. A confirmação antiga desaparece. Altere a família e confirme de novo. Confira se a resposta identifica Orquídeas, Portão Sul e 16h30.
5. Use **Restaurar valores** e repita por toque. Registre se alguma palavra ficou encoberta. O exemplo não usa animação, não inclui arquivos de fonte e não envia nem armazena a escolha.

A contagem divide a altura de cada bloco de nome pela altura de linha calculada pelo navegador. Os nomes têm uma única combinação de fonte, tamanho e entrelinha e os blocos não têm bordas nem preenchimento interno. O horário fica fora da contagem.

### Alternativa no papel

Escreva os dois nomes em tiras de mesma largura. Cubra a última palavra e tente escolher a estufa indicada. Inverta a ordem dos campos, aumente as letras e compare as quebras. Com JavaScript desligado, o arquivo também apresenta o roteiro de papel.

## 17 · Cores e contraste

Baixe [17-cores-e-contraste.html](17-cores-e-contraste.html) e abra no navegador. A primeira parte mede o contraste da amostra. A segunda permite escolher uma visita ao Jardim de Vidro. Os botões permanecem legíveis mesmo quando você escolhe uma tinta igual ao fundo da amostra.

1. Compare a medida inicial de `#777777` sobre branco com a de `#767676`. Use **Medir par**. Verifique qual resultado mudou e inverta as cores. Um campo inválido mantém o último par medido e recebe o foco.
2. Escolha **Clara**, substitua o fundo por `#101B31` e meça. Em seguida aplique **Escura** e **Escura aumentada**. Compare com a figura 17.6 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf).
3. Escolha **16h30**. Use Tab para levar o foco a **17h**. Sem ativar esse botão, marque **Retirar as cores dos estados** e **Simular última vaga ocupada ao salvar**. Salve no roteiro. A visita das 16h30 deve aparecer lotada e o roteiro deve continuar vazio.
4. Escolha **17h** e salve. Para testar a permanência de uma escolha anterior, restaure o ensaio, salve 17h, selecione 16h30 e simule a lotação ao trocar. Confira se 17h continua no roteiro.

**Restaurar ensaio** repõe as duas partes e leva o foco à tinta. Sem JavaScript, use o ensaio em papel. Compare os cálculos com a [atividade 02](../volume-3/exercicios/cap17-q02.md) e teste a camada da [atividade 03](../volume-3/exercicios/cap17-q03.md) depois de calcular a cor composta.

A medição usa luminância relativa e razão de contraste da WCAG 2.2 para duas cores sRGB opacas. A comparação usa o resultado completo. A opção sem cor atua sobre as pistas de estado e não simula uma condição visual. A simulação não emite ingresso nem grava arquivos.

## 18 · Iconografia e SF Symbols

Baixe [18-iconografia.html](18-iconografia.html) e abra no navegador. O ensaio usa desenhos originais em SVG e dados fictícios. Ele acompanha as páginas 228 a 245 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf).

1. Com o desenho de 20 px no alvo quadrado de 44 px CSS, calcule o recuo lateral até o eixo extremo. Ative **Mostrar guias**, passe para 28 px e compare os dois pesos. O recuo até a tinta varia com o traço. Observe a abertura da porta.
2. Acione o marcador do mapa e feche a lista pelo botão **Ver horários**. Marque **Somente texto no botão abaixo**. O nome e a função do botão permanecem. Use Tab, espaço e Enter para repetir com o teclado.
3. Avance dois setores. Compare 50% dos setores com 25% dos dados. Marque **Interromper o setor 3** e avance. Confira as medidas, o aviso e o foco no botão. Use **Retomar no setor 3**, termine o quarto e abra o mapa.
4. Use **Restaurar ensaio** e repita com **Reduzir movimento**. O sistema também pode desativar a ênfase. A mensagem e a ação final devem continuar disponíveis.

O ensaio simula a entrega de arquivos inteiros enquanto a página está aberta. A restauração devolve o foco à largura. Sem JavaScript, siga o roteiro em papel. Compare os tamanhos do mapa com os da [atividade 04](../volume-3/exercicios/cap18-q04.md).

## 19 · Identidade visual e recursos gráficos

Baixe [19-identidade.html](19-identidade.html) e abra no navegador. Para fazer o ensaio antes de ler o resultado, apresente uma única proposta por pessoa. Acompanhe depois as páginas 246 a 263 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf).

1. Escolha A ou B e inicie. Peça “Abra o aplicativo da viagem e descubra o horário da estufa”. Deixe a pessoa escolher e pergunte pelo primeiro horário com vagas quando a lista aparecer.
2. Na volta, peça para reencontrar o app. Compare a primeira ação registrada em cada tela com a que permitiu avançar. O nome do aplicativo permanece visível. Anote à parte as pistas dadas em voz alta.
3. Em **Comparar desenhos**, escolha 32 ou 64 pixels CSS. Veja o que acontece entre o sol e o rio. A única diferença entre as propostas é o arco. Os três [originais para a oficina](../assets/cap19/) também estão incorporados no HTML.
4. Reproduza, pause e percorra os cinco quadros com as setas na barra de luz. A faixa avança a cada 500 ms. Com **Reduzir movimento** ou com a preferência do sistema ativa, o ícone permanece estático. O efeito é um desenho para estudo. A avaliação do material nativo requer o Icon Composer.
5. **Restaurar ensaio** cancela a luz, apaga a rodada e devolve o foco à proposta A. O arquivo funciona offline e mantém as escolhas somente na memória da página. Para interpretar os registros, resolva a [atividade 04](../volume-3/exercicios/cap19-q04.md).

### Alternativa no papel

Cubra uma coluna da figura 19.1. Use cartões para o lugar, a ação e os horários. Troque a posição do aplicativo antes de reapresentá-lo. Compare as formas nas figuras 19.2 a 19.4 e marque onde o reflexo atravessa a figura 19.8.

## 20 · Light Mode e Dark Mode

Baixe [20-aparencia.html](20-aparencia.html) e abra no navegador. Acompanhe as páginas 264 a 281 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). Os horários são fictícios. A gravação dura até recarregar a página.

1. Em **Sistema**, retire o destaque de cor. Leve o foco até 17h30 com Tab. Veja qual horário tem o círculo preenchido e qual tem a marca de confirmação.
2. Em **Revisar mudança**, alterne a aparência. Cancele e confira o foco, a seleção e a placa. Abra de novo e salve. A placa deve mudar de 16h30 para 17h.
3. **Restaurar ensaio** interrompe a reprodução, recupera as condições iniciais e devolve o foco ao seletor de aparência. Ative a simulação de lotação e tente salvar 17h. Troque a aparência, escolha 17h30 e conclua.
4. Compare os casos da figura 20.15 na placa do mapa. O número indica as preferências efetivas da simulação. A cor de destaque e o movimento ficam fora da matriz. Resolva a [atividade 04](../volume-3/exercicios/cap20-q04.md).
5. Arraste a barra ou use as setas nos cinco quadros. A reprodução voluntária avança a cada 650 ms. **Reduzir movimento** mantém a leitura manual. Para encontrar um instante crítico fora do centro, faça a [atividade 03](../volume-3/exercicios/cap20-q03.md).

### Alternativa no papel

Use duas cópias da agenda da figura 20.1 e cartões para os horários salvo e escolhido. Alterne a folha e tente salvar depois de cobrir 17h com “Lotado”. Na figura 20.11, cubra e revele as colunas uma a uma.

## 21 · Componentes de conteúdo

Baixe [21-conteudo.html](21-conteudo.html) e abra no navegador. Acompanhe as páginas 282 a 299 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). Os quatro ingressos são fictícios. O ensaio não envia nem salva respostas fora da página.

1. Escolha a lista e a primeira pista. Entregue a tela após iniciar. Se precisar orientar a busca, use **Registrar ajuda** antes da próxima escolha. Mostre uma versão por pessoa.
2. Indique uma sessão possível. Leia as duas pistas e abra um ingresso. Para testar a recuperação, abra um incompatível e volte pelo botão ou com Escape. Confira o resultado e resolva a [atividade 04](../volume-3/exercicios/cap21-q04.md).
3. Se a pessoa parar, use **Encerrar sem concluir**. Anote a etapa alcançada e inclua a rodada no total de participantes. Uma indicação compatível pode ficar sem abertura.
4. Em **Abrir comparação**, siga M63 enquanto troca o agrupamento. Localize a referência pelo teclado, marque S24 e repita. Compare com a [atividade 03](../volume-3/exercicios/cap21-q03.md).
5. A sequência mostra M63 da segunda para a terceira linha. Use as setas na barra ou reproduza a 850 ms por quadro. Pause e volte. **Reduzir movimento** no sistema ou na página mantém o controle manual e mostra a nova posição de uma vez.
6. Desmarque **Mostrar imagens** e procure a Rosácea. Amplie o texto. Use **Voltar ao resultado** para consultar o registro. **Restaurar ensaio** apaga o resultado, interrompe a sequência e leva o foco à escolha da lista.

### Alternativa no papel

Cubra uma das listas da figura 21.1. Entregue uma pista por vez e registre as escolhas. Se a pessoa parar, anote em que etapa. Confira a figura 21.2. Use tiras de papel na figura 21.13 para acompanhar um código. Na figura 21.8, cubra só as estampas e leia as legendas.

## 22 · Componentes de ação e controle

Baixe [22-controles.html](22-controles.html) e abra no navegador. Siga as páginas 300 a 317 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). O cartão é uma anotação pessoal. Os dados são fictícios e ficam na página até você restaurar ou recarregar o ensaio.

1. Abra o ingresso K82 e confira **15h · Sala Sol**. Feche com o botão ou com Escape. Edite o cartão, selecione **Sala**, mude o ponto para **Jardim** e cancele. Onde aparecem **Hora** e **Fonte** depois da saída?
2. Repita a edição. Aumente o grupo para três pessoas. Use a barra ou dois toques em **+** para passar de 100% a 120%. Oculte a estampa, reative e confira o tamanho.
3. Marque **Simular falha na próxima gravação** e salve. Durante a espera de 1,2 segundo, tente salvar outra vez. Confira o contador e compare a prévia com o cartão. Use **Tentar de novo**, reabra, selecione **Hora** e cancele. Resolva a [atividade 03](../volume-3/exercicios/cap22-q03.md).
4. Abra **Interruptor em três quadros**. Mova a barra com as setas. No meio, a estampa já aparece. Reproduza a sequência de 850 ms por quadro e pause. Com **Reduzir movimento** na página ou no sistema, percorra os quadros manualmente. O indicador vai direto à posição final.
5. Para o **Teste de saída**, escolha uma versão por pessoa e entregue a tela após iniciar. A rodada sempre começa em **Hora**. Anote o primeiro comando e peça uma previsão antes de revelar o efeito. Marque a primeira ajuda quando ocorrer. Se a pessoa parar, registre a interrupção.
6. Copie o resultado antes de voltar ao laboratório. Compare com a [atividade 04](../volume-3/exercicios/cap22-q04.md). O cartão da oficina continua como estava antes do teste. **Restaurar ensaio** interrompe uma gravação pendente e volta aos valores iniciais.

Use Tab para percorrer os controles, setas para trocar a seleção ou ajustar a barra, Espaço para marcar uma opção e Enter para acionar um botão.

### Alternativa no papel

Faça duas fichas com **Hora · Fonte · 2 pessoas**. Altere apenas a cópia. Ao cancelar, descarte a cópia. Ao salvar, substitua a ficha original. Para simular uma falha, mantenha as duas. Na figura 22.14, cubra uma versão e registre a previsão antes de mostrar a ficha que ficou.

## 23 · Navegação e arquitetura da informação

Baixe [23-navegacao.html](23-navegacao.html) e abra no navegador. Siga as páginas 318 a 335 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). O exercício usa seis conteúdos fictícios. A página funciona offline e não guarda as escolhas depois de recarregar.

1. Em **Organizar seis cartões**, marque os itens relacionados. Forme um grupo e escreva um nome. Use **Soltar** para liberar uma ficha. Marque-a de novo e adicione a outro grupo. Confira a organização e registre as dúvidas na [atividade 01](../volume-3/exercicios/cap23-q01.md).
2. Para um teste de árvore com outra pessoa, comece por **Iniciar teste** sem mostrar os cartões ou a busca. Escolha uma versão por pessoa e entregue a tela já na tarefa. Os grupos criados na primeira atividade ficam separados da árvore do teste.
3. Registre a primeira ajuda no momento em que ocorrer. A pessoa pode voltar de uma seção para o início. Escolher um item da seção encerra a rodada. Se a pessoa parar, use **Interromper teste**. Anote o caminho antes de voltar ao laboratório.
4. Depois da observação, experimente abrir Lugares, voltar, abrir Roteiro, voltar e escolher o ingresso na segunda seção. Compare as duas voltas de uma única pessoa com os totais da [atividade 04](../volume-3/exercicios/cap23-q04.md).
5. Em **Busca na viagem**, procure oficina com o filtro Bilhete. Retire o filtro e abra o ingresso. Expanda **Sobre a atividade**, volte aos resultados e confira o foco e a consulta. Faça a [atividade 03](../volume-3/exercicios/cap23-q03.md).
6. Na figura 23.14, reproduza a abertura a 850 ms por quadro. Pause, recue com as setas e volte ao início. Com **Reduzir movimento** no sistema ou na página, a reprodução automática fica desativada e a barra permite comparar os extremos diretamente.

Use Tab e Shift com Tab para percorrer os controles. Espaço marca um cartão e Enter aciona os botões. **Restaurar ensaio** limpa a rodada, os grupos e a busca.

### Alternativa no papel

Recorte seis fichas com os nomes da página 319. Agrupe e nomeie os conjuntos. No teste de árvore, use outra pessoa e mostre apenas uma versão da figura 23.5. Troque cada seção pela lista de seus dois itens e marque uma volta sempre que precisar mostrar novamente o primeiro nível. Anote o primeiro caminho e o desfecho separadamente.

## 24 · Formulários e entrada de dados

Baixe [24-formularios.html](24-formularios.html) e abra no navegador. Acompanhe as páginas 336 a 353 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). O encontro é uma anotação pessoal. O ingresso K82 continua marcado para 18 de maio, às 15h, na Sala Sol. O laboratório funciona offline e apaga os dados ao recarregar.

### Edição livre

1. Escolha **A · Aviso no campo** e abra **Editar encontro**. Acrescente “e chapéu” à nota e mude o dia para 18. Tente salvar às 15:10. Compare a nota no formulário com a do roteiro. Onde ficou o foco?
2. Experimente `1475`, `14:51` e `1450`. Identifique o motivo de cada recusa e verifique a hora exibida depois de salvar. Resolva a [atividade 01](../volume-3/exercicios/cap24-q01.md). Para testar um limite que cai na véspera, faça a [atividade 02](../volume-3/exercicios/cap24-q02.md) no papel.
3. Use **Restaurar ensaio**. Escolha **B · Resumo e aviso no campo** e inicie a [atividade 03](../volume-3/exercicios/cap24-q03.md). Altere a nota, apague o título, mude o dia para 18 e tente salvar. No resumo, use Tab e Enter para ir ao título. Preencha-o e observe qual link resta. Volte ao link com Shift e Tab, corrija a hora e salve. Reabra a edição, apague a nota e cancele. Confira o roteiro.

### Teste de correção

1. Mostre uma versão por pessoa, sem ensaio prévio. Selecione A ou B e só entregue a tela depois de acionar **Iniciar teste**. A pessoa lê a tarefa e escolhe **Começar a correção**. A proposta recusada já vem pronta e fica fora da contagem de tentativas.
2. Se orientar a pessoa, use **Registrar ajuda** no momento da primeira orientação. Se ela decidir parar, use **Interromper teste**. Copie o resultado antes de voltar. A rodada usa uma cópia independente e preserva a edição livre.
3. Depois do teste, compare duas rodadas com os demais dados intactos. Salvar às 14:45 e às 14:50 permite chegar à oficina. Só a segunda opção atende ao pedido de escolher o último horário possível. Refaça as contas da [atividade 04](../volume-3/exercicios/cap24-q04.md) com os dados fictícios da figura 24.15.

Na figura 24.14, reproduza o percurso do resumo ao campo Hora a 850 ms por quadro. Pause e use as setas na barra. **Reduzir movimento** na página ou no sistema desativa a reprodução e permite passar diretamente ao destino. O link no formulário move o foco de imediato.

### Alternativa no papel

Copie o encontro em duas fichas. Reserve uma para o roteiro e mude o dia para 18 na outra. Mostre um lado da figura 24.11 e use um lápis para indicar o foco. Registre a primeira tentativa, as correções, a ajuda e o desfecho. Só substitua a ficha do roteiro depois de aceitar a proposta na edição livre.

## 25 · Apresentação de interfaces

Baixe [25-apresentacao.html](25-apresentacao.html) e abra no navegador. Acompanhe as páginas 354 a 371 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). O laboratório simula uma folha de edição na web, com dados fictícios e sem conexão. Recarregar ou usar **Restaurar ensaio** devolve a nota original.

### Edição e gesto

1. Na agenda de 18 de maio, localize **Editar** na linha do encontro das 14:50. Compare essa entrada com as alternativas da [atividade 01](../volume-3/exercicios/cap25-q01.md).
2. Abra o editor e acrescente “e chapéu” à nota. Compare o campo com a nota salva. Arraste pela alça superior. O deslocamento vertical é medido em pixels CSS, com sinal positivo para baixo. A distância na soltura determina o resultado. A velocidade não entra na conta.
3. A partir da altura média, desça 96 px e suba 76 px antes de soltar. A folha continua aberta. Ao descer 72 px ou mais e soltar, aparece a pergunta de descarte. Volte à edição. Subir pelo menos 72 px amplia a folha. Descer a mesma distância na altura ampliada apenas a recolhe. Teste os limites da [atividade 02](../volume-3/exercicios/cap25-q02.md).
4. Sem arrastar, use **Ampliar**, **Recolher** e **Sair**. No editor, Escape pede saída. Na pergunta, Escape devolve o foco à nota e preserva a cópia. Percorra as ações com Tab e Shift mais Tab. Salve e depois tente descartar outra alteração. Confira os dois destinos de foco na [atividade 03](../volume-3/exercicios/cap25-q03.md).
5. Abra a figura 25.12. Reproduza a ampliação a 850 ms por quadro, pause e recue com as setas. A opção **Reduzir movimento** do sistema ou da página desativa a reprodução e permite comparar as alturas diretamente. O arrasto passa a responder na soltura sem acompanhar a posição do dedo.

### Teste de retomada

Escolha A ou B e acione **Iniciar teste** antes de entregar a tela. Mostre uma só versão por pessoa. A tarefa usa uma nova cópia com “e chapéu” e começa no pedido de saída. Se houver orientação, marque **Registrar ajuda** antes da resposta. Use **Interromper teste** se a pessoa parar.

A primeira decisão encerra a observação. Quem retoma encontra a cópia em modo de leitura para conferir o texto. Use **Ver resultado**. Descartes e interrupções levam diretamente ao resultado. Copie o registro antes de voltar. Compare as contagens fictícias da [atividade 04](../volume-3/exercicios/cap25-q04.md) e confira se a rodada preservou o encontro da edição livre.

### Alternativa no papel

Escreva a nota em duas fichas. Altere apenas a cópia. Coloque sobre ela uma terceira ficha com um dos lados da figura 25.14. Ao cancelar o descarte, retire só a pergunta. Ao descartar, retire também a cópia. Ao salvar a edição, atualize a primeira ficha. Use a ponta de um lápis para marcar o foco em cada etapa.

## 26 · Padrões de experiência

Baixe [26-experiencia.html](26-experiencia.html) e abra o arquivo no navegador. Use as páginas 372 a 391 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). O laboratório simula o relógio, o armazenamento, a permissão e a equipe da oficina. Funciona offline e não pede acesso ao sistema nem envia dados.

### Do hotel até a entrada

1. Às 13:40, marque **Incluir local**. Confira exatamente qual trecho mudou na prévia e compare com a [atividade 01](../volume-3/exercicios/cap26-q01.md).
2. Escolha **Lembrar às 13:50** e permita o aviso. Guarde o ingresso e confira o pedido removido. Avance até o trajeto. Abra a cópia e volte à oficina. O foco deve retornar ao botão de abertura.
3. Chegue à entrada. Mostre K82 à equipe. Leia a resposta antes de simular a autorização. Quais informações o telefone desconectado pode verificar sozinho?
4. Use **Restaurar viagem**, dispense o aviso e avance sem guardar. Tente abrir no trajeto. Na entrada, peça ajuda na mesa e escolha **Registro ausente**. Repita com o registro localizado. A [atividade 02](../volume-3/exercicios/cap26-q02.md) acrescenta uma terceira possibilidade.
5. Restaure a viagem. Compare recusar a permissão, desligar o pedido e deixar o horário chegar sem guardar a cópia. Com a rede disponível até as 14h, quanto tempo resta se você só começar às 13:57? Refaça a conta para o ônibus da [atividade 03](../volume-3/exercicios/cap26-q03.md).

### Movimento e teste de rótulos

Abra a figura 26.14. Percorra 0%, 50% e 100% com as setas. A reprodução reserva 850 ms por quadro para observação. Pause e volte ao início. O movimento reduzido no sistema ou na página desativa a reprodução e mostra o ingresso inteiro já no quadro intermediário. O percentual indica o instante da apresentação visual.

Escolha A ou B e use **Iniciar teste** antes de entregar a tela. Cada rodada começa sem rede, com uma cópia pronta, e mantém a viagem livre intacta. Leia a tarefa, observe a primeira escolha e registre a orientação antes de dar uma pista. A pessoa pode voltar da reserva ou da ajuda, encerrar em outra tela ou interromper. Abrir o ingresso conclui a tarefa de apresentação. Copie o resultado antes de voltar e confira o denominador da [atividade 04](../volume-3/exercicios/cap26-q04.md).

### Ensaio em papel

Use três fichas para representar reserva, ingresso e decisão da equipe. No hotel, retire a segunda ficha se a pessoa sair sem guardar. Na portaria, entregue a terceira somente após a conferência. Para comparar os rótulos, restaure a segunda ficha e mostre apenas um lado da figura 26.15 por participante.

## 27 · Estados, feedback e tratamento de erros

Baixe [27-estados.html](27-estados.html) e abra o arquivo no navegador. Acompanhe as páginas 392 a 411 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). O laboratório simula o recebimento de quatro blocos de 1 MB. Tudo acontece na página, sem downloads reais, gravação de notas no disco, som ou vibração. **Restaurar ensaio** reinicia a oficina, a nota e a demonstração de movimento.

### Qual foi a última etapa confirmada?

1. Escolha **Guardar ingresso**. O total ainda é desconhecido. Compare essa espera com os estados da [atividade 01](../volume-3/exercicios/cap27-q01.md). Receba dois blocos e interrompa o download. A parte incompleta foi descartada. A reserva permanece confirmada.
2. Tente novamente e receba quatro blocos. Compare a barra cheia com a disponibilidade do botão de abertura. Calcule o tempo restante no exemplo da [atividade 02](../volume-3/exercicios/cap27-q02.md).
3. Interrompa a conferência. O ensaio agora está sem rede. Em **Simular leitura local**, escolha a pasta inacessível e use **Conferir cópia**. Repita a leitura com K82 de hoje. Abra o documento e volte à oficina. Tente remover e depois escolha manter a cópia.
4. Repita a interrupção após os quatro blocos com K81 de ontem ou nenhum arquivo. Confira as instruções da mesa. Simule a volta da rede. O que ainda falta para chegar a uma cópia verificada?
5. Restaure o ensaio. Cancele o pedido 1 depois de dois blocos. Conclua o pedido 2 e use **Entregar erro antigo**. Confira qual pedido continua disponível e o registro da tentativa cancelada. Edite a nota e explore o histórico da [atividade 03](../volume-3/exercicios/cap27-q03.md). Salve ou descarte o rascunho antes de percorrer as edições salvas.

### Sinais e teste de rótulos

Na figura 27.13, use as setas para comparar antes, meio e fim. O resultado chega antes do quadro central. Pause ou volte ao início. A reprodução usa 850 ms por quadro para observação. Com movimento reduzido no sistema ou na página, a reprodução automática fica indisponível e o visto aparece inteiro assim que a leitura termina.

Na figura 27.15, selecione uma versão e use **Iniciar teste** antes de passar a tela a outra pessoa. A rodada sempre tem uma cópia correta pendente de conferência, independentemente da oficina acima. Anote a primeira ação, os retornos e o encerramento. Registre qualquer orientação antes de dar a pista. Copie o resultado antes de voltar. As contagens da [atividade 04](../volume-3/exercicios/cap27-q04.md) são diferentes das contagens da página 407.

### Ensaio em papel

Reúna quatro quadrados, cada um representando 1 MB. Ao completar a transferência, mantenha a ficha do ingresso coberta até o fim da leitura. Compare K81 de ontem com K82 de hoje. Repita sem ficha e depois com a ficha fechada em um envelope que não pode ser aberto. Que mensagem cabe em cada caso?

## 28 · Gestos e métodos de interação

Baixe [28-gestos.html](28-gestos.html), abra o arquivo no navegador e acompanhe as páginas 412 a 431 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). **Restaurar** reinicia a ficha, os atalhos e os quadros. O laboratório usa um ingresso fictício e funciona sem rede.

1. Puxe a alça azul para baixo. A linha marca 60 dos 120 px CSS da faixa. Solte antes da linha e depois sobre ela. Repita passando de 60 e recuando. A [atividade 01](../volume-3/exercicios/cap28-q01.md) explora a diferença entre recuar e cancelar. Com a sala aberta, suba para recolher.
2. Experimente **Mostrar sala** com Enter ou Espaço. Avance com Tab até **Ver orientação**. Use Escape e confira onde o foco reaparece. Fora da alça, role a página. Na [atividade 03](../volume-3/exercicios/cap28-q03.md), adapte o percurso para uma legenda.
3. Em **Atalhos**, arraste Ingresso sobre Lista e solte. Depois solte na faixa acima de Mapa. Use **Restaurar ordem** e **Subir ingresso**. Compare a posição e o horário com a [atividade 02](../volume-3/exercicios/cap28-q02.md). A página simula a reordenação local de um atalho.
4. Abra **Três quadros da abertura**. Pause a reprodução de 850 ms por quadro ou use as setas na barra. Aos 72 px, a mensagem antecipa a abertura. Reduza o movimento na página ou no sistema. A alça então fica parada até a soltura e a reprodução automática fica indisponível.
5. Escolha A ou B e use **Iniciar teste**. Entregue uma só versão por pessoa. Anote a primeira ação, se houve ajuda e o nome da sala que a pessoa disse. Uma tentativa pela alça que não abriu o detalhe ou uma visita à agenda antes do acerto conta como recuperação se a pessoa conseguir abrir depois sem pista. Use **Registrar ajuda** antes de orientar e **Interromper** se a pessoa desistir. Copie o resultado antes de encerrar. Compare a simulação da página 427 com os dados independentes da [atividade 04](../volume-3/exercicios/cap28-q04.md).

Sem navegador, faça a régua de 12 cm da página 430. Cubra o nome da sala até uma soltura válida ou até a pessoa indicar o botão. Use três cartões de papel para ensaiar a mudança de ordem.

## 29 · Animações e microinterações

Baixe [29-movimento.html](29-movimento.html) e abra o arquivo sem rede. Acompanhe as páginas 432 a 451 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). O objetivo é reencontrar a oficina e escolher a visita seguinte. **Restaurar** volta ao roteiro de 18 de maio.

1. Em **Forma**, percorra os cinco instantes pelos botões ou pelas setas na barra. Anote a altura da borda superior a cada 120 ms. Na metade, a borda está em 60. Qual foi a distância percorrida no primeiro quarto? Compare com a fotografia da [atividade 01](../volume-3/exercicios/cap29-q01.md).
2. Em 50%, alterne **Zoom** e **Forma**. Compare a largura de cada cartão com a linha original de 180 unidades. Use **Câmera lenta**, ative **Mover Museu** e tente seguir a oficina. Repita com o Museu parado. Pause e peça **Voltar**. Na [atividade 02](../volume-3/exercicios/cap29-q02.md), decida como reconhecer a visita se a agenda mudar.
3. Use **Retirar cópia local** e abra a ficha. Qual informação permanece quando K82 desaparece? Com **Reduzir movimento** ou a preferência do sistema, a troca é direta. Confira os dois extremos. Em **Atalhos**, bloqueie a ordem e tente subir o ingresso. Desbloqueie e repita. Leia a posição final antes de responder à [atividade 03](../volume-3/exercicios/cap29-q03.md).
4. Escolha uma versão por pessoa em **Teste de retomada**. Inicie com o ingresso aberto. Depois da volta, observe a primeira escolha. Use **Registrar ajuda** antes de dar uma pista e **Interromper** se a pessoa desistir. Copie o resultado antes de encerrar, inclusive a transição exibida. A preferência por menos movimento pode levar a um corte na versão B. Compare os dados fictícios da página 448 com os grupos independentes da [atividade 04](../volume-3/exercicios/cap29-q04.md).

Sem navegador, desenhe os cinco cartões da página 450 e percorra a sequência de trás para a frente. Repita só com as pontas. Em que ponto da agenda o leitor procura a próxima visita?

## 30 · Física e matemática do Motion Design

Baixe [30-fisica.html](30-fisica.html) e abra no navegador sem rede. Use as páginas 452 a 471 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). A oficina das 15h continua a mesma. **Restaurar** recupera a curva suave em 240 ms e mantém a preferência de movimento do sistema.

1. Em **Borda**, escolha 480 ms e 50%. Alterne Reta e Suave. A borda está em 60 u nos dois casos. Compare a velocidade na curva de baixo e dobre a duração. A [atividade 01](../volume-3/exercicios/cap30-q01.md) aplica a mesma conta a um letreiro.
2. Mude para **Bézier B** em 480 ms. Compare 50% e 62,5%. Qual desses instantes corresponde à metade do deslocamento? Use **Ver no gráfico** para alcançar a barra pelas setas. A [atividade 02](../volume-3/exercicios/cap30-q02.md) traz outros controles.
3. Em **Alça**, escolha 240 u/s e amortecimento 20. Aos 100 ms, use **Voltar** com a reprodução parada. A nova trajetória começa na posição anterior com a mesma velocidade. Avance 16 ms e observe o sentido. Use **Retomar soltura** para repetir com outra velocidade. Na [atividade 03](../volume-3/exercicios/cap30-q03.md), troque o alvo e calcule o instante da inversão.
4. Em 300 ms, compare os amortecimentos 10, 20 e 30. Reproduza em câmera lenta e pause. Com movimento reduzido, os gráficos continuam disponíveis para leitura estática e a consulta da sala usa troca direta.
5. Em **Teste da oficina**, escolha uma versão por pessoa. Observe se ela tenta repetir a abertura. Ao voltar, registre qual sala escolheu primeiro. Use **Registrar ajuda** antes de orientar e **Interromper** se ela desistir. Copie o resultado antes de encerrar. O contador de consultas registra as aberturas efetivadas. Para analisar tentativas de repetição observadas, use a [atividade 04](../volume-3/exercicios/cap30-q04.md).

Sem navegador, desenhe os gráficos em papel quadriculado como na página 470. Compare a inclinação no meio do percurso e confira as posições da alça nas páginas 463 a 466.

## 31 · Design de comportamentos dinâmicos

Baixe [31-comportamento.html](31-comportamento.html) e abra no navegador sem rede. Use as páginas 472 a 491 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). Os dados da oficina e das tentativas são fictícios. **Restaurar** reinicia a experiência.

1. Marque **Passo a passo** antes de abrir a oficina das 15h. Avance 200 ms, abra **Como chegar**, peça **Voltar ao roteiro**, avance 100 ms e escolha **Reabrir**. Avance 32 ms. Confira 50,51% e uma só consulta. Use **Enviar fim anterior**. O fim da ordem 2 deve ser ignorado. Refaça a [atividade 01](../volume-3/exercicios/cap31-q01.md).
2. Inclua a mostra das 14h, desmarque **Passo a passo** e volte ao roteiro. Compare as margens em pixels. Pressione Tab para alcançar o Jardim. Retorne à oficina e remova a sessão das 15h. Ao voltar, confira o aviso e a diferença entre a sessão removida e a das 13h. A [atividade 02](../volume-3/exercicios/cap31-q02.md) explora o limite da rolagem.
3. Experimente **Simular pausa e retomada do app** durante a primeira abertura, com o caminho expandido. Repita durante a volta. O destino muda. Compare duas velocidades na [atividade 03](../volume-3/exercicios/cap31-q03.md).
4. A preferência de redução do sistema sempre permite a troca direta. Para estudá-la com movimento permitido, marque **Reduzir movimento** durante a volta. A faixa vai ao destino e o foco volta à linha.
5. No teste, comece uma versão por pessoa. O foco na volta deve ficar na oficina em A e B. Só varia a margem. Confira a visibilidade da próxima visita. Registre a ajuda antes de dar uma pista. Copie o desfecho antes de preparar outra tentativa. Use a [atividade 04](../volume-3/exercicios/cap31-q04.md) para treinar a contagem.

Sem navegador, numere os pedidos e entregue os avisos fora de ordem, como na página 490. Com cartões de papel, mude a ordem das visitas e reposicione a sessão das 15h.

## 32 · UX Writing e comunicação

Baixe [32-escrita.html](32-escrita.html) e abra no navegador sem rede. Siga as páginas 492 a 511 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). **Restaurar** recupera a oficina das 15h com conexão simulada e a cópia legível. O laboratório usa dados fictícios em memória.

1. Em **Ingresso**, desligue a conexão. Abra a cópia. Retire a oficina do roteiro e verifique que K82 continua disponível. Desfaça a remoção. Compare com a [atividade 01](../volume-3/exercicios/cap32-q01.md).
2. Escolha **Incerta**, acione **Conferir de novo** e simule uma cópia **Ausente**. Veja as opções, recupere a conexão e baixe o ingresso. Observe a diferença entre transferência concluída e documento conferido. Teste os seis casos da página 506 e resolva a [atividade 02](../volume-3/exercicios/cap32-q02.md).
3. Em **Texto**, compare K8, K80 e K82. Varie a região e a quantidade. No exemplo em árabe, confira a seta de retorno e a sequência K82. A data refere-se a outra oficina, em 5 de junho de 2027, às 15h em São Paulo. A [atividade 03](../volume-3/exercicios/cap32-q03.md) transfere o problema para um portão.
4. Em **Teste**, escolha A ou B por sorteio. Mostre uma versão por pessoa, sem revelar as opções de correção. Registre separadamente se ela entendeu a ausência da cópia e se propôs conectar e baixar. Libere a interação só depois de ouvir a explicação. Anote a primeira ação, a ajuda antes de oferecê-la e a eventual interrupção. Copie o resultado antes da próxima tentativa. Refaça a tabela da [atividade 04](../volume-3/exercicios/cap32-q04.md).

Sem navegador, cubra uma das versões da página 507 e faça o percurso em papel da página 510. Repita com uma cópia legível para conferir se a pessoa tenta buscar conexão sem necessidade.

## 33 · Acessibilidade e inclusão

Baixe [33-acessibilidade.html](33-acessibilidade.html) e abra o arquivo sem rede. Acompanhe as páginas 512 a 531 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). As visitas e respostas do exercício são fictícias. A página guarda o percurso apenas durante a tentativa, sem gravar áudio.

1. Com **B · Troca direta** e fundo opaco, inicie a tentativa. Avance com Tab até a oficina das 15h, abra com Enter e confira a sala Sol e o código K82. Use Escape e confira se o próximo Tab leva ao Jardim. Repita com **Fechar ingresso**. Compare com a [atividade 01](../volume-3/exercicios/cap33-q01.md).
2. Em outra tentativa, amplie o texto da tarefa. Experimente o zoom e uma janela estreita. Solicite o fundo translúcido. Sem suporte detectável, com cores forçadas ou com a preferência de redução, o fundo fica opaco. Faça a [atividade 02](../volume-3/exercicios/cap33-q02.md).
3. Fora da tentativa, abra **Prática independente**. Use **Subir Jardim** e **Descer Jardim** com teclado e com um toque. Confira o anúncio de posição e a ordem da lista. A agenda do teste permanece em ordem cronológica. Resolva a [atividade 03](../volume-3/exercicios/cap33-q03.md).
4. Compare A e B com a mesma tarefa, o mesmo método de entrada, texto e fundo opaco. A solicita um deslocamento de 180 ms. A redução local ou do sistema prevalece. Anote o efeito aplicado e o que a pessoa percebeu. Use o roteiro da página 527 e respeite a escolha de interromper.
5. Quem observa marca a ajuda antes da dica, inclusive dentro do ingresso, e registra correções orais. No Jardim, confirme a sala apenas se a resposta estiver correta. **Rever ingresso** permite a correção. Copie o desfecho antes de preparar outra tentativa. **Restaurar** recupera B e o fundo opaco. Classifique os seis casos da [atividade 04](../volume-3/exercicios/cap33-q04.md).

## 34 · Visualização de dados e informações

Baixe [34-informacao.html](34-informacao.html) e abra o arquivo sem rede. Consulte as páginas 532 a 551 do [Volume I](../publicacao/Formacao_UI_UX_Volume_I.pdf). O parque é fictício e usa UTC−03. As previsões permanecem fixas para isolar o efeito da escolha de rota e da hora de saída.

1. Comece pelo Lago. Compare a chegada às 16h47 com o prazo de 16h55. Selecione a Ponte com as setas ou por toque. Avance cinco minutos e confira a chegada às 17h02. A janela do laboratório vai até 17h15 para acomodar todas as saídas. A [atividade 01](../volume-3/exercicios/cap34-q01.md) usa os primeiros 30 minutos dessa escala.
2. Em **Duração a pé em minutos**, teste o eixo a partir de 10. As barras passam a representar 2 e 12 unidades de comprimento, embora os valores permaneçam 12 e 22 minutos. Volte ao zero e resolva a [atividade 02](../volume-3/exercicios/cap34-q02.md).
3. Escolha o Lago e compare 16h43 com 16h44. Use as setas no controle de saída ou os botões de um minuto. Alterne para UTC. A chegada avança três horas e a diferença em relação ao prazo permanece igual. Compare com a [atividade 03](../volume-3/exercicios/cap34-q03.md).
4. Simule o portão sem confirmação. A agenda fica disponível. A estimativa de chegada, o traçado e as comparações voltam ao desmarcar a opção. Verifique se o percurso anterior foi preservado.
5. Use **Restaurar** e depois **Ler só em texto**. Sem o mapa ou a tabela, localize origem, destino, duração e chegada. Refaça o teste da página 547 e confira as respostas da [atividade 04](../volume-3/exercicios/cap34-q04.md). Sem JavaScript, use o ensaio em papel no próprio arquivo.

## Escopo dos laboratórios

O código original segue a licença [MIT](../LICENSES/MIT.txt). Os exemplos funcionam sem servidor. A escolha dos arquivos locais não define a tecnologia do futuro site. Liquid Glass, rolagem e outras experiências serão estudados nos respectivos capítulos.

### Testes dos laboratórios

A verificação dos pull requests usa Chrome no Ubuntu 24.04 e registra a versão no log. Para reproduzir com Chrome instalado, instale `playwright==1.56.0` em um ambiente Python separado. Na raiz, execute `python3 scripts/testar_cap01.py`, `python3 scripts/testar_cap02.py`, `python3 scripts/testar_cap03.py`, `python3 scripts/testar_cap04.py`, `python3 scripts/testar_cap05.py`, `python3 scripts/testar_cap06.py`, `python3 scripts/testar_cap07.py`, `python3 scripts/testar_cap08.py`, `python3 scripts/testar_cap09.py`, `python3 scripts/testar_cap10.py`, `python3 scripts/testar_cap11.py`, `python3 scripts/testar_cap12.py`, `python3 scripts/testar_cap13.py`, `python3 scripts/testar_cap14.py`, `python3 scripts/testar_cap15.py`, `python3 scripts/testar_cap16.py`, `python3 scripts/testar_cap17.py`, `python3 scripts/testar_cap18.py`, `python3 scripts/testar_cap19.py`, `python3 scripts/testar_cap20.py`, `python3 scripts/testar_cap21.py`, `python3 scripts/testar_cap22.py`, `python3 scripts/testar_cap23.py`, `python3 scripts/testar_cap24.py`, `python3 scripts/testar_cap25.py`, `python3 scripts/testar_cap26.py`, `python3 scripts/testar_cap27.py`, `python3 scripts/testar_cap28.py`, `python3 scripts/testar_cap29.py`, `python3 scripts/testar_cap30.py`, `python3 scripts/testar_cap31.py`, `python3 scripts/testar_cap32.py`, `python3 scripts/testar_cap33.py` e `python3 scripts/testar_cap34.py`.

- [Capítulo 1](../scripts/testar_cap01.py) — gravação, segundo acionamento, retorno ao roteiro, conservação do rascunho, nova tentativa e restauração durante a espera.
- [Capítulo 2](../scripts/testar_cap02.py) — seleção, foco, marcador, convite, histórico, mapa oculto, retorno à edição e restauração com redução de movimento. Também verifica o estado final após a animação.
- [Capítulo 3](../scripts/testar_cap03.py) — seis linguagens, abertura do bilhete, base opaca e quatro combinações de contraste.
- [Capítulo 4](../scripts/testar_cap04.py) — cinco referências, estado inicial, erro, retorno pelo teclado, rótulo longo, revisão e edição de um ponto salvo.
- [Capítulo 5](../scripts/testar_cap05.py) — medida dos três vãos, mudança de plataforma, cores dos quadrados e diâmetros dos círculos antes e depois de ocultar os vizinhos.
- [Capítulo 6](../scripts/testar_cap06.py) — hora passada, correção pelo teclado, falha e nova tentativa, cancelamento, histórico, restauração e geometria dos quatro alvos.
- [Capítulo 7](../scripts/testar_cap07.py) — escolha por setas, foco, passagem do ponteiro, cancelamento com mouse, pausa e retomada, medidas da grade e dos círculos.
- [Capítulo 8](../scripts/testar_cap08.py) — ensaio com duas versões, consulta, falha, recuperação, foco, classificação das notas, contagens e restauração.
- [Capítulo 9](../scripts/testar_cap09.py) — tamanho dos horários, estilo e dimensões dos botões, retorno do foco e geometria do diagrama em cinco larguras.
- [Capítulo 10](../scripts/testar_cap10.py) — pedido de saída, foco dos diálogos, reversão, descarte, gravação com falha, nova tentativa e histórico temporário.
- [Capítulo 11](../scripts/testar_cap11.py) — recusa, sugestão de portão, convite, envio, descarte e ausência de requisição de localização.
- [Capítulo 12](../scripts/testar_cap12.py) — duas listas, inversão da ordem, retorno à origem, cópia ausente, recuperação e registro do desfecho.
- [Capítulo 13](../scripts/testar_cap13.py) — triângulo nas dez posições, centroide, dimensões dos alvos, nomes das ações, foco e escala da ilustração.
- [Capítulo 14](../scripts/testar_cap14.py) — controles de raio e recuo, exibição dos centros e restauração.
- [Capítulo 15](../scripts/testar_cap15.py) — mudança de coluna em 347 e 348 px, escolha por setas, última opção visível, texto ampliado, mudança de orientação, confirmação e restauração.
- [Capítulo 16](../scripts/testar_cap16.py) — contagem das linhas de texto, escala de 100% a 200%, espaçamentos, troca de família, manutenção da escolha e limpeza da resposta anterior.
- [Capítulo 17](../scripts/testar_cap17.py) — limites de contraste, inversão, erro no código, quatro pares do jardim, foco, disponibilidade e manutenção do horário anterior após falha.
- [Capítulo 18](../scripts/testar_cap18.py) — largura e peso dentro de um alvo fixo, horários com e sem imagem, contagem por setores e dados, falha, retomada e fim com e sem movimento.
- [Capítulo 19](../scripts/testar_cap19.py) — primeiras ações, reencontro, caminhos e cores dos SVGs da oficina, tamanhos, comandos da luz e mudança de preferência durante a reprodução.
- [Capítulo 20](../scripts/testar_cap20.py) — troca de aparência com a confirmação aberta, preservação da seleção, lotação, oito configurações do mapa e leitura do quadro intermediário.
- [Capítulo 21](../scripts/testar_cap21.py) — quatro combinações de lista e pista, interrupções, ajuda antes e depois do erro, retorno ao ingresso por código, descrições das estampas e três quadros.
- [Capítulo 22](../scripts/testar_cap22.py) — cópia de edição, limites dos ajustes, falha, nova tentativa, versões de saída, previsão, ajuda, interrupção e movimento do interruptor.
- [Capítulo 23](../scripts/testar_cap23.py) — grupos livres, equivalência das posições nas duas árvores, voltas, ajuda, interrupção, filtros, retorno do foco e movimento da linha de K82.
- [Capítulo 24](../scripts/testar_cap24.py) — formatos de hora, limite por dia, preservação do rascunho, links do resumo, foco, tentativas, ajuda, interrupção e movimento.
- [Capítulo 25](../scripts/testar_cap25.py) — alça e controles de altura, soltura e interrupção do gesto, Escape por camada, rascunho, descarte, retomada, ajuda e troca direta.
- [Capítulo 26](../scripts/testar_cap26.py) — oferta e recusa do aviso, retirada do pedido, viagem com e sem cópia, consulta da equipe, prévia de texto, teste de rótulos e movimento reduzido.
- [Capítulo 27](../scripts/testar_cap27.py) — barra cheia, verificação local, pasta inacessível, tentativa cancelada, erro tardio, desfazer e refazer, rótulos e movimento reduzido.
- [Capítulo 28](../scripts/testar_cap28.py) — distância e direção na soltura, cancelamento, foco, reordenação com e sem arraste, geometria dos rótulos e três quadros da abertura.
- [Capítulo 29](../scripts/testar_cap29.py) — medidas em cinco instantes, pausa, inversão, cópia ausente, ordem bloqueada, retomada por teclado e redução de movimento durante a volta.
- [Capítulo 30](../scripts/testar_cap30.py) — interpolação, velocidades, aceleração, três regimes de amortecimento, reversão durante a abertura e consulta sem movimento.
- [Capítulo 31](../scripts/testar_cap31.py) — reversão, avisos atrasados, redução durante a volta, foco após inserção ou remoção, limites da barra e desfechos de retomada.
- [Capítulo 32](../scripts/testar_cap32.py) — seis combinações de rede e cópia, entrada de código, três idiomas, geometria do aviso e respostas orais separadas da execução.
- [Capítulo 33](../scripts/testar_cap33.py) — ordem de foco, fechamento pelo botão e por Escape, preferências, troca de posição e separação dos quatro desfechos.
- [Capítulo 34](../scripts/testar_cap34.py) — escalas, limite inclusivo, mapa, lista textual, mudança de fuso e recuperação do portão.

Os testes verificam funcionamento offline, teclado e foco em 1280 px, toque simulado em 320 e 390 px, ampliação de texto em 320 px e alternativa sem JavaScript. Em telas estreitas, os testes iniciam com movimento reduzido. Os capítulos 18 a 31 e o capítulo 33 também verificam o movimento permitido e a opção local para desativá-lo. Os laboratórios 32 e 34 usam trocas diretas nas duas condições de movimento. A simulação não substitui a leitura com VoiceOver nem o uso em telefone físico.
