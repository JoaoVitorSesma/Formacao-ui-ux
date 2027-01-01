"""Confere as medidas de movimento, as interrupções e a consulta da oficina."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/30-fisica.html").as_uri()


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
        botao = item(alvo) if isinstance(alvo, str) else alvo
        if toque:
            botao.tap()
        else:
            botao.focus()
            tecla("Space" if botao.evaluate("el => el.tagName === 'INPUT'") else "Enter")

    def cabe():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        falhas = item("button:visible, select:visible, .opcao:visible, input[type=range]:visible").evaluate_all("""
            els => els.filter(el => el.scrollWidth > el.clientWidth + 1 || el.offsetHeight < 48)
                .map(el => [el.id, el.scrollWidth, el.clientWidth, el.offsetHeight])
        """)
        assert not falhas, (largura, falhas)

    def amostra(ms, x, v, a=None):
        assert float(item("#tempo").input_value()) == ms
        for campo, alvo in zip(("pos", "vel", "ace"), (x, v, a)):
            if alvo is not None:
                real = float(item("#" + campo).inner_text().split()[0].replace(",", "."))
                assert abs(real-alvo) < .006, (largura, campo, real, alvo)
        for curva in ("#x", "#v"):
            assert "NaN" not in item(curva).get_attribute("d")
        assert abs(float(item("#amostraX").get_attribute("cx")) -
                   (54+246*ms/float(item("#tempo").get_attribute("max")))) < .001

    def abertura(versao):
        acionar("#" + versao)
        acionar("#iniciar")
        expect(item("#abrir")).to_be_focused()
        expect(item("#resultado")).to_be_empty()
        acionar("#abrir")
        expect(item("#fechar")).to_be_focused()
        expect(item("#escolhas")).to_be_hidden()
        cabe()

    def fechar():
        acionar("#fechar")
        expect(item("#abrir")).to_be_focused()
        expect(item("#sala")).to_be_hidden()
        cabe()

    def resultado(*trechos):
        for trecho in trechos:
            expect(item("#resultado")).to_contain_text(trecho)
        expect(item("#sair")).to_be_focused()
        cabe()
        acionar("#sair")
        expect(item("#iniciar")).to_be_focused()

    cabe()
    amostra(240, 60, 350, 0)
    if toque:
        expect(item("#rodar")).to_be_disabled()
        abertura("b")
        fechar()
        acionar("#sol")
        resultado("Acertou de primeira", "Troca direta", "Versão B")
        pagina.emulate_media(reduced_motion="no-preference")
    expect(item("#rodar")).to_be_enabled()
    acionar(item("#fracoes button").nth(1))
    amostra(120, 98.5, 262.5, 1458.333)
    item("#duracao").select_option("960")
    amostra(240, 98.5, 131.25, 364.583)
    item("#duracao").select_option("480")
    acionar(item("#fracoes button").nth(2))
    for tipo, y, v in (("reta", 60, 233.333), ("in", 88, 233.333),
                       ("out", 32, 233.333), ("bez", 79.461, 295.604)):
        item("#curva").select_option(tipo)
        amostra(240, y, v)
    acionar(item("#fracoes button").nth(3))
    amostra(300, 60, 350, 729.167)
    acionar("#ver")
    expect(item("#tempo")).to_be_focused()
    tecla("End")
    expect(item("#codigo")).to_be_visible()
    tecla("Home")
    expect(item("#codigo")).to_be_hidden()

    acionar("#alca")
    amostra(100, 93.513, 176.582)
    acionar("#voltar")
    amostra(0, 93.513, 176.582)
    acionar(item("#tempos button").nth(1))
    amostra(16, 94.844, -1.1)
    acionar("#voltar")
    amostra(0, 94.844, -1.1)
    acionar("#retomar")
    item("#saida").select_option("0")
    amostra(100, 84.684, 176.582)
    item("#saida").select_option("240")
    acionar(item("#tempos button").nth(3))
    for c, x, v in (("10", 129.167, 2.133), ("30", 105.544, 55.241), ("20", 114.026, 47.796)):
        item("#amort").select_option(c)
        amostra(300, x, v)
    acionar(item("#tempos button").nth(4))
    expect(item("#diagnostico")).to_contain_text("Fora")
    acionar(item("#tempos button").nth(5))
    expect(item("#diagnostico")).to_contain_text("Dentro")
    acionar(item("#tempos button").first)
    item("#saida").select_option("720")
    amostra(0, 72, 720, -9600)
    cabe()
    acionar("#reduzir")
    expect(item("#rodar")).to_be_disabled()
    acionar("#reset")
    expect(item("#borda")).to_be_focused()
    amostra(240, 60, 350)
    abertura("a")
    fechar()
    if not toque:
        tecla("Tab")
        expect(item("#mar")).to_be_focused()
    acionar("#mar")
    acionar("#abrir")
    expect(item("#escolhas")).to_be_hidden()
    fechar()
    acionar("#sol")
    resultado("Correção sem pista", "Versão A", "Sala Mar", "Consultas: 2", "Saída a 0")
    abertura("b")
    fechar()
    acionar("#ajuda")
    acionar("#sol")
    resultado("Acertou com ajuda", "Saída a 240", "Ajuda: sim")
    abertura("b")
    acionar("#parar")
    resultado("Interrompeu", "nenhuma")

    if not toque:
        pagina.clock.install()
        pagina.clock.pause_at(pagina.evaluate("new Date(Date.now() + 1000).toISOString()"))
        acionar("#reset")
        acionar("#lento")
        acionar("#rodar")
        pagina.clock.run_for(320)
        acionar("#rodar")
        posicao = int(item("#tempo").input_value())
        assert 310 < posicao <= 320
        pagina.clock.run_for(300)
        expect(item("#tempo")).to_have_value(str(posicao))
        acionar("#alca")
        acionar("#rodar")
        pagina.clock.run_for(120)
        anterior = item("#pos").inner_text(), item("#vel").inner_text()
        acionar("#voltar")
        assert anterior == (item("#pos").inner_text(), item("#vel").inner_text())
        pagina.clock.run_for(200)
        expect(item("#rodar")).to_have_text("Pausar")
        pagina.emulate_media(reduced_motion="reduce")
        expect(item("#rodar")).to_be_disabled()
        expect(item("#rodar")).to_have_text("Reproduzir")
        pagina.emulate_media(reduced_motion="no-preference")
        expect(item("#rodar")).to_be_enabled()
        abertura("b")
        pagina.clock.run_for(100)
        pagina.emulate_media(reduced_motion="reduce")
        expect(item("#rodar")).to_be_disabled()
        fechar()
        acionar("#sol")
        resultado("Acertou de primeira", "interrompido pela preferência")
        pagina.emulate_media(forced_colors="active")
        expect(item(".painel").first).to_have_css("outline-style", "solid")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · curvas, mola, inversão, foco e consulta conferidos")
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
