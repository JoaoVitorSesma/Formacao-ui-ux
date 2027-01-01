# Matriz inicial de cobertura
Esta é uma matriz de planejamento. Cada página e subtema deverá ser verificado durante a pesquisa, com status, fonte, versão, capítulo e justificativa para temas especializados. Não equivale a uma auditoria concluída.

| Área oficial | Capítulos principais |
|---|---|
| Getting Started / Design principles | 2, 10, 35 |
| Foundations | 9, 11, 13–20, 29–33, 36–40 |
| Patterns | 23–27, 29, 31, 34, 59 |
| Components | 21–25, 40–41, 52–55 |
| Inputs | 7, 22, 24, 28, 33, 35, 45 |
| Technologies | 41, 56, apêndice E |
| Temas de qualidade e auditoria | 57–59 |

## Acompanhamento de UX e movimento

A [auditoria curricular](AUDITORIA-CURRICULAR.md) compara conteúdo disponível e planejamento. As [fontes metodológicas e marcações dos vídeos](../referencias/auditoria-curricular.md) orientam as oficinas. Antes de indicar cobertura das HIG, conferir o conteúdo efetivamente produzido, a versão e o teste em cada capítulo.

## Registro a completar
Para cada subtema: URL, título da página, versão, data de consulta, capítulo, prioridade, status (a verificar/verificado/coberto), restrições por plataforma e observações. Catalogar páginas especializadas de jogos, saúde, casa conectada, multimídia e outras tecnologias no apêndice E. Destacar mudanças e limitações por versão.

## Referências de partida (a conferir na produção)
- Apple HIG — https://developer.apple.com/design/human-interface-guidelines/
- Apple Design — https://developer.apple.com/design/
- Apple Design Resources — https://developer.apple.com/design/resources/
- Develop in Swift — https://developer.apple.com/tutorials/develop-in-swift/
- Liquid Glass — https://developer.apple.com/documentation/technologyoverviews/liquid-glass
- WWDC — https://developer.apple.com/videos/
- Material — https://m3.material.io/
- Fluent 2 — https://fluent2.microsoft.design/
- Carbon — https://carbondesignsystem.com/
- GOV.UK — https://design-system.service.gov.uk/
- WebKit — https://webkit.org/blog/
- WCAG — https://www.w3.org/WAI/standards-guidelines/wcag/
- Referências criativas: Awwwards, Codrops, sites de produtos Apple, GSAP Showcase, Three.js; fontes primárias de ferramentas e pesquisas sobre homogeneização da IA, incluindo estudos empíricos e análises publicadas pelos fabricantes. Verificar datas, escopo e metodologia.

## Capítulo 1 · Introdução ao UI/UX

Fontes consultadas em 26 de dezembro de 2026. O [registro de fontes](../referencias/fontes.csv) indica o trecho usado. Os termos UI e UX recebem definições didáticas a partir do exemplo. A descrição do trabalho de produto ilustra uma prática profissional. O Dérive e os resultados numéricos do exercício são fictícios.

| Subtema | Base de estudo | Limite da interpretação |
|---|---|---|
| UI, UX, CX e Product Design | Apple HIG, Buttons e Feedback. Performance.gov e GitLab Handbook | O escopo do serviço e as atribuições das equipes variam entre organizações. |
| Design centrado no usuário | ISO 9241-210, resumo público. Apple WWDC17, sessão 818. GOV.UK Service Manual | O roteiro de teste é uma proposta e não foi aplicado a participantes. |
| Design de interação | Apple HIG, Feedback, Buttons e Writing | A sequência de estados e a preservação do rascunho são escolhas do exemplo. |
| Estética, funcionalidade e usabilidade | ISO 9241-11, resumo público. W3C WAI. Apple HIG, Accessibility | O contraste e o agrupamento ajudam a distinguir estados. A compreensão depende de avaliação com pessoas. |

## Capítulo 2 · Filosofia de design da Apple

As oito seções de [Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles) e a [sessão 250 da WWDC26](https://developer.apple.com/videos/play/wwdc2026/250/) fundamentam o capítulo. Termos em português, perguntas de revisão, figuras e exemplos do Dérive são escolhas editoriais. Consulte o [registro de fontes](../referencias/fontes.csv) para localizar cada orientação.

| Subtema | Aplicação | Como conferir |
|---|---|---|
| Purpose e Simplicity | Apresentar o encontro com hora, saída e referência | Identificar o lugar mesmo sem a ilustração. |
| Agency e Responsibility | Desfazer uma mudança e limitar os dados do convite | Corrigir a saída sem solicitar localização nem comunicar uma entrega fictícia. |
| Familiarity e identidade | Separar o que identifica o produto daquilo que permite agir | Comparar a leitura do ponto de encontro com duas hierarquias de marca. |
| Flexibility e hardware | Preservar a tarefa com outros tamanhos de texto e formas de entrada | Conferir teclado e toque. Tratar a resposta tátil nativa como proposta. |
| Craft e Delight | Manter mapa, resumo e convite coerentes | Alternar o ponto e desfazer, inclusive com movimento reduzido. |

## Capítulo 3 · História e evolução do design

[Fontes de 26 de dezembro de 2026](../referencias/fontes.csv). As publicações de época documentam anúncios. As leituras de estilos são categorias de análise, sem pressupor uma influência direta sobre a Apple. A revisão editorial continua aberta.

| Subtema | Base consultada | O que conferir no Dérive |
|---|---|---|
| Bauhaus, Suíça e Rams | Bauhaus-Archiv, Confederação Suíça e Vitsœ | Isolar contraste, alinhamento e compreensão de uma ação. |
| Seis linguagens visuais | NN/g e Figma | Comparar o mesmo embarque e explicitar as variáveis de cada par. |
| Marcos da Apple | Guia do Macintosh de 1984, anúncios da Apple e WWDC23 e 25 | Diferenciar mudança de material, modo de entrada e organização do conteúdo. |
| Liquid Glass e design espacial | HIG sobre materiais, visionOS e ornamentos | Separar navegação e conteúdo. Conferir o que acompanha a janela. A demonstração web não reproduz os sistemas nativos. |
| Legibilidade na web | W3C, composição alfa e WCAG 2.2, critérios 1.4.3 e 1.4.11 | Resolver o caso de cinza uniforme e explicar os limites da conta em fundos complexos. |

## Capítulo 4 · Sistemas de design de referência

[Fontes consultadas em 26 de dezembro de 2026](../referencias/fontes.csv). A referência principal é o iPhone. Cada par mantém a tarefa, o tamanho da área desenhada, os dados, a ordem e a seleção. A comparação da resposta inicial constitui um ensaio separado.

| Referência | O que se verifica nas fontes | O que o exercício testa |
|---|---|---|
| Apple HIG | Seleção e navegação, áreas de toque, retorno, acessibilidade e materiais | Distinguir escolher, revisar e salvar no roteiro. |
| Material 3 Expressive | Hierarquia por forma e cor, seleção de uma linha no Compose | Reconhecer a escolha sem depender de animação. |
| Fluent 2 e Windows 11 | Seleção inicial no React, valores semânticos e materiais nativos | Separar uma sugestão de uma resposta e distinguir Mica de Acrylic. |
| IBM Carbon | Agrupamento, rótulos com quebra de linha e teclado | Conferir uma escolha exclusiva com texto longo. |
| GOV.UK | Ausência de resposta inicial, revisão, resumo e correção de erros | Recuperar uma omissão e permitir uma mudança antes de salvar. |
| W3C | Agrupamento HTML, teclado e tamanho dos alvos na web | Registrar a unidade medida e o percurso de foco no protótipo. |

Os desenhos e o HTML são interpretações do Dérive. A comparação entre famílias não isola uma causa. Os dados numéricos são fictícios e a avaliação com pessoas está pendente.

## Capítulo 5 · Psicologia e percepção visual

[Fontes consultadas em 26 de dezembro de 2026](../referencias/fontes.csv). O caso do Dérive é uma baldeação fictícia em Vila Nova. A leitura de diagramas de percepção orienta hipóteses para a interface. Uma conclusão sobre passageiros exige avaliação com pessoas.

| Tema | Evidência verificada | O que conferir no exercício |
|---|---|---|
| Gestalt | Revisão de Wagemans e estudos de proximidade, região comum e integração de contornos | Comparar distâncias, semelhança, simetria, continuidade e fechamento. |
| Figura e fundo | Junções em T, oclusão e camadas nas HIG | Manter a troca de plataforma visível quando o painel cobre o mapa. |
| Ilusões | Contraste simultâneo e configuração dos círculos de Ebbinghaus | Conferir o cinza e o diâmetro em condições conhecidas. |
| Atenção | Modelo Guided Search 6.0 | Separar o objetivo de busca da saliência e do percurso do olhar. |
| iPhone | Layout, tipografia, cor, materiais e critérios de VoiceOver da Apple | Conferir o próximo trem com texto ampliado e sem depender de cor. |
| Web | WCAG 2.2, critérios 1.3.1, 1.3.2, 1.4.1 e 1.4.3 | Verificar a estrutura, a ordem de leitura e o contraste de texto comum. |

As distâncias em pixels CSS são parâmetros da demonstração. Os desenhos em papel e a simulação web têm escalas próprias. A implementação em iOS e a avaliação de acessibilidade em aparelho físico ficam pendentes.

## Capítulo 6 · Princípios de usabilidade

[Fontes consultadas em 26 de dezembro de 2026](../referencias/fontes.csv). O Dérive permite editar um lembrete pessoal de uma balsa. O horário da travessia é fixo. A simulação funciona em memória e dispensa permissões do aparelho.

| Tema | Evidência verificada | Aplicação e limite |
|---|---|---|
| iPhone | HIG sobre familiaridade, listas, botões, entrada, alertas, feedback e reversão | Antecipar o efeito de uma ação, validar a hora e permitir a correção. |
| UserNotifications | Autorização, apresentação e solicitação local | Separar a preferência salva de um pedido ao sistema e da entrega. |
| Apontamento | Fitts e formulação de Shannon apresentada por MacKenzie | Comparar o índice de dificuldade para alvos definidos. Sem coeficientes medidos, não estimar tempos. |
| Reação de escolha | Modelo de Hick-Hyman e revisão de Proctor e Schneider | Comparar alternativas equiprováveis e discutir os limites em menus reais. |
| Expectativas | Lei de Jakob, modelos mentais e pistas de ação de Norman | Prever a interpretação de uma linha e conferir o comportamento real. |
| Memória e erros | Baddeley e Nielsen Norman Group | Reduzir cálculos implícitos e distinguir deslizes de objetivos inadequados. |
| Inspeção | Dez heurísticas de Nielsen | Relacionar cada princípio a uma hipótese verificável, sem simular depoimentos. |
| Web | WCAG 2.2, critérios 3.3.1, 3.3.3 e 4.1.3 | Identificar erros, sugerir opções futuras e expor o resultado da ação. |

## Capítulo 7 · Ergonomia e interação humano-computador

[Fontes consultadas em 26 de dezembro de 2026](../referencias/fontes.csv). A pessoa anota no Dérive o número de um armário já utilizado no terminal. O exercício envolve apenas a anotação. A interface não abre, reserva nem controla um armário.

| Tema | Referência verificada | Aplicação e limite |
|---|---|---|
| Alcance | Designing for iOS, Layout, manual do iPhone, Lehmann e Kipp, Larsen et al. | Comparar posturas e posições da ação. A área segura não define o alcance de uma mão. |
| Tamanho | Accessibility, Buttons e Images | Separar medida do controle, região acionável e desenho. Preservar o contexto de cada orientação da Apple. |
| Web | CSS Values and Units 4 e WCAG 2.2, critérios 2.5.8 e 2.5.5 | Calcular a distância entre centros e testar a exceção por espaçamento. Não converter pt de interface em px CSS. |
| Oclusão e leitura | Shift, Typography, CSS Values and Units e WCAG 1.4.10 | Distinguir cobertura pelo dedo, precisão e tamanho aparente. O esquema de visão é geométrico. |
| Métodos de entrada | Pointing devices, Focus and selection, Keyboards, Gestures e APG | Comparar seleção, passagem do ponteiro, foco e confirmação. O comportamento do HTML é verificado no navegador. |
| Interação na web | WCAG 2.2, critérios 2.1.1, 2.4.7, 2.4.11, 2.5.2 e 2.5.7 | Conferir teclado, visibilidade, cancelamento e alternativa ao arraste. A inspeção é parcial. |
| Mobilidade | Ng, Brewster e Williamson | Discutir movimento e carga nas mãos. A interrupção simulada com a pessoa parada não mede marcha. |

## Capítulo 8 · Pesquisa e experiência do usuário

[Fontes consultadas em 27 de dezembro de 2026](../referencias/fontes.csv). O capítulo retoma o convite do capítulo 2 pelo olhar de quem chega à estação. O roteiro, os registros e as contagens são exercícios fictícios. Não houve recrutamento nem coleta de dados de participantes.

| Tema | Referência verificada | Aplicação e limite |
|---|---|---|
| Propósito e contexto | Apple HIG, Design principles e Maps | Distinguir identificar o local de saber se a mensagem ainda vale. |
| Planejamento | GOV.UK Service Manual e W3C WAI | Definir a decisão, escolher o método e incluir diferentes formas de acesso. |
| Consentimento e dados | GOV.UK Service Manual e Apple HIG, Privacy | Separar o acordo para participar das permissões do app. Trabalhar com convites fictícios e dados mínimos. |
| Entrevista e observação | GOV.UK, entrevistas, contexto, notas e análise | Registrar relatos e ações, explicitar interpretações e buscar casos que as contradigam. |
| Síntese | GOV.UK, necessidades e mapa da experiência, NN/g e Christensen Institute | Construir uma hipótese de perfil e uma jornada provisória. Explorar o progresso desejado e as alternativas. |
| Fluxo e protótipo | Apple HIG, Writing e Feedback, WWDC17 sessão 818 e GOV.UK | Isolar uma linha de texto no convite e tratar separadamente a falha de atualização. |
| Validação inicial | GOV.UK, teste moderado e comunicação, NN/g e Apple HIG, Accessibility | Registrar ajuda, primeira escolha e incerteza. Os exemplos numéricos não medem desempenho do Dérive. |

## Capítulo 9 · Composição e hierarquia visual

[Fontes consultadas em 27 de dezembro de 2026](../referencias/fontes.csv). Um bilhete fictício do Dérive separa o fim do embarque da partida. A meta de largura, os vãos e os horários pertencem ao exemplo. A eficácia das alternativas depende de observação com leitores.

| Tema | Referência verificada | Aplicação e limite |
|---|---|---|
| Sequência | Apple HIG, Layout e critérios da Apple para VoiceOver, W3C WAI e WCAG 1.3.1, 1.3.2, 2.4.3 e 2.4.7 | Distinguir ênfase visual, leitura dos pares e foco dos controles. |
| Escala e contraste | Apple HIG, Typography e Color, WCAG 1.4.1 e 1.4.3 | Separar o tamanho dos horários da legibilidade dos rótulos. Calcular o contraste em fundo branco na web. |
| Composição | Apple HIG, Layout, artigo sobre distância espacial e Carbon, Spacing | Comparar alinhamento, proximidade, repetição e espaço negativo mantendo os dados. |
| Ações | Apple HIG, Buttons e GOV.UK Design System, Button | Contrastar estilos de ênfase com as mesmas duas ações. |
| Adaptação | Apple, WWDC24 sessão 10074, WCAG 1.4.4 e 1.4.10 | Dimensionar colunas e passar a uma pilha. Distinguir Dynamic Type do teste em HTML. |
| Análise comparativa | Protocolo do capítulo 8 e protótipo do Dérive | Isolar uma variável por rodada e avaliar o conjunto na situação de uso. |

## Capítulo 10 · Human Interface Guidelines

[Fontes consultadas em 27 de dezembro de 2026](../referencias/fontes.csv). O capítulo abre o módulo 3 com uma consulta guiada sobre o fechamento do editor de eventos do Dérive. A decisão se refere a uma tarefa curta com salvamento explícito. Outras áreas das HIG continuam nos capítulos indicados no início da matriz.

| Tema | Referência verificada | Aplicação e limite |
|---|---|---|
| Localização | HIG, Design principles, Patterns, Inputs e Technologies | Transformar uma dúvida sobre a interface em uma consulta por tarefa e componente. |
| Escopo | HIG, Modality e Sheets, documentação SwiftUI e App Review Guidelines | Separar orientação de projeto, comportamento de API e avaliação da loja. |
| Escolha de componente | HIG, Sheets, Action sheets, Alerts, Buttons e Feedback | Distinguir a edição, a escolha de descartar e a falha ao salvar. |
| Plataformas | Sheets, Layout, Popovers e SwiftUI, cancellationAction | Comparar uma etapa no iOS e iPadOS com uma janela do macOS. |
| Versão | Apple, WWDC25 sessão 284, Presentations | Explicitar origem e contexto da folha de ações em UIKit no iOS 26. |
| Limite técnico | SwiftUI, interactiveDismissDisabled e UIKit, Disabling the pull-down gesture for a sheet | Testar a tentativa por gesto separadamente do fechamento iniciado pelo código. |
| Rastreabilidade | Fontes acima, W3C APG e WHATWG HTML | Registrar decisão, condição, contraexemplo e teste. A simulação web não certifica o comportamento nativo. |

## Capítulo 11 · Privacidade, ética e confiança

Fontes conferidas em 27 de dezembro de 2026. O [registro](../referencias/fontes.csv) distingue orientações de design, requisitos de distribuição, documentação técnica e legislação. O estudo trata de um encontro fictício. A avaliação de um produto real depende do fluxo de dados efetivamente implementado.

| Subtema | Fontes verificadas | Aplicação e limite |
|---|---|---|
| Consentimento e contexto | HIG Privacy, Core Location, WWDC20 10162 e WWDC21 10102 | Separar autorização e precisão. Permitir a escolha manual de um portão. O modelo de distância é didático. |
| Controle sobre dados | LGPD, arts. 5º a 8º, App Privacy Details e App Review 5.1.5 | Distinguir finalidade, acesso, transmissão e retenção. Uma tela isolada não atesta conformidade. |
| Padrões manipulativos | FTC, 2022 e App Review 5.1.1(iv) | Comparar a mesma decisão com e sem compartilhamento pré-marcado. |
| Ações destrutivas | HIG Undo and redo e Alerts, App Review 5.1.1(v) e guia de exclusão | Delimitar o efeito de desfazer. Separar o pedido da conclusão da exclusão de conta. |
| IA responsável | HIG Generative AI e App Review 5.1.2(i) | Proteger o envio de dados pessoais a terceiros e conferir a sugestão antes de avisar o grupo. O erro é um contraexemplo escrito para a aula. |
| Demonstração | W3C, WCAG 2.2, 1.4.3 e 4.1.3 | Conferir contraste e mensagens de estado. Permanecem pendentes testes com tecnologia assistiva e permissões em aparelho físico. |

## Capítulo 12 · Processo de criação de interfaces

[Fontes consultadas em 27 de dezembro de 2026](../referencias/fontes.csv). O diagnóstico da Etapa I usa uma oficina fictícia para fechar o nível de Fundamentos. As necessidades e os resultados da turma são exemplos de ensino, sem atribuição a viajantes reais.

| Subtema | Fontes verificadas | Aplicação e limite |
|---|---|---|
| Problema e requisitos | Apple, Explore the app design cycle, e GOV.UK, necessidades e histórias de usuário | Separar pedido, hipótese, requisito e critério verificável. |
| Arquitetura da informação | WWDC25 359, WWDC22 10001, HIG Toolbars e Lists and tables | Organizar a programação e os ingressos, prever o retorno e identificar cada sessão. |
| Wireframes e protótipos | WWDC17 818, Develop in Swift, Build an interactive prototype, e GOV.UK, Making prototypes | Escolher o grau de detalhe necessário para testar uma mudança de cada vez. |
| Conteúdo e acesso | HIG Feedback, Typography e VoiceOver, WCAG 2.2 | Explicar a ausência de uma cópia, adaptar linhas e conferir leitura e foco. A prova web não valida o app nativo. |
| Iteração e diagnóstico | Develop in Swift, Iterate on your design, e GOV.UK, teste moderado | Separar primeira escolha, recuperação e apresentação. Manter o diagnóstico aberto a evidências contrárias. |

## Capítulo 13 · Geometria aplicada ao design

[Fontes consultadas](../referencias/fontes.csv) em 27 de dezembro de 2026. O guia de áudio do Farol da Enseada é fictício. As dimensões e os deslocamentos do estudo são autorais.

| Subtema | Base consultada | Aplicação e limite |
|---|---|---|
| Proporções e formas | SwiftUI, Fitting images into available space, e SVG 2 | Calcular a escala da ilustração e conferir o conteúdo que o recorte remove. |
| Simetria e assimetria | Apple HIG, Layout e Icons | Separar o eixo de cada forma da organização do conjunto. |
| Equilíbrio | MathWorld, Triangle Centroid e Circle, e HIG Icons | Comparar áreas e centroides. A percepção precisa de verificação visual. |
| Alinhamento matemático e óptico | HIG Icons e SF Symbols, WWDC21 10097 | Comparar o botão de reprodução, a pausa e a relação com maiúsculas. Evitar estender o deslocamento do desenho a todo símbolo. |
| Unidades e medições | HIG Images e Buttons, CSS Values 4 e WCAG 2.2 | Distinguir unidade de desenho, ponto da plataforma, pixel de imagem e pixel CSS. |
| Estados e acesso | HIG VoiceOver e Typography, ARIA APG e WCAG 2.2 | Manter o controle no lugar ao alternar ações e conferir ampliação, foco e nome. O laboratório não reproduz áudio. |

## Capítulo 14 · Curvas, arredondamentos e concentricidade

Fontes conferidas em 25 e 26 de dezembro de 2026. O [registro](../referencias/fontes.csv) identifica seções, plataformas e datas por fonte. A revisão do capítulo é independente da verificação documental.

| Subtema | Referência e limite | Estado |
|---|---|---|
| Raios interno e externo | SwiftUI, `Edge.Corner.Style.concentric`. As medidas dos exemplos são didáticas. | Verificado |
| Curvas circulares e contínuas | SwiftUI, `RoundedCornerStyle`. A API distingue os estilos sem especificar a equação do perfil contínuo. | Verificado |
| Superelipses | MathWorld, Superellipse, equações 1 a 3. Modelo matemático para comparar perfis. | Verificado |
| Cápsulas | WWDC25, sessão 356, e SwiftUI, `Capsule`. Considerar a menor dimensão. | Verificado |
| Espaçamento | W3C, CSS Backgrounds and Borders 3, seções 4.2 e 4.5. A borda de uma caixa e um componente filho são casos distintos. | Verificado |
| Dérive | Apple HIG, Layout. Preservar leitura com texto ampliado. O editor é um estudo autoral. A validação em aplicativo nativo segue pendente. | Diretriz verificada |

## Capítulo 15 · Layout e espaçamentos

[Fontes verificadas](../referencias/fontes.csv) em 27 de dezembro de 2026. A agenda do Jardim de Vidro é um exemplo autoral. As dimensões do exercício servem para reproduzir a comparação na web.

| Subtema | Base consultada | Aplicação e limite |
|---|---|---|
| Grades, margens e preenchimento | HIG Layout e Collections, CSS Grid 2, Box Model e Box Sizing | Medir uma coluna, calcular o espaço para o rótulo e justificar o ponto de mudança da grade. |
| Densidade e alinhamento | HIG Layout e Buttons, Carbon 2x Grid e Spacing | Comparar a distribuição de intervalos e a escala de um sistema de referência sem transferir regras entre plataformas. |
| Área segura | HIG Layout e SwiftUI, safeAreaInset na borda inferior | Separar a margem do projeto, a proteção do sistema e a altura da ação. A faixa do laboratório é simulada. |
| Rolagem e bordas | HIG Scroll views, WWDC25 219, WCAG 2.2 sobre foco e sequência | Conferir o último item e distinguir espaço para rolar de separação visual. O exemplo web não implementa Liquid Glass. |
| Orientação e ampliação | HIG Typography e Layout, CSS Values 4 e WCAG 2.2 | Reorganizar horários com a largura disponível, testar texto a 200% e manter a escolha ao mudar de formato. |

## Capítulo 16 · Tipografia da Apple

[Fontes verificadas](../referencias/fontes.csv) em 28 de dezembro de 2026. A tarefa é distinguir os portões de duas estufas no Jardim de Vidro. Os desenhos usam as famílias editoriais do volume. As medidas nativas citadas são das tabelas da Apple para iOS e iPadOS.

| Subtema | Base consultada | Aplicação e limite |
|---|---|---|
| San Francisco e New York | HIG Typography, Fonts for Apple platforms, SwiftUI Font | Comparar o papel de um título e o de uma instrução. A amostra serifada do livro usa Latin Modern. |
| Peso, escala e entrelinha | HIG Specifications, UIFont, Material 3 em Compose | Separar hierarquia e tamanho. Comparar funções e unidades sem converter pontos diretamente em sp. |
| Tamanho óptico e legibilidade | WWDC20 10175 e CSS Fonts 4 | Distinguir alteração do desenho, ajuste de pares e espaçamento do trecho. O esquema do ponto do i é autoral. |
| Dynamic Type | WWDC24 10074, SwiftUI, UIKit e HIG | Calcular variações por estilo, reorganizar texto e conferir cortes. Os exemplos nativos exigem validação no Xcode. |
| Licenças e alternativas | Apple Fonts, projeto Inter, SIL OFL 1.1 e APIs de escala | Distinguir consulta ao sistema de inclusão de arquivo com licença própria. Nenhuma fonte da Apple é distribuída. |
| Leitura na web | WCAG 2.2, critérios 1.4.4, 1.4.10 e 1.4.12 | Ampliar, reorganizar e alterar espaçamentos sem perder o nome do portão ou a ação de confirmar. |

## Capítulo 17 · Cores e contraste

[Fontes verificadas](../referencias/fontes.csv) em 28 de dezembro de 2026. A tarefa é distinguir qual visita ainda tem vaga e qual foi escolhida. Os valores do Dérive são pares didáticos em sRGB. As orientações da Apple e os critérios de conformidade da web têm escopos distintos.

| Subtema | Base consultada | Aplicação e limite |
|---|---|---|
| Modelos e espaços | CSS Color 4 e HIG Color | Comparar matizes com a mesma luminosidade HSL e localizar as primárias de sRGB e Display P3 em coordenadas xy. A impressão mostra a geometria. |
| Cores de sistema | HIG Color e Dark Mode, UIKit e SwiftUI | Escolher cores por função, separar destaque de estado e verificar a resolução em cada ambiente. |
| Estados e contraste | HIG Accessibility, WCAG 2.2 e WWDC25 224 | Distinguir lotação, foco e escolha, calcular a razão sem arredondar o limite e testar a pista necessária contra o entorno. |
| Paleta própria | Xcode, Accessibility Inspector, SwiftUI e HIG | Definir quatro pares por aparência e contraste, manter texto e forma e planejar os testes no aparelho. |
| Comparação entre sistemas | UIKit, Material 3 em Compose e Carbon | Mapear o papel do texto sobre a mesma superfície sem tratar os valores como intercambiáveis. |
| Fundos variáveis | HIG Materials e Color, Compositing and Blending 1 | Calcular uma sobreposição plana e distinguir esse modelo da adaptação do Liquid Glass. |

## Capítulo 18 · Iconografia e SF Symbols

[Fontes verificadas](../referencias/fontes.csv) em 28 de dezembro de 2026. A pessoa consulta a agenda da estufa e prepara um mapa para uso offline. A apostila e o laboratório usam desenhos originais. O leitor consulta os glifos de sistema no aplicativo SF Symbols.

| Subtema | Base consultada | Aplicação e limite |
|---|---|---|
| Significado e desenho | HIG Icons, Buttons e Right to left | Separar o lugar da ação, ajustar a silhueta e distinguir navegação de direção física. |
| Peso, escala e alinhamento | HIG SF Symbols e Accessibility, UIKit e WCAG 2.2 | Comparar símbolo, texto e área acionável. As medidas do laboratório são ensaios em pixels CSS. |
| Variantes e renderização | SwiftUI SymbolVariants, UIKit e Material Symbols | Comparar preenchimento e modos de cor sem presumir equivalência entre eixos e escalas. |
| Variabilidade e animação | WWDC23 10197, WWDC25 337, ProgressView e técnica C39 | Separar valor, evento e duração. A sequência do mapa é uma simulação controlada, com alternativa estática. |
| Personalização e direitos | Creating custom SF Symbols, HIG SF Symbols e App icons | Conferir os caminhos, as guias e as restrições do símbolo antes da exportação. Os diagramas não são modelos de importação. |
| Disponibilidade e resposta | UIImage, SwiftUI Label, HIG Feedback, APG e WCAG 4.1.3 | Preservar o nome da ação sem a imagem e o progresso após uma interrupção. Validar no sistema de destino. |

## Capítulo 19 · Identidade visual e recursos gráficos

Fontes consultadas em 28 de dezembro de 2026. Consulte as entradas 19 no [registro de fontes](../referencias/fontes.csv). Os exemplos são estudos de reconhecimento com dados fictícios. Os ícones candidatos não estabelecem a marca do produto.

| Tema | Fonte ou comparação | Como verificar |
|---|---|---|
| Identidade e função | HIG Branding, App icons, SF Symbols e WWDC26 · 250 | Separar aplicativo, estabelecimento e consulta de horários. Usar formas originais. |
| Reconhecimento | McDougall e colaboradores, Isherwood e colaboradores e GOV.UK | Separar compreensão inicial, busca após exposição e preferência. Manter vizinhos e posição na primeira comparação. |
| Desenho e produção | WWDC25 · 220 e 361, Apple Design Resources, Icon Composer e Xcode | Importar desenhos com prancheta comum. Conferir ordem, transparência, luz, máscara, aparências e integração nativa. |
| Plataformas | HIG App icons e Android Developers · Adaptive icons | Comparar a mesma silhueta. Conferir o recorte no destino sem transpor medidas entre sistemas. |
| Imagens e escala | HIG Images, SVG 2, SwiftUI e W3C WAI | Medir amostras por dimensão, avaliar o recorte e preservar a informação sem imagem. |
| Movimento | Icon Composer e W3C C39 | Variar o reflexo sem deslocar os contornos. Comparar com a alternativa estática. A simulação não mede o material nativo. |

## Capítulo 20 · Light Mode e Dark Mode

Fontes consultadas em 28 de dezembro de 2026. Veja os registros do capítulo 20 em [fontes.csv](../referencias/fontes.csv). A paleta, o modelo de interpolação e a troca de horário são exemplos didáticos do Dérive.

| Tema | Fonte ou comparação | Como verificar |
|---|---|---|
| Preferências e estado | Apple HIG · Dark Mode, Color, Accessibility e Sheets | Alternar a aparência com uma edição aberta, preservar os horários e separar cancelar de salvar. |
| Hierarquia | UIKit · UI element colors, Supporting Dark Mode e WWDC19 · 808 | Comparar as camadas de uma lista agrupada com a apresentação de uma folha por cima dela. |
| Materiais e imagem | Apple HIG · Materials e Dark Mode, WWDC25 · 219 | Preservar a leitura sobre o mapa. Distinguir a variante de um desenho da mudança na informação que ele comunica. |
| Implementação | SwiftUI · colorScheme e colorSchemeContrast, Android Developers · dark theme e configuração | Conferir a aparência efetiva, o contraste e a preservação da escolha durante uma mudança de configuração. |
| Avaliação | WCAG 2.2 · 1.4.1, 1.4.3, 1.4.11, 2.4.7 e 4.1.3 | Medir os pares efetivos e inspecionar os quadros intermediários. Conferir o foco e os avisos sem a cor de destaque. |
| Laboratório web | CSS Color Adjustment, Media Queries e técnica C39 | Combinar aparência, contraste e transparência. Preservar o uso sem movimento, com paleta forçada e sem JavaScript por meio da atividade impressa. |

## Capítulo 21 · Componentes de conteúdo

Fontes consultadas em 29 de dezembro de 2026 e registradas em [fontes.csv](../referencias/fontes.csv). A oficina amplia o conjunto de duas sessões do capítulo 12 para quatro. As turmas, estampas, medidas e contagens são fictícias.

| Tema | Fonte ou comparação | Como verificar |
|---|---|---|
| Linhas e seções | Apple HIG · Lists and tables, Labels e Typography. SwiftUI · List, Section e listRowSeparator | Reagrupar os mesmos registros. Confirmar se cada linha conserva a hora e a sala fora da seção. |
| Cartão e tabela | Material Design em Compose, GOV.UK, W3C WAI e SwiftUI · Table | Comparar uma unidade autônoma com uma coluna de valores. Conferir o que sobra quando só aparece a primeira coluna. |
| Grade e galeria | Apple HIG · Collections. SwiftUI · Grid. WAI · Imagens | Reconhecer o motivo do azulejo e localizar o horário com a imagem ausente. Avaliar custo antes de adotar criação sob demanda. |
| Rolagem e retorno | Apple HIG · Scroll views e Motion. SwiftUI · ScrollView, ScrollViewReader, ForEach e WWDC21 · 10022 | Reencontrar a sessão por identidade após reordenar. Repetir sem deslocamento animado e sem cobrir o foco. |
| Acessibilidade web | WCAG 2.2 · 1.3.1, 1.3.2, 1.4.4, 1.4.10, 2.4.3 e 2.4.11 | Conferir estrutura, leitura, texto ampliado, largura estreita e foco visível. |
| Avaliação | GOV.UK Service Manual · teste moderado | Separar a escolha compatível com uma pista da identificação exata com duas. Anotar ajuda, erro e recuperação. |

## Capítulo 22 · Componentes de ação e controle

Consulta em 29 de dezembro de 2026. As [fontes](../referencias/fontes.csv) separam orientações de plataforma, referências para a web e método de pesquisa. No Dérive, editar o cartão de encontro não muda o ingresso K82. Dados, intervalos, contagens e transições são exemplos de estudo.

| Decisão | Referências | Como verificar |
|---|---|---|
| Executar ou escolher | Apple HIG · Buttons, Selection and input e Segmented controls. SwiftUI · Button, Picker e SegmentedPickerStyle. GOV.UK · Radios | Diferenciar a consulta do ingresso, a seleção de Sala e a gravação do cartão. |
| Exibir e ajustar | Apple HIG e SwiftUI · Toggles, Pickers, Sliders e Steppers. MDN · range | Ocultar e exibir a estampa sem perder o tamanho. Alterar uma quantidade sem arrastar. Conferir os extremos da escala. |
| Alcançar e entender | Apple HIG · Accessibility. WCAG 2.2 · 2.1.1, 2.4.7, 2.5.2, 2.5.7, 2.5.8 e 4.1.2. WAI APG · Slider | Separar alvo, foco e seleção. Conferir nome, valor, teclas, toque e cancelamento do ponteiro. |
| Conservar o cartão | Apple HIG · Feedback e Motion. SwiftUI · State, Binding e accessibilityReduceMotion. WCAG 2.2 · 4.1.3 | Voltar ao cartão salvo, simular falha e tentar de novo. Interromper a demonstração e ler os estados sem deslocamento. |
| Avaliar o rótulo de saída | GOV.UK · teste moderado | Comparar Voltar e Cancelar. Registrar a primeira ação e o que a pessoa prevê antes de mostrar o resultado. |

## Capítulo 23 · Navegação e arquitetura da informação

Consulta em 29 de dezembro de 2026. As [fontes](../referencias/fontes.csv) orientam o estudo da navegação. Os relatos, a classificação de seis cartões, os percursos e as contagens do Dérive são fictícios.

| Decisão | Referências | Como verificar |
|---|---|---|
| Descobrir grupos e escolher termos | NN/g · Taxonomy 101, Card Sorting e Card Sorting vs. Tree Testing | Extrair seis itens de três relatos, agrupá-los e só então nomear os conjuntos. |
| Testar a árvore | NN/g · Tree Testing e Interpreting the Results. GOV.UK · teste moderado | Variar apenas o nome da segunda seção. Distinguir primeira escolha, retornos, destino, ajuda e interrupção. |
| Separar destino e comando | Apple HIG · Tab bars, Toolbars e Sidebars. SwiftUI · NavigationSplitView | Distinguir troca de seção, retorno e ação. Manter K82 ao reduzir a largura. |
| Procurar e revelar | Apple HIG · Searching, Search fields e Disclosure controls. NN/g · Progressive Disclosure. WAI APG · Disclosure | Retirar o filtro que esconde K82 e conferir o que continua legível com os detalhes fechados. |
| Voltar ao contexto | SwiftUI · NavigationStack, Understanding the navigation stack e Bringing robust navigation structure to your SwiftUI app. WWDC22 · 10054 | Prever a pilha depois de abrir o ingresso por um resultado e comparar com um link direto. |
| Orientar com e sem movimento | Apple HIG · Accessibility e Motion. WCAG 2.2 · 1.4.10, 2.1.1, 2.3.3, 2.4.3, 2.4.7, 2.5.7 e 3.2.3 | Seguir o foco pelo teclado, formar grupos sem arrastar e ler os quadros com movimento reduzido. |

## Capítulo 24 · Formulários e entrada de dados

Consulta em 29 de dezembro de 2026. As [fontes](../referencias/fontes.csv) distinguem orientação Apple, recursos nativos, práticas web e avaliação. O limite de dez minutos, os campos, os exemplos e as contagens pertencem ao cenário fictício do Dérive.

| Decisão | Referências | Como verificar |
|---|---|---|
| Definir o formulário | Apple HIG · Entering data e Text fields. SwiftUI · Form e TextField. WAI · Grouping Controls e Labeling Controls. WCAG · 3.3.2 e 3.3.7 | Separar o encontro do ingresso, agrupar dia e hora e confirmar o que já vem preenchido. |
| Escolher a entrada | Apple HIG · Virtual keyboards. SwiftUI · keyboardType e textContentType. MDN · inputmode e autocomplete. WCAG · 1.3.5. USWDS · Input mask | Distinguir propósito, teclado e formato. Colar 1450 e 14:50 e editar no meio. |
| Comparar horários | Apple HIG · Pickers. SwiftUI · DatePicker. Foundation · DateComponents. MDN · time. WAI · Validating Input | Mudar apenas o dia e testar um minuto antes, no limite e um minuto depois. |
| Explicar e corrigir | GOV.UK · Error message e Error summary. WAI · User Notification. WCAG · 1.4.1, 3.3.1 e 3.3.3 | Comparar mensagem local com resumo vinculado. Preservar os campos corretos e repetir a tentativa. |
| Orientar o retorno | Apple HIG · Feedback e Motion. SwiftUI · FocusState. WCAG · 2.4.3, 2.4.11, 2.3.3 e 4.1.3 | Alcançar Hora pelo teclado, ler o erro e acompanhar a mudança de foco com ou sem movimento. |
| Medir a correção | GOV.UK Service Manual · teste moderado | Separar o primeiro acerto sem ajuda do salvamento permitido e identificar retornos, ajuda ou interrupção. |

## Capítulo 25 · Apresentação de interfaces

Consulta em 29 de dezembro de 2026. O registro de [fontes](../referencias/fontes.csv) separa as HIG, as APIs da Apple e a implementação web. Os limiares do gesto, os rótulos e os resultados de UX são exemplos fictícios do Dérive.

| Decisão | Referências | Como verificar |
|---|---|---|
| Escolher a apresentação | HIG · Sheets e Modality. SwiftUI · sheet e fullScreenCover | Retomar o encontro depois de editar uma nota e comparar com um fluxo de várias etapas. |
| Estabelecer alturas | WWDC21 · Customize and resize sheets in UIKit. SwiftUI · PresentationDetent e presentationDetents | Alternar duas alturas, rolar texto e verificar o caso de altura compacta. |
| Oferecer ações no contexto | HIG · Popovers, Context menus, Action sheets e Alerts. SwiftUI · presentationCompactAdaptation e confirmationDialog | Localizar a âncora, adaptar o conteúdo e distinguir uma ação intencional de um problema. |
| Proteger a edição | SwiftUI · interactiveDismissDisabled e dismiss. UIKit · presentationControllerDidAttemptToDismiss | Tentar sair com e sem alteração, continuar, descartar e salvar. Explicar a diferença entre bloquear e confirmar. |
| Permitir desistência | MDN · setPointerCapture e pointercancel. WCAG · 2.5.2 e 2.5.7 | Ultrapassar o limiar e voltar antes de soltar. Repetir o percurso com botões. |
| Retomar o foco | ARIA APG · Dialog. MDN · showModal e cancel. WCAG · 2.4.3 e 2.4.11. HIG · Motion. WCAG · 2.3.3 | Voltar ao campo ou à agenda com teclado, texto ampliado e movimento reduzido. |
| Avaliar o rótulo | GOV.UK · teste moderado | Separar a retomada pelo botão do retorno por Escape e da conclusão orientada. |

## Capítulo 26 · Padrões de experiência

Consulta em 29 de dezembro de 2026. As [fontes](../referencias/fontes.csv) distinguem as recomendações da Apple, os recursos nativos, as práticas web e os métodos de UX. O atendimento, os horários, as regras de conferência e os dados do ensaio são fictícios.

| Decisão | Referências | Como verificar |
|---|---|---|
| Começar ou retomar | HIG · Launching, Onboarding, Managing accounts e Settings | Abrir o dia da oficina sem cadastro obrigatório e retomar a tarefa depois da orientação. |
| Dividir ou guardar | HIG · Collaboration and sharing, Activity views, Privacy e File management. SwiftUI · FileDocument, ShareLink e Toggle | Conferir o conteúdo de uma cópia, distinguir convite e arquivo e verificar o que permanece no aparelho. |
| Ajudar e avisar | HIG · Offering help, Writing, Feedback, Notifications e Ratings and reviews. UserNotifications · autorização, agendamento e cancelamento. StoreKit · RequestReviewAction | Dispensar o aviso, simular recusa do sistema e localizar ajuda sem interromper a entrada com uma avaliação. |
| Escolher incentivos | Center for Self-Determination Theory · teoria e necessidades psicológicas básicas | Comparar uma conquista ligada à tarefa com pressão para ativar avisos. |
| Desenhar o serviço | Nielsen Norman Group · Journey Mapping 101 e Service Blueprints. GOV.UK · Creating an experience map | Acompanhar a viagem no tempo e relacionar cada contato com a operação de bastidores. |
| Verificar a retomada | HIG · Motion. WCAG · 2.3.3, 2.4.3, 3.2.6 e 4.1.3. GOV.UK · teste moderado | Comparar um rótulo, separar apresentação de autorização e distinguir primeira escolha, recuperação e ajuda. |

## Capítulo 27 · Estados, feedback e tratamento de erros

Consulta em 29 de dezembro de 2026. As [fontes](../referencias/fontes.csv) distinguem orientações da Apple, APIs, técnicas web e método de pesquisa. Os tamanhos, horários, estados do Dérive e contagens são exemplos didáticos fictícios.

| Decisão | Referências | Como verificar |
|---|---|---|
| Representar a espera | HIG · Loading e Progress indicators. SwiftUI · ContentUnavailableView e ProgressView. MDN · progress | Comparar consulta em andamento, lista vazia, filtro sem resultados e erro. Calcular a fração recebida quando o total é conhecido. |
| Confirmar uma cópia | HIG · Feedback e File management. Foundation · URLSessionDownloadTask, waitsForConnectivity e atomic. MDN · Navigator.onLine | Separar transferência, gravação e leitura. Testar falta da rede, resposta tardia e verificação local depois de uma interrupção. |
| Escolher como voltar | HIG · Alerts, Undo and redo e Writing. Foundation · UndoManager | Decidir entre tentar de novo, conferir, cancelar e desfazer uma mudança local. Testar a perda do caminho de refazer após nova edição. |
| Comunicar o resultado | HIG · Accessibility, Playing audio, Playing haptics e Motion. SwiftUI · SensoryFeedback. WCAG · 1.3.3, 1.4.1, 2.3.3, 2.4.3 e 4.1.3. APG · Alert Pattern | Tirar som, vibração, cor e trajetória. Observar o que continua identificável pelo texto e o que tem de ser anunciado sem desviar o foco. |
| Medir a recuperação | GOV.UK · teste moderado | Variar só o rótulo. Separar conferência inicial, retomada, orientação e encerramento sem prova de leitura. |

## Capítulo 28 · Gestos e métodos de interação

Consulta em 29 de dezembro de 2026. As [fontes](../referencias/fontes.csv) distinguem recomendações da Apple, APIs, acessibilidade web e método de UX. O percurso de 120 px CSS, o limiar de 60 px CSS, os atalhos e os resultados são escolhas didáticas do Dérive.

| Decisão | Referências | Como verificar |
|---|---|---|
| Tornar o gesto opcional | HIG · Gestures, Buttons, Feedback e Accessibility. WCAG · 2.5.1, 2.5.2 e 2.5.7 | Revelar e recolher a sala por botão, cruzar o limiar e recuar antes de soltar. |
| Separar prévia e confirmação | HIG · Motion. SwiftUI · DragGesture, translation, GestureState e DisclosureGroup. MDN · setPointerCapture, pointercancel e touch-action. WCAG · 2.3.3 | Comparar soltura, cancelamento e movimento reduzido. Preservar a rolagem fora da alça. |
| Mover um item | HIG · Drag and drop. SwiftUI · draggable | Distinguir área de destino e item de origem. Mudar a ordem dos atalhos com e sem arraste. |
| Preservar o acesso | HIG · Pointing devices, Keyboards, Focus and selection e VoiceOver. WCAG · 2.1.1, 2.4.3 e 2.5.3. APG · Disclosure | Testar sem passagem do cursor, acompanhar o foco e comparar texto visível, nome e estado. |
| Adaptar a entrada | HIG · Apple Pencil and Scribble, Eyes, Digital Crown e Action button. Suporte Apple · Controle por Voz e Apple Vision Pro. App Store Connect · Voice Control | Separar apontar e ativar. Identificar o que depende do modelo, dos ajustes e de uma prova em aparelho. |
| Observar a escolha | GOV.UK · teste moderado | Variar só o rótulo do botão. Separar a primeira ação, o uso da alça, a recuperação independente e a orientação. |

## Capítulo 29 · Animações e microinterações

Consulta em 30 de dezembro de 2026. As [fontes do capítulo](../referencias/fontes.csv) orientam a comparação do ingresso das 15h. O percurso de 112 unidades e a curva cúbica retomam o [estudo do ingresso](../laboratorio/estudo-movimento.html). Medidas, tempos e resultados de UX são exemplos didáticos.

| Decisão | Referências | Como verificar |
|---|---|---|
| Preservar o lugar da sessão | HIG · Motion e Tab bars. WWDC24 · Enhance your UI animations and transitions. SwiftUI · matchedTransitionSource e zoom | Manter o horário da oficina legível entre o roteiro e o detalhe. Voltar à mesma visita, data e posição. |
| Comparar contornos | SwiftUI · matchedGeometryEffect, Applying Liquid Glass to custom views e GlassEffectContainer | Isolar corte, zoom e transformação de forma. Conferir os cinco instantes e distinguir uma ilustração de um efeito nativo. |
| Explicar o ritmo | WWDC23 · Explore SwiftUI animation. MDN · requestAnimationFrame. SwiftUI · withAnimation | Comparar tempo decorrido e distância percorrida. Voltar a partir de uma posição parcial. |
| Confirmar uma ação | HIG · Gestures, Feedback, SF Symbols e Playing haptics. WWDC23 · Animate symbols in your app. SwiftUI · sensoryFeedback | Retirar uma animação concorrente. Conferir símbolo, estado persistente e alternativa sem resposta tátil. |
| Manter a tarefa acessível | HIG · Accessibility. Apple · Reduced Motion. SwiftUI · accessibilityReduceMotion. MDN · prefers-reduced-motion. WCAG 2.2 · 2.3.3, 2.4.3 e 4.1.3. APG · Dialog | Reduzir o movimento no meio da transição, confirmar o foco e testar o ingresso indisponível. |
| Medir a retomada | GOV.UK · teste moderado | Separar a primeira escolha da recuperação, ajuda e interrupção. Registrar qual sessão foi reconhecida. |

## Capítulo 30 · Física e matemática do Motion Design

Consulta em 30 de dezembro de 2026. As [fontes](../referencias/fontes.csv) separam a orientação da Apple das equações do laboratório. O ingresso conserva a escala do capítulo 29. Para a soltura, mede-se outra grandeza, o deslocamento da alça do capítulo 28. Os parâmetros, os limiares e os resultados de UX são didáticos.

| Decisão | Referências | Como verificar |
|---|---|---|
| Medir o movimento | OpenStax · University Physics 1, cap. 3. WWDC23 · Explore SwiftUI animation | Comparar posição e velocidade aos 240 ms. Dobrar a duração e medir a aceleração. |
| Ler a curva de tempo | University of Washington · Parametric Curves. W3C · CSS Easing. MDN · cubic-bezier e requestAnimationFrame. SwiftUI · timingCurve | Resolver a coordenada horizontal antes de calcular o avanço. Repetir a leitura com outra taxa de quadros. |
| Continuar um gesto | OpenStax · Calculus 3, seção 7.3. WWDC23 · Animate with springs | Variar a velocidade inicial e o amortecimento separadamente. Trocar o destino com a mola ainda em movimento. |
| Distinguir ritmo e repouso | SwiftUI · Animation.spring, Spring.init, value e velocity | Comparar amostras nativas em segundos com uma previsão matemática independente. Separar a duração perceptiva da condição de parada. |
| Preservar a tarefa | HIG · Motion. SwiftUI · accessibilityReduceMotion. MDN · prefers-reduced-motion. WCAG 2.2 · 2.3.3. GOV.UK · teste moderado | Reduzir o movimento durante a volta. Conferir o foco, a leitura da sala, a primeira resposta e as interrupções. |

## Capítulo 31 · Design de comportamentos dinâmicos

Consulta em 30 de dezembro de 2026. As [fontes registradas](../referencias/fontes.csv) distinguem os recursos das plataformas das escolhas do Dérive. O modelo da mola retoma a página 463. Os limites de rolagem e os grupos de pesquisa são fictícios.

| Decisão | Referências | Como verificar |
|---|---|---|
| Reconhecer a sessão certa | W3C · SCXML. WWDC21 · Demystify SwiftUI. SwiftUI · Managing user interface state e ScenePhase | Mudar a ordem da agenda. Interromper a abertura e cancelar a volta. Entregar uma conclusão antiga e verificar a contagem. |
| Expandir sem perder comandos | HIG · Scroll views e Toolbars. APG · Disclosure. SwiftUI · onScrollGeometryChange | Acionar com teclado. Deslocar o roteiro nas duas direções e verificar as duas fronteiras da barra. |
| Recuperar o ponto de leitura | SwiftUI · scrollPosition, FocusState e AccessibilityFocusState. MDN · getBoundingClientRect, scroll anchoring e focus. WCAG 2.2 · 2.4.3 e 2.4.11 | Inserir uma visita antes da seleção. Confirmar a margem da linha, o foco e a alternativa se a sessão sumir. |
| Mudar o alvo no meio | HIG · Motion. WWDC23 · Animate with springs. SwiftUI · spring e withAnimation. MDN · requestAnimationFrame | Ler posição e velocidade antes e depois das duas mudanças. Separar conclusão visual de decisão da pessoa. |
| Concluir sem movimento | SwiftUI · accessibilityReduceMotion. MDN · prefers-reduced-motion. WCAG 2.2 · 2.3.3. GOV.UK · teste moderado | Trocar a preferência durante uma transição. Comparar o alinhamento da sessão e a primeira visita escolhida na volta. |

## Capítulo 32 · UX Writing e comunicação

Consulta em 30 de dezembro de 2026. As [fontes](../referencias/fontes.csv) orientam a escrita e a localização. Os nomes, os estados da oficina e os resultados do teste são exemplos didáticos do Dérive.

| Decisão | Referências | Como verificar |
|---|---|---|
| Nomear ações do roteiro e do ingresso | HIG · Writing, Buttons e Alerts. WWDC22 · Writing for interfaces. WCAG 2.2 · 3.2.4 | Antecipar o que será removido e verificar o que continua disponível. |
| Explicar o resultado sem prometer o que falta conferir | HIG · Feedback. WWDC24 · Add personality to your app through UX writing. WCAG 2.2 · 4.1.3 | Variar rede e cópia separadamente. Pedir que a pessoa explique qual documento pode mostrar. |
| Corrigir uma entrada e nomear o comando | GOV.UK · Error message. WCAG 2.2 · 3.3.3 e 2.5.3 | Preservar o código digitado e comparar rótulo visível e nome acessível. |
| Traduzir uma frase e formatar o evento | Xcode · String Catalog e testes de localização. SwiftUI · Text e LocalizedStringKey. Foundation · Date.FormatStyle. MDN · Intl.DateTimeFormat e Intl.PluralRules | Variar a quantidade, o espaço e a região. Manter o instante e o fuso do evento. |
| Mudar a direção da leitura | HIG · Right to left. W3C Internationalization · estrutura e trechos bidirecionais | Conferir a seta e a ordem do identificador K82 em contexto da direita para a esquerda. |
| Medir compreensão | GOV.UK · Using moderated usability testing | Variar apenas o título do aviso e distinguir a previsão oral da primeira ação e da recuperação. |

## Capítulo 33 · Acessibilidade e inclusão

Consulta em 30 de dezembro de 2026. As [fontes](../referencias/fontes.csv) distinguem a orientação da Apple, os critérios para conteúdo web e os parâmetros didáticos do Dérive. Os percursos e resultados de uso são fictícios.

| Decisão | Referências | Como verificar |
|---|---|---|
| Reconhecer a sessão e recuperar o foco | HIG · VoiceOver. Manual do iPhone. SwiftUI · AccessibilityFocusState e accessibilityElement. APG · Dialog. MDN · dialog. WCAG 2.2 · 2.1.1, 2.4.3, 2.4.7, 2.4.11, 2.5.3 e 4.1.2 | Consultar a oficina das 15h, fechar e localizar a próxima visita. Separar foco do teclado e leitura assistiva. |
| Preservar texto e ações | HIG · Typography. SwiftUI · isAccessibilitySize. WCAG 2.2 · 1.4.4 e 1.4.10 | Em iOS variar Dynamic Type. Na web ampliar texto e reduzir a janela em verificações separadas. |
| Medir contraste, tamanho e espaçamento | HIG · Accessibility. W3C · luminância relativa. WCAG 2.2 · 1.4.1, 1.4.3, 1.4.11, 2.5.7 e 2.5.8 | Calcular a razão antes de arredondar. Comparar pontos e pixels CSS nos respectivos contextos. Tentar concluir sem arrastar. |
| Oferecer a mesma tarefa com menos efeitos | HIG · Motion e Materials. Preferências de movimento e transparência em SwiftUI e CSS. WCAG 2.2 · 2.3.3 e 4.1.3 | Variar uma preferência por vez. Conferir a sala, a leitura do código, a mensagem e o retorno. |
| Avaliar a experiência | Apple · Performing accessibility testing for your app. WAI · Involving Users. WCAG 2.2 | Separar execução automatizada, simulador, aparelho e observação com participantes. Distinguir primeira escolha, correção, ajuda e interrupção. |

## Capítulo 34 · Visualização de dados e informações

Consulta em 1º de janeiro de 2027. As [fontes](../referencias/fontes.csv) fundamentam a escolha de representações e a implementação. Os caminhos, as estimativas, o horário limite e os registros de uso do Dérive são fictícios.

| Decisão | Referências | Como verificar |
|---|---|---|
| Escolher a representação pela pergunta | HIG · Charting data e Charts. WWDC22 · Design an effective chart e Design app experiences with charts | Conferir valores, origem das barras, lacunas e continuidade ao alternar resumo, comparação e detalhe. |
| Consultar um valor exato | HIG · Lists and tables. WAI · Tables with Two Headers | Relacionar o valor a trajeto, cabeçalho, unidade e instante da estimativa. |
| Localizar uma visita | HIG · Maps e Pickers. Foundation · Date, TimeZone e Date.FormatStyle. MDN · Intl.DateTimeFormat | Reconstituir data, duração, caminho e portão na lista. Conferir se a troca de fuso preserva os intervalos. |
| Disponibilizar a mesma informação sem o gráfico | HIG · Accessibility. WAI · Complex Images. WCAG 2.2 · 1.4.1, 1.4.10, 1.4.11 e 4.1.3 | Ler o percurso sem cor, verificar a alternativa textual e alterar a saída sem perder a seleção. |
| Descrever marcas em Swift Charts | WWDC22 · Hello Swift Charts e Swift Charts: Raise the bar. Apple · Chart, BarMark, ChartContent e Chart view modifiers | Conferir os domínios. No aparelho, comparar os nomes e os minutos anunciados com a lista textual. |
