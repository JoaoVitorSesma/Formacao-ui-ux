"""Confere soltura, cancelamento, foco, ordem e rótulos no laboratório 28."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/28-gestos.html").as_uri()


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
        falhas = item("dialog:visible, button:visible, .opcao:visible, summary:visible, "
                      "#trilho:visible, #destino:visible").evaluate_all("""
            els => els.filter(el => el.scrollWidth > el.clientWidth + 1 || el.offsetHeight < 48)
                .map(el => [el.id, el.scrollWidth, el.clientWidth, el.offsetHeight])
        """)
        assert not falhas, (largura, falhas)

    cdp = pagina.context.new_cdp_session(pagina)

    def centro(alvo):
        caixa = item(alvo).bounding_box()
        return [round(caixa[eixo] + caixa[tamanho] / 2)
                for eixo, tamanho in [("x", "width"), ("y", "height")]]

    def arrastar(*pontos, alvo="#alca", parar=None):
        item(alvo).evaluate("el => el.scrollIntoView({block:'center'})")
        x, y = centro(alvo)

        def dedo(tipo, delta=None):
            pos = [] if delta is None else [{"x": x, "y": y + delta}]
            cdp.send("Input.dispatchTouchEvent", {"type": tipo, "touchPoints": pos})

        if toque:
            dedo("touchStart", 0)
        else:
            pagina.mouse.move(x, y)
            pagina.mouse.down()
        for delta in pontos:
            if toque:
                dedo("touchMove", delta)
            else:
                pagina.mouse.move(x, y + delta, steps=3)
        if alvo == "#alca":
            expect(item("#medida")).to_be_visible()
            if pontos[-1] == 80:
                expect(item("#nivel")).to_have_css("height", "0px" if toque else "80px")
        elif pontos[-1] < 0:
            expect(item("#destino")).to_have_class("valido")
        if parar == "escape":
            tecla("Escape")
        elif parar == "foco":
            pagina.evaluate("window.dispatchEvent(new Event('blur'))")
        elif parar == "captura":
            item(alvo).evaluate("el => el.releasePointerCapture(1)")
        if toque:
            dedo("touchCancel" if parar == "sistema" else "touchEnd")
        else:
            pagina.mouse.up()
        expect(item("#medida")).to_be_hidden()

    def conferir(aberta):
        expect(item("#principal")).to_have_attribute("aria-expanded", str(aberta).lower())
        assert item("#detalhe").is_visible() == aberta
        expect(item("#nivel")).to_have_css("height", "120px" if aberta else "0px")
        cabe()

    def iniciar(versao):
        acionar("#" + versao)
        acionar("#iniciar")
        expect(item("#tarefa")).to_be_focused()
        expect(item("#livre")).to_be_hidden()
        expect(item("#principal")).to_have_accessible_name("Detalhes" if versao == "a" else "Mostrar sala")
        expect(item("#resultado")).to_be_empty()
        conferir(False)
        return item("#app").evaluate("""el => ['principal','alca','agenda'].map(id => {
          const r = document.getElementById(id).getBoundingClientRect();
          return [r.left, r.top + scrollY, r.width, r.height];
        })""")

    def resultado(*trechos):
        for trecho in trechos:
            expect(item("#resultado")).to_contain_text(trecho)
        cabe()
        acionar("#sair")
        expect(item("#iniciar")).to_be_focused()

    conferir(False)
    arrastar(92, 36)
    conferir(False)
    arrastar(92, 64)
    conferir(True)
    arrastar(70)
    conferir(True)
    arrastar(-58)
    conferir(True)
    arrastar(-64)
    conferir(False)
    for interrupcao in (["sistema"] if toque else ["escape", "foco", "captura"]):
        arrastar(80, parar=interrupcao)
        expect(item("#retorno")).to_contain_text("cancelado")
        conferir(False)
    if not toque:
        arrastar(59)
        conferir(False)
        arrastar(60)
        conferir(True)
        arrastar(-60)
        conferir(False)
        item("#principal").focus()
        tecla("Tab")
        expect(item("#agenda")).to_be_focused()
        tecla("Shift+Tab")
        tecla("Space")
        expect(item("#principal")).to_be_focused()
        tecla("Tab")
        expect(item("#orientar")).to_be_focused()
        tecla("Enter")
        expect(item("#orientacao")).to_be_visible()
        tecla("Escape")
        expect(item("#principal")).to_be_focused()
        conferir(False)
    acionar("#principal")
    conferir(True)
    expect(item("#principal")).to_have_accessible_name("Recolher sala")
    acionar("#orientar")
    expect(item("#orientacao")).to_have_text("Mesa ao lado da porta")
    acionar("#principal")
    conferir(False)
    arrastar(65, alvo="#mover")
    expect(item("#ordem")).to_contain_text("mantida")
    item("#mover").evaluate("el => el.scrollIntoView({block:'center'})")
    distancia = centro("#destino")[1] - centro("#mover")[1]
    arrastar(distancia, alvo="#mover")
    expect(item("#lista li").first).to_contain_text("Ingresso")
    expect(item("#ordem")).to_contain_text("1 de 3")
    acionar("#subir")
    expect(item("#lista li").first).to_have_text("Mapa")
    acionar("#subir")
    expect(item("#lista li").first).to_contain_text("Ingresso")
    acionar("#restaurar")
    expect(item("#lista li").first).to_have_text("Mapa")

    geometria = iniciar("a")
    acionar("#principal")
    resultado("A · De primeira", "Abertura por botão")
    assert iniciar("b") == geometria
    arrastar(75)
    resultado("B · De primeira", "Abertura por alça")
    iniciar("b")
    acionar("#agenda")
    expect(item("#tituloAgenda")).to_be_focused()
    tecla("Escape")
    expect(item("#agenda")).to_be_focused()
    acionar("#principal")
    resultado("Recuperação sem ajuda", "Primeira ação: agenda")
    iniciar("a")
    arrastar(46)
    acionar("#principal")
    resultado("Recuperação sem ajuda", "Primeira ação: alça")
    iniciar("a")
    acionar("#agenda")
    acionar("#ajuda")
    acionar("#voltar")
    arrastar(85)
    resultado("Com ajuda", "Abertura por alça", "Ajuda: sim")
    iniciar("b")
    acionar("#parar")
    acionar("#principal")
    resultado("Interrompida", "nenhuma")

    acionar("#movimento summary")
    item("#quadro").focus()
    tecla("ArrowRight")
    expect(item("#cena")).to_have_attribute("data-passo", "0" if toque else "1")
    cabe()
    if toque:
        expect(item("#tocar")).to_be_disabled()
        expect(item("#estado")).to_contain_text("Solte para abrir")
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
        expect(item("#cena")).to_have_attribute("data-passo", "0")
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
        expect(item("#trilho")).to_have_css("outline-style", "solid")
    acionar("#restaurar")
    expect(item("#a")).to_be_checked()
    expect(item("#quadro")).to_have_value("0")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · gestos, foco, atalhos, rótulos e movimento conferidos")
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
