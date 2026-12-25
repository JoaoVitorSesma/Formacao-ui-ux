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

## Capítulo 14 · Pesquisa para a amostra

Em 25 de dezembro de 2026, conferimos as fontes da Apple abaixo. O [registro de fontes](../referencias/fontes.csv) contém os endereços e as seções. A verificação documental não equivale à aprovação do capítulo.

| Subtema | Evidência e alcance | Estado |
|---|---|---|
| Raios e recuo | SwiftUI, `Edge.Corner.Style.concentric`. A construção circular da amostra usa valores próprios. | Verificado |
| Canto circular e contínuo | SwiftUI, `RoundedCornerStyle`. A documentação distingue os estilos. A comparação visual das curvaturas fica para o piloto. | Verificado |
| Cápsulas e raio fixo | WWDC25, sessão 356, Design Language. A figura compara controles horizontais no mesmo estado. | Verificado |
| Superelipses | Selecionar referência matemática e demonstrar o limite da aproximação. | A verificar |
| Aplicação no Dérive | A atividade cap14-q01 usa um desenho fictício. A aplicação em protótipo e os testes de texto ampliado permanecem pendentes. | A verificar |
