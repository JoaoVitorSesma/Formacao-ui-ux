"""Confere a abertura do ingresso, cinco instantes e o retorno ao roteiro."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/29-movimento.html").as_uri()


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
                      "#lista:visible, #bilhete:visible").evaluate_all("""
            els => els.filter(el => el.scrollWidth > el.clientWidth + 1 || el.offsetHeight < 48)
                .map(el => [el.id, el.scrollWidth, el.clientWidth, el.offsetHeight])
        """)
        assert not falhas, (largura, falhas)

    def quadro(i):
        acionar(item("#percentuais button").nth(i))

    def tamanho(y, w, h):
        for nome, esperado in zip(("y", "width", "height"), (y, w, h)):
            assert abs(float(item("#cartao").get_attribute(nome)) - esperado) < .001
            assert item("#cartao").get_attribute(nome) == item("#janela").get_attribute(nome)
        cabe()

    def iniciar(versao):
        acionar("#" + versao)
        acionar("#iniciar")
        expect(item("#retomar")).to_be_focused()
        expect(item("#lista")).to_be_hidden()
        expect(item("#laboratorio")).to_be_hidden()
        expect(item("#resultado")).to_be_empty()
        cabe()

    def voltar():
        acionar("#retomar")
        expect(item("#oficina")).to_be_focused()
        expect(item("#bilhete")).to_be_hidden()
        cabe()

    def resultado(*trechos):
        for trecho in trechos:
            expect(item("#resultado")).to_contain_text(trecho)
        expect(item("#sair")).to_be_focused()
        cabe()
        acionar("#sair")
        expect(item("#iniciar")).to_be_focused()

    tamanho(116, 180, 56)
    if toque:
        expect(item("#tempo")).to_be_disabled()
        acionar("#abrir")
        tamanho(4, 192, 280)
        acionar("#voltar")
        tamanho(116, 180, 56)
        iniciar("b")
        voltar()
        acionar("#jardim")
        resultado("Versão B", "exibida: Corte", "Acertou de primeira")
        pagina.emulate_media(reduced_motion="no-preference")
    expect(item("#tempo")).to_be_enabled()
    for i, valores in enumerate([(116, 180, 56), (98.5, 181.875, 91), (60, 186, 168),
                                 (21.5, 190.125, 245), (4, 192, 280)]):
        quadro(i)
        tamanho(*valores)
        expect(item("#instante")).to_contain_text(f"{120*i} ms")
        assert item("#codigo").is_visible() == (i == 4)
    expect(item("#legenda")).to_contain_text("K82")
    acionar("#semCopia")
    expect(item("#legenda")).to_contain_text("Sem cópia")
    expect(item("#descricao")).not_to_contain_text("K82")
    acionar("#semCopia")
    quadro(2)
    acionar("#zoom")
    tamanho(60, 115.2, 168)
    acionar("#forma")
    tamanho(60, 186, 168)
    acionar("#distrair")
    assert item("#museu").get_attribute("transform") != "translate(0,0)"
    acionar("#corte")
    expect(item("#tempo")).to_be_disabled()
    acionar("#voltar")
    tamanho(116, 180, 56)
    acionar("#abrir")
    tamanho(4, 192, 280)
    acionar("#reduzir")
    acionar("#forma")
    expect(item("#tempo")).to_be_disabled()
    acionar("#restaurar")
    expect(item("#abrir")).to_be_focused()

    acionar("#bloqueada")
    acionar("#subir")
    expect(item("#resposta")).to_contain_text("continua em segundo")
    expect(item("#ordem li").first).to_have_text("Mapa")
    acionar("#bloqueada")
    acionar("#subir")
    expect(item("#ordem li").first).to_contain_text("Ingresso")
    expect(item("#resposta")).to_contain_text("posição 1")
    cabe()
    acionar("#subir")
    expect(item("#resposta")).to_contain_text("posição 2")
    if not toque:
        expect(item("#subir")).to_be_focused()

    iniciar("a")
    voltar()
    if not toque:
        tecla("Tab")
        expect(item("#jardim")).to_be_focused()
        tecla("Enter")
    else:
        acionar("#jardim")
    resultado("Acertou de primeira", "Versão A", "exibida: Corte", "17h · Jardim")
    iniciar("b")
    voltar()
    acionar("#primeiro")
    acionar("#jardim")
    resultado("Recuperação sem ajuda", "exibida: Forma", "10h · Museu")
    iniciar("b")
    voltar()
    acionar("#oficina")
    acionar("#ajuda")
    acionar("#jardim")
    resultado("Acertou com ajuda", "15h · Sala Sol", "Ajuda: sim")
    iniciar("a")
    acionar("#parar")
    resultado("Interrompeu", "nenhuma")

    if not toque:
        pagina.clock.install()
        pagina.clock.pause_at(pagina.evaluate("new Date(Date.now() + 1000).toISOString()"))
        # O relógio controlado deixa a inversão reproduzível mesmo em máquinas lentas.
        acionar("#lenta")
        acionar("#abrir")
        pagina.clock.run_for(500)
        acionar("#pausa")
        posicao = item("#borda").inner_text()
        expect(item("#pausa")).to_have_text("Continuar")
        pagina.clock.run_for(540)
        expect(item("#borda")).to_have_text(posicao)
        acionar("#voltar")
        expect(item("#borda")).to_have_text(posicao)
        pagina.clock.run_for(120)
        assert float(item("#borda").inner_text().replace(",", ".")) > float(posicao.replace(",", "."))
        pagina.emulate_media(reduced_motion="reduce")
        expect(item("#tempo")).to_be_disabled()
        tamanho(116, 180, 56)
        pagina.emulate_media(reduced_motion="no-preference")
        expect(item("#tempo")).to_be_enabled()
        acionar("#abrir")
        pagina.clock.run_for(320)
        acionar("#pausa")
        acionar("#pausa")
        pagina.clock.run_for(100)
        acionar("#reduzir")
        tamanho(4, 192, 280)
        pagina.clock.run_for(2400)
        tamanho(4, 192, 280)
        acionar("#reduzir")
        iniciar("b")
        acionar("#retomar")
        pagina.clock.run_for(110)
        expect(item("#folha")).to_be_visible()
        pagina.emulate_media(reduced_motion="reduce")
        expect(item("#oficina")).to_be_focused()
        acionar("#jardim")
        resultado("Forma interrompida por redução")
        pagina.emulate_media(reduced_motion="no-preference", forced_colors="active")
        expect(item(".painel").first).to_have_css("outline-style", "solid")
    acionar("#restaurar")
    tamanho(116, 180, 56)
    expect(item("#a")).to_be_checked()
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · cinco quadros, foco, redução, atalhos e retomada conferidos")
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
