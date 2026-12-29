"""Confere os cartões, o teste de árvore e a retomada da busca no laboratório 23."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/23-navegacao.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 920}, has_touch=toque,
                             color_scheme="dark" if largura == 390 else "light",
                             reduced_motion="reduce" if toque else "no-preference",
                             locale="pt-BR", offline=True)
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    item, tecla = pagina.locator, pagina.keyboard.press
    if largura == 320:
        pagina.evaluate("document.documentElement.style.fontSize = '200%'")

    def acionar(alvo):
        controle = item(alvo) if isinstance(alvo, str) else alvo
        if toque:
            controle.tap()
        else:
            controle.focus()
            tecla("Space" if controle.evaluate("el => el.tagName === 'INPUT'") else "Enter")

    def cabe():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        falhas = item("button:visible, select:visible, label:visible, summary:visible").evaluate_all("""
            els => els.filter(el => el.scrollWidth > el.clientWidth + 1 || el.offsetHeight < 48)
                .map(el => [el.id, el.scrollWidth, el.clientWidth, el.offsetHeight])
        """)
        assert not falhas, (largura, falhas)

    def iniciar(versao):
        item("#versao").select_option(versao)
        acionar("#iniciar")
        expect(item("#tarefa")).to_be_focused()
        expect(item("#oficina")).to_be_hidden()
        expect(item("#resultado")).to_be_hidden()
        expect(item("#registro")).to_be_empty()
        expect(item("#ajuda")).to_be_enabled()
        expect(item("#recuar")).to_be_hidden()
        rotulo = "Documentos" if versao == "A" else "Ingressos e bilhetes"
        expect(item("#opcoes button")).to_have_text(["Roteiro", rotulo, "Lugares"])
        cabe()

    def opcao(nome):
        return item("#opcoes").get_by_role("button", name=nome, exact=True)

    def posicoes():
        return item("#opcoes button").evaluate_all("els => els.map(e => [e.offsetTop, e.offsetLeft, e.offsetWidth, e.offsetHeight])")

    def voltar():
        expect(item("#fim")).to_be_focused()
        cabe()
        acionar("#voltar")
        expect(item("#versao")).to_be_focused()
        expect(item("#resultado")).to_be_hidden()
        expect(item("#registro")).to_be_empty()

    expect(item("#organizar")).to_be_focused()
    cabe()
    acionar("#organizar")
    expect(item("#tituloCartoes")).to_be_focused()
    expect(item("#soltos input")).to_have_count(6)
    expect(item("#formar")).to_be_disabled()
    acionar("#ficha2")
    acionar("#misturar")
    expect(item("#ficha2")).to_be_checked()
    acionar("#ficha3")
    acionar("#formar")
    expect(item("#nome0")).to_be_focused()
    item("#nome0").fill("Para mostrar")
    expect(item("#soltos input")).to_have_count(4)
    acionar("#ficha0")
    acionar("#formar")
    item("#nome1").fill("No dia")
    acionar(pagina.get_by_role("button", name="Soltar Bilhete de trem"))
    expect(item("#ficha3")).to_be_focused()
    acionar("#ficha3")
    acionar(item(".juntar").nth(1))
    acionar("#copiar")
    expect(item("#tituloResumo")).to_be_focused()
    expect(item("#resumo li")).to_have_count(3)
    expect(item("#resumo li").nth(0)).to_have_text("Para mostrar · Ingresso da oficina")
    expect(item("#resumo li").nth(1)).to_have_text("No dia · Horário da oficina, Bilhete de trem")
    expect(item("#resumo li").nth(2)).to_contain_text("Soltos")
    cabe()
    acionar("#sairCartoes")

    raiz, folhas = [], []
    for versao, grupo in (("A", "Documentos"), ("B", "Ingressos e bilhetes")):
        iniciar(versao)
        raiz.append(posicoes())
        acionar(opcao(grupo))
        expect(item("#nivel")).to_be_focused()
        expect(item("#opcoes button")).to_have_text(["Ingresso da oficina", "Bilhete de trem"])
        folhas.append(posicoes())
        cabe()
        acionar(opcao("Ingresso da oficina"))
        expect(item("#primeira")).to_have_text(grupo)
        expect(item("#voltas")).to_have_text("0")
        expect(item("#apoio")).to_have_text("Sem ajuda")
        expect(item("#leitura")).to_contain_text("Acerto direto sem ajuda")
        voltar()
    assert raiz[0] == raiz[1] and folhas[0] == folhas[1], (largura, raiz, folhas)

    iniciar("A")
    for grupo in ("Lugares", "Roteiro"):
        acionar(opcao(grupo))
        acionar("#recuar")
        expect(opcao(grupo)).to_be_focused()
    acionar(opcao("Documentos"))
    acionar(opcao("Ingresso da oficina"))
    expect(item("#primeira")).to_have_text("Lugares")
    expect(item("#voltas")).to_have_text("2")
    expect(item("#registro li")).to_have_text(["Lugares", "Voltar ao início", "Roteiro", "Voltar ao início",
                                               "Documentos", "Ingresso da oficina"])
    expect(item("#leitura")).to_contain_text("Acerto após retorno, sem ajuda")
    voltar()

    iniciar("B")
    acionar(opcao("Ingressos e bilhetes"))
    acionar(opcao("Bilhete de trem"))
    expect(item("#leitura")).to_contain_text("Começou na seção correta. Escolheu outro item")
    voltar()
    iniciar("A")
    acionar(opcao("Roteiro"))
    acionar("#ajuda")
    expect(item("#ajuda")).to_be_disabled()
    acionar("#recuar")
    acionar(opcao("Documentos"))
    acionar(opcao("Ingresso da oficina"))
    expect(item("#apoio")).to_have_text("Em Roteiro")
    expect(item("#voltas")).to_have_text("1")
    expect(item("#leitura")).to_contain_text("com ajuda")
    voltar()
    iniciar("B")
    acionar("#ajuda")
    acionar("#parar")
    expect(item("#primeira")).to_have_text("Sem escolha")
    expect(item("#apoio")).to_have_text("Antes da primeira seção")
    expect(item("#folha")).to_have_text("Sem destino")
    voltar()
    iniciar("A")
    acionar(opcao("Lugares"))
    acionar("#parar")
    expect(item("#registro li")).to_have_text(["Lugares", "Interrupção"])
    expect(item("#leitura")).to_contain_text("antes da escolha")
    voltar()

    item("#consulta").fill("OFICINA")
    expect(item("#resultados button")).to_have_text(["Horário da oficina", "Ingresso da oficina"])
    item("#tipo").select_option("Ingresso")
    expect(item("#resultados button")).to_have_text(["Ingresso da oficina"])
    item("#tipo").select_option("Bilhete")
    expect(item("#total")).to_contain_text("Nenhum resultado")
    expect(item("#resultados button")).to_have_count(0)
    cabe()
    acionar("#limpar")
    expect(item("#tipo")).to_be_focused()
    acionar("#item2")
    expect(item("#tituloItem")).to_be_focused()
    expect(item("#passe")).to_contain_text("K82")
    acionar("#sobre summary")
    expect(item("#sobre p")).to_be_visible()
    cabe()
    acionar("#retomar")
    expect(item("#item2")).to_be_focused()
    expect(item("#consulta")).to_have_value("OFICINA")
    expect(item("#tipo")).to_have_value("")
    if not toque:
        tecla("Shift+Tab")
        expect(item("#item0")).to_be_focused()
        expect(item("#item0")).to_have_css("outline-style", "dashed")
    acionar("#item0")
    expect(item("#passe")).to_be_hidden()
    expect(item("#sobre")).to_be_hidden()
    acionar("#retomar")

    acionar("#movimento summary")
    item("#quadro").focus()
    tecla("ArrowRight")
    expect(item("#cena")).to_have_attribute("data-passo", "2" if toque else "1")
    cabe()
    if toque:
        expect(item("#tocar")).to_be_disabled()
        expect(item("#estado")).to_contain_text("Detalhe")
    else:
        acionar("#inicio")
        pagina.clock.install()
        acionar("#tocar")
        pagina.clock.fast_forward(850)
        expect(item("#quadro")).to_have_value("1")
        acionar("#tocar")
        pagina.clock.fast_forward(1700)
        expect(item("#quadro")).to_have_value("1")
        acionar("#tocar")
        pagina.emulate_media(reduced_motion="reduce")
        expect(item("#tocar")).to_be_disabled()
        expect(item("#cena")).to_have_attribute("data-passo", "2")
        pagina.emulate_media(reduced_motion="no-preference")
        expect(item("#tocar")).to_be_enabled()
        acionar("#reduzir")
        expect(item("#tocar")).to_be_disabled()
        acionar("#reduzir")
        acionar("#inicio")
        acionar("#tocar")
        pagina.clock.run_for(1800)
        expect(item("#quadro")).to_have_value("2")
        expect(item("#tocar")).to_have_text("Reproduzir")
        pagina.emulate_media(forced_colors="active")
        expect(item("#alvo")).to_have_css("border-top-width", "2px")
    acionar("#restaurar")
    expect(item("#organizar")).to_be_focused()
    expect(item("#grupos")).to_be_empty()
    expect(item("#soltos input")).to_have_count(6)
    expect(item("#consulta")).to_have_value("")
    expect(item("#resultados button")).to_have_count(6)
    expect(item("#quadro")).to_have_value("0")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · grupos, árvore, retornos, ajuda, interrupção, busca, foco e movimento conferidos")
    pagina.close()


if __name__ == "__main__":
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(channel="chrome")
        print("Chrome", navegador.version)
        for largura in (1280, 390, 320):
            testar(navegador, largura)
        papel = navegador.new_page(java_script_enabled=False, offline=True)
        papel.goto(PAGINA)
        expect(papel.get_by_role("heading", name="Ensaio em papel")).to_be_visible()
        expect(papel.locator("#app")).to_be_hidden()
        print("Alternativa em papel sem JavaScript conferida")
        navegador.close()
