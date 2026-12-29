"""Testa o editor, as previsões de saída e os quadros do laboratório 22."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/22-controles.html").as_uri()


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

    def ingresso():
        acionar("#abrir")
        expect(item("#fechar")).to_be_focused()
        expect(item("#codigo")).to_have_text("Ingresso K82")
        expect(item("#sessao")).to_contain_text("15h · Sala Sol")
        cabe()
        if toque:
            acionar("#fechar")
        else:
            tecla("Escape")
        expect(item("#ingresso")).to_be_hidden()
        expect(item("#abrir")).to_be_focused()

    def editar():
        acionar("#editar")
        expect(item("#tituloEditor")).to_be_focused()
        if toque:
            acionar("#sala")
        else:
            tecla("Tab")
            expect(item("#hora")).to_be_focused()
            expect(item("#hora")).to_have_css("outline-style", "dashed")
            tecla("ArrowRight")
        item("#ponto").select_option("Jardim")
        expect(item("#previa strong")).to_have_text("Sala Sol")
        expect(item("#previa")).to_contain_text("Jardim")
        expect(item("#salvo strong")).to_have_text("15h")
        expect(item("#salvo")).to_contain_text("Fonte")

    def iniciar(versao):
        item("#versao").select_option(versao)
        acionar("#iniciar")
        expect(item("#tarefa")).to_be_focused()
        expect(item("#testeHora")).to_be_checked()
        expect(item("#saida")).to_have_text("Voltar" if versao == "A" else "Cancelar")
        expect(item("#resultado")).to_be_hidden()
        expect(item("#efeito")).to_be_empty()
        cabe()

    def escolher(acao):
        acionar("#testeSala")
        expect(item("#amostraTeste strong")).to_have_text("Sala Sol")
        acionar(acao)
        expect(item("#pergunta")).to_be_focused()
        expect(item("#escolha")).to_be_hidden()
        expect(item("#resultado")).to_be_hidden()
        expect(item("#efeito")).to_be_empty()
        cabe()

    def prever(resposta):
        acionar(pagina.get_by_role("button", name=resposta, exact=True))
        expect(item("#fim")).to_be_focused()
        expect(item("#previsao")).to_have_text(resposta)
        cabe()

    def voltar():
        acionar("#voltar")
        expect(item("#versao")).to_be_focused()
        expect(item("#salvo strong")).to_have_text("Sala Sol")
        expect(item("#salvo")).to_contain_text("Jardim · 3 pessoas")

    expect(item("#abrir")).to_be_focused()
    cabe()
    ingresso()
    editar()
    acionar("#cancelar")
    expect(item("#editar")).to_be_focused()
    expect(item("#salvo")).to_contain_text("Fonte · 2 pessoas")
    expect(item("#resumo")).to_have_text("Destaque salvo · Hora | Estampa a 100%")
    editar()
    if not toque:
        for _ in range(2):
            acionar("#menos")
        expect(item("#menos")).to_be_focused()
        expect(item("#pessoas")).to_have_text("1 pessoa · mínimo")
        for _ in range(6):
            acionar("#mais")
        expect(item("#pessoas")).to_have_text("6 pessoas · máximo")
        expect(item("#mais")).to_be_disabled()
        for _ in range(4):
            acionar("#menos")
        item("#tamanho").focus()
        tecla("Home")
        expect(item("#reduzir")).to_be_disabled()
        tecla("End")
        expect(item("#ampliar")).to_be_disabled()
        for _ in range(4):
            tecla("ArrowLeft")
    acionar("#mais")
    acionar("#ampliar")
    acionar("#ampliar")
    acionar("#imagem")
    expect(item("#tamanho")).to_be_disabled()
    expect(item("#previa svg")).to_have_count(0)
    acionar("#imagem")
    expect(item("#tamanho")).to_have_attribute("aria-valuetext", "120%")
    expect(item("#previa svg")).to_be_visible()
    acionar("#falhar")
    cabe()
    acionar("#salvar")
    expect(item("#salvar")).to_be_disabled()
    expect(item("#cancelar")).to_be_disabled()
    expect(item("#ponto")).to_be_disabled()
    item("#salvar").evaluate("el => el.click()")
    expect(item("#mensagem")).to_contain_text("Não foi possível salvar")
    expect(item("#salvar")).to_have_text("Tentar de novo")
    expect(item("#tentativas")).to_contain_text("· 1")
    expect(item("#falhar")).not_to_be_checked()
    expect(item("#previa strong")).to_have_text("Sala Sol")
    expect(item("#previa")).to_contain_text("Jardim · 3 pessoas")
    expect(item("#salvo strong")).to_have_text("15h")
    cabe()
    acionar("#salvar")
    expect(item("#retorno")).to_have_text("Cartão salvo. Destaque · Sala | Tentativas · 2")
    expect(item("#resumo")).to_contain_text("Estampa a 120%")
    ingresso()
    acionar("#editar")
    acionar("#hora")
    acionar("#cancelar")
    expect(item("#salvo strong")).to_have_text("Sala Sol")

    posicoes = []
    for versao, rotulo in (("A", "Voltar"), ("B", "Cancelar")):
        pagina.evaluate("window.scrollTo(0, 0)" if versao == "A" else "window.scrollTo(0, document.body.scrollHeight)")
        iniciar(versao)
        posicoes.append([item(s).bounding_box() for s in ("#amostraTeste", "#saida", "#guardar")])
        escolher("#saida")
        prever("Hora")
        expect(item("#decisao")).to_have_text("Sala · " + rotulo)
        expect(item("#efeito")).to_contain_text("· Hora")
        expect(item("#apoio")).to_have_text("Sem ajuda")
        expect(item("#analise")).to_contain_text("previsão correspondeu")
        voltar()
    assert posicoes[0] == posicoes[1], (largura, posicoes)

    iniciar("B")
    acionar("#ajuda")
    escolher("#guardar")
    prever("Sala")
    expect(item("#apoio")).to_have_text("Antes do comando")
    expect(item("#analise")).to_contain_text("O cartão mudou para Sala. A previsão correspondeu")
    voltar()
    iniciar("A")
    escolher("#saida")
    acionar("#ajuda")
    prever("Não sei")
    expect(item("#apoio")).to_have_text("Antes da previsão")
    expect(item("#analise")).to_contain_text("declarou dúvida")
    voltar()
    iniciar("B")
    escolher("#saida")
    prever("Sala")
    expect(item("#analise")).to_contain_text("não correspondeu")
    voltar()
    iniciar("A")
    acionar("#parar")
    expect(item("#decisao")).to_contain_text("Nenhum comando")
    voltar()
    iniciar("B")
    escolher("#guardar")
    acionar("#parar")
    expect(item("#fim")).to_contain_text("interrompida")
    expect(item("#decisao")).to_have_text("Sala · Salvar cartão")
    expect(item("#previsao")).to_have_text("Sem resposta")
    voltar()

    acionar("summary")
    expect(item("#flor")).to_be_hidden()
    altura = item("#estudo").bounding_box()["height"]
    item("#quadro").focus()
    tecla("ArrowRight")
    expect(item("#flor svg")).to_be_visible()
    assert abs(item("#estudo").bounding_box()["height"] - altura) < 1
    cabe()
    if toque:
        expect(item("#estado")).to_contain_text("Posição final")
        expect(item("#tocar")).to_be_disabled()
    else:
        expect(item("#estado")).to_contain_text("Em trânsito")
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
        pagina.clock.fast_forward(1700)
        expect(item("#quadro")).to_have_value("1")
        pagina.emulate_media(reduced_motion="no-preference")
        expect(item("#tocar")).to_be_enabled()
        acionar("#menosMovimento")
        expect(item("#tocar")).to_be_disabled()
        acionar("#menosMovimento")
        acionar("#inicio")
        acionar("#tocar")
        pagina.clock.run_for(1800)
        expect(item("#quadro")).to_have_value("2")
        expect(item("#tocar")).to_have_text("Reproduzir")
        pagina.emulate_media(forced_colors="active")
        expect(item("#indicador")).to_have_css("border-top-width", "2px")
        acionar("#editar")
        acionar("#salvar")
    acionar("#restaurar")
    if not toque:
        pagina.clock.fast_forward(1500)
    expect(item("#salvo strong")).to_have_text("15h")
    expect(item("#resumo")).to_contain_text("100%")
    expect(item("#abrir")).to_be_focused()
    expect(item("#quadro")).to_have_value("0")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · edição, falha, nova tentativa, previsão, ajuda, interrupção e movimento conferidos")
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
