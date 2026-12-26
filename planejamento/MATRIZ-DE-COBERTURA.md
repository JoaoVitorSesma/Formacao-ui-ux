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
