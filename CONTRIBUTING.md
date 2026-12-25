# Como contribuir

Para indicar um problema, abra uma [issue](https://github.com/JoaoVitorSesma/Formacao-ui-ux/issues/new/choose). Informe o capítulo ou arquivo, explique o que encontrou e indique a fonte ou o comportamento esperado. Sugestões de exemplos e dúvidas de leitura também são bem-vindas.

## Propor uma alteração

1. Consulte o [estado da formação](planejamento/STATUS.md) e verifique se já existe uma discussão sobre o tema. Para uma mudança grande, vale discutir a proposta antes de desenvolvê-la.
2. Se você é colaborador externo, faça um fork. Crie uma branch a partir da `main` atual e siga o [fluxo de commits](planejamento/FLUXO-GIT.md).
3. Escreva em português e cite fontes primárias. Indique a versão da plataforma quando a orientação depender dela. Use dados fictícios nas figuras e demonstrações.
4. Execute `python3 scripts/validar.py` na raiz com Python 3.10 ou mais recente. No Windows, também é possível usar `py -3 scripts/validar.py`. Ao mudar o Volume I, siga as [instruções de compilação](volume-1/README.md) e confira as páginas afetadas.
5. Abra um PR para `main`. Inclua evidências do resultado e informe o que ficou sem testar. Novas correções podem ser enviadas à mesma branch. O mantenedor revisa e integra a entrega.

## Direitos e privacidade

Ao contribuir, envie apenas material que você pode disponibilizar sob as [licenças pertinentes](LICENSE). Registre créditos e permissões em [referencias](referencias/). Não publique credenciais, dados de viagens reais, documentos pessoais ou arquivos de terceiros sem permissão, inclusive em issues e capturas de tela.
