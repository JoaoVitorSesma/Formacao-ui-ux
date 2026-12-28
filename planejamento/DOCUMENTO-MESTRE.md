# Documento Mestre — Formação em UI/UX Design

- **Marco em preparação** — v0.4.0, fundamentos dos capítulos 1 a 12
- **Produção** — acompanhe o [estado atual](STATUS.md).
- **Título provisório** — Design de Interfaces e Experiências Digitais.
- **Subtítulo** — Da filosofia de design da Apple ao desenvolvimento de experiências digitais avançadas.

## 1. Objetivo e direcionamento
Formação independente, didática, visual e progressiva, desde os fundamentos até a prática profissional. Ensinar a conceber, justificar, implementar e avaliar interfaces com identidade autoral. A Apple é a referência predominante. Estudar todas as áreas relevantes das HIG usando uma matriz de cobertura; catalogar temas especializados em apêndices sem prometer reprodução integral de toda a documentação ou de todas as APIs. Fundamentos universais e outras linguagens de design ampliam a compreensão e o repertório. Distribuição editorial de referência: 70% Apple, 20% fundamentos universais, 10% comparações e tendências; proporção flexível e transversal, não uma contagem rígida de páginas.

A apostila usa o Dérive como laboratório aplicado a viagens, calendários, eventos, navegação, mapas, modos claro/escuro e experiências digitais. O conhecimento deve ser transferível a outros projetos. Preservar a identidade própria do Dérive; usar exemplos fictícios, sem dados pessoais nem cópia visual indistinguível de software proprietário.

## 2. Currículo
60 capítulos, 12 módulos e 3 níveis. Ver SUMARIO.md, fonte normativa para títulos, organização e subtópicos; capitulos.csv é o controle de produção.

| Nível | Capítulos | Objetivo |
|---|---:|---|
| I — Fundamentos | 1–12 | Entender e justificar decisões |
| II — Construção de interfaces | 13–35 | Criar interfaces Apple coerentes e dinâmicas |
| III — Prática profissional | 36–60 | Dominar materiais, design criativo, IA, sistemas e testes |

O nível III inclui sete capítulos de Liquid Glass (36–42), cinco de Creative Web Design (43–47) e quatro dedicados à IA (48–51). A revisão de UI gerada por IA é transversal. O projeto final ocupa o capítulo 60.

## 3. Entregas
- Volume I: apostila teórica, 60 capítulos, exemplos e diagramas. A estimativa de 350–500 páginas será revista após o piloto.
- Volume II: manual visual de consulta e revisão.
- Volume III: atividades conceituais, práticas e comparativas, avaliações e gabaritos comentados separados.
- Volume IV: documentação do Design System do Dérive e histórico das decisões.
- Laboratório digital: site responsivo, navegável por capítulo, com exemplos interativos e código associado. O PDF deve continuar didático sem conexão. Links/QR Codes somente depois de validar endereços. A implantação do site exige decisão própria, separada da publicação dos fontes no repositório público.
- Fontes editáveis: LaTeX e código, imagens originais e recursos com permissões verificadas.
- Dedicação: a estimativa inicial de 140–170 horas será revista após o piloto.

## 4. Padrão editorial
Português, termos técnicos originais em inglês na primeira ocorrência. PDF A4 vertical, composição autoral, predominantemente clara, margens e escala tipográfica consistentes, fundos escuros em exemplos pertinentes. Evitar textos de preenchimento, redundâncias, enfeites e estética de template. Capa inspirada em geometria e materiais sem reproduzir identidade proprietária. Validar os créditos da capa e o título na etapa de identidade editorial. Não inserir logotipo Apple ou alegação de curso oficial.
Cada capítulo deve ter objetivos, pré-requisitos, explicações fundamentais, técnicas e avançadas, ciência quando pertinente, diretrizes Apple, anatomia visual, comparação, exemplos bons e problemáticos, aplicação e implementação técnica quando útil, acessibilidade, desafio do Dérive, exercícios, resumo e fontes. Seções opcionais avançadas não podem impedir a progressão. Produzir figuras úteis, numeradas e com legendas precisas; gráficos e medidas com unidades. Comparações lado a lado devem manter funcionalidade, conteúdo e condições comparáveis. Usar ilustrações originais e referências devidamente autorizadas/atribuídas.
Distinguir sempre: diretriz oficial, fundamento geral, análise comparativa e decisão do projeto; não transformar sugestões em regras oficiais. Registrar versão de sistema, SDK, navegador e ferramenta quando relevante. Evitar alegações de cobertura ou certificação que ainda não tenham sido comprovadas.

## 5. Movimento e experiências criativas
Estudar matemática, física e comportamento de animações: curvas, molas, estados, transições interrompíveis, microinterações, gestos, feedback e desempenho. Liquid Glass: camadas funcionais e de conteúdo, variantes, óptica conceitual, geometria, fusão e implementação nativa; aproximações Web explicitamente diferenciadas. Não atribuir algoritmos proprietários ou valores não documentados à Apple.
Estudar scroll, hover, efeitos cinematográficos, tipografia cinética, WebGL/WebGPU, shaders e direção de arte de websites premium. Separar objetivos de uma página promocional e de uma tela operacional. Manter controle, legibilidade, rapidez, toque/teclado e redução de movimento. Cada efeito recebe nome, explicação, demonstração, parâmetros, código, alternativas acessíveis e análise de desempenho, quando aplicável.

## 6. IA assistida e prevenção de AI Slop
Objetivo central: usar IA para produzir designs intencionais, alinhados às boas referências e ao sistema visual próprio. Investigar homogeneização, padrões recorrentes, templates, copy genérica e falhas funcionais; nenhum padrão isolado prova autoria por IA.
Experimentos com o mesmo briefing, conteúdo, tarefas e condições de teste: geração genérica; com referências; com HIG; com tokens; com Design System; revisão iterativa. Comparar ferramentas/modelos disponíveis com identificação da versão, prompt, contexto, data, screenshot, resultado funcional e critérios. Não inventar resultados nem alegar testes não executados. Modelos podem variar entre rodadas. Ensinar a construir briefing, moodboard, regras, instruções positivas/negativas, critérios de aceitação e arquivos AGENTS.md / DESIGN.md / TOKENS.md / COMPONENTS.md / MOTION.md / ACCESSIBILITY.md / DESIGN_REVIEW.md. Os arquivos destinados ao produto Dérive serão desenvolvidos no Volume IV. Revisar screenshots e comportamento real, não apenas as descrições geradas.

## 7. Projeto integrador
- Etapa I (após cap. 12): diagnóstico, usuários, necessidades, requisitos e fluxos.
- Etapa II (após cap. 35): geometria, layouts, componentes, adaptação, contraste e interações.
- Etapa III (cap. 60): Design System, tokens, materiais e animações, ferramentas de IA, validação e documentação.
Usar material do aplicativo apenas quando fornecido/autorizado. Manter dados pessoais, segredos e arquivos do app fora deste repositório. O protótipo deve ser original.

### Oficinas de pesquisa e movimento

A [auditoria curricular](AUDITORIA-CURRICULAR.md) organiza quatro oficinas dentro das três etapas. A primeira liga os registros da Etapa I ao teste de navegação. A segunda acompanha o serviço antes, durante e depois do uso do app. A terceira testa uma transição interrompida. A quarta recupera os dados das etapas anteriores para avaliar a solução. Consulte o [percurso por capítulo](PERCURSO-DERIVE.md).

O Volume I explica o raciocínio por meio de exemplos, quadros e diagramas. O Volume II retomará os critérios de capítulos aprovados. O Volume III oferecerá as tarefas e os gabaritos. O Volume IV registrará a hipótese, a alternativa, o risco e o resultado. O laboratório permite repetir a interação. O estudo precisa continuar compreensível em papel.

## 8. Produção por marcos
1. Documento Mestre e sumário (presente estrutura).
2. Levantamento bibliográfico e cobertura por subtema.
3. Projeto editorial, tipografia, modelos de figura e capa.
4. Capítulo piloto 14 — Curvas, arredondamentos e concentricidade (PDF, fonte, exercícios + demonstração se pertinente).
5. Revisão e aprovação do padrão pelo mantenedor.
6. Produzir por módulos, revisando cada capítulo e preservando histórico.
7. Manual de referência, exercícios e gabaritos, laboratório e Design System (preparados em paralelo quando conveniente).
8. Auditoria final e versão 1.0.

## 9. Critérios de conclusão
Ver templates/REVISAO.md. Não marcar capítulos como completos sem conteúdo, fontes, revisão visual e validação proporcional ao escopo. Testar código e interfaces em contextos relevantes, registrar limitações e pendências. Atualizar referências, histórico e controle de produção em cada entrega.

## 10. Apêndices
A. Glossário bilíngue; B. Atlas de componentes Apple; C. Geometria, tipografia e cores; D. Atlas comparativo; E. Contextos/tecnologias específicas (HealthKit, HomeKit, Game Center, AR, NFC, multimídia, design de jogos e outras HIG); F. Acessibilidade; G. Auditoria HIG; H. Bibliografia; I. Histórico; J. Checklist de prevenção de AI Slop e instruções de IA.
