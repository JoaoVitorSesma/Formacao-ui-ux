"""Testa leitura, medidas e troca de entrada no laboratório 16."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/16-tipografia.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 900},
                             has_touch=toque, reduced_motion="reduce", locale="pt-BR",
                             offline=True)
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    item = pagina.locator
    tecla = pagina.keyboard.press
    radios = pagina.get_by_role("radio")
    slider = item("#escala")
    resposta = item("#resposta")
    expect(radios).to_have_count(2)
    for i, flor in enumerate(("Bromélias", "Orquídeas")):
        expect(radios.nth(i)).to_have_accessible_name(
            f"Portão Sul da Estufa de {flor} Encontro às 16h30")

    def acionar(seletor):
        alvo = item(seletor)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Space" if alvo.evaluate("e => e.type === 'checkbox'") else "Enter")

    def medidas(corpo):
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        for caixa in item("#estudo, #jardim, #amostra, fieldset, .opcao, .nome, #confirmar").all():
            assert caixa.evaluate("e => e.scrollWidth <= e.clientWidth + 1"), caixa
        # Compare o contador do exemplo com fragmentos de texto renderizados.
        dados = item(".nome").evaluate_all("""nomes => nomes.map(e => {
            const estilo = getComputedStyle(e), faixa = document.createRange();
            faixa.selectNodeContents(e);
            const linhas = new Set(Array.from(faixa.getClientRects(), r => r.top)).size;
            return [linhas, parseFloat(estilo.fontSize), estilo.fontFamily];
        })""")
        for flor, (n, tamanho, _) in zip(("Bromélias", "Orquídeas"), dados):
            assert n >= 1 and abs(tamanho - corpo) < .01, dados
            esperado = f"{flor} ocupa {n} " + ("linha." if n == 1 else "linhas.")
            expect(item("#medidas")).to_contain_text(esperado)
        return dados

    def inicio():
        expect(radios.first).to_be_checked()
        expect(resposta).to_be_empty()
        expect(slider).to_have_value("100")
        expect(item("#serifa")).not_to_be_checked()
        expect(item("#espaco")).not_to_be_checked()

    inicio()
    original = medidas(20)
    if toque:
        acionar("#confirmar")
    else:
        for seletor in ("#escala", "#serifa", "#espaco", "#restaurar", "[value=bromelias]", "#confirmar"):
            tecla("Tab")
            expect(item(seletor)).to_be_focused()
        tecla("Enter")
    expect(resposta).to_contain_text("Portão Sul da Estufa de Bromélias, às 16h30.")
    if toque:
        radios.last.tap()
    else:
        tecla("Shift+Tab")
        expect(radios.first).to_be_focused()
        tecla("ArrowRight")
        expect(radios.last).to_be_focused()
    expect(resposta).to_be_empty()
    acionar("#serifa")
    assert medidas(20)[0][2] != original[0][2]
    expect(radios.last).to_be_checked()
    acionar("#confirmar")
    expect(resposta).to_contain_text("Portão Sul da Estufa de Orquídeas, às 16h30.")
    acionar("#serifa")
    if toque:
        slider.fill("200")
    else:
        slider.focus()
        for passo in range(1, 21):
            tecla("ArrowRight")
            expect(slider).to_have_value(str(100 + 5 * passo))
            medidas(20 + passo)
    ampliadas = medidas(40)
    assert ampliadas[1][0] >= original[1][0]
    expect(resposta).to_contain_text("Orquídeas")
    acionar("#restaurar")
    expect(slider).to_be_focused()
    inicio()
    assert medidas(20) == original
    acionar("#espaco")
    medidas(20)
    espacos = item(".nome").first.evaluate("""e => {
        const s = getComputedStyle(e);
        return [s.lineHeight, s.marginBottom, s.letterSpacing, s.wordSpacing].map(parseFloat);
    }""")
    assert all(abs(a - b) < .01 for a, b in zip(espacos, [30, 40, 2.4, 3.2])), espacos
    acionar("#confirmar")
    expect(resposta).to_contain_text("Bromélias")
    acionar("#restaurar")
    inicio()
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
        medidas(40)
        radios.last.tap()
        acionar("#confirmar")
        expect(resposta).to_contain_text("Orquídeas, às 16h30.")
        medidas(40)
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · seleção, fontes, linhas, ampliação, espaçamentos e confirmação conferidos")
    pagina.close()


if __name__ == "__main__":
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(channel="chrome")
        print("Chrome", navegador.version)
        for largura in (1280, 390, 320):
            testar(navegador, largura)
        pagina = navegador.new_page(java_script_enabled=False, offline=True)
        pagina.goto(PAGINA)
        expect(pagina.get_by_role("heading", name="Ensaio em papel")).to_be_visible()
        expect(pagina.locator("#estudo")).to_be_hidden()
        print("Leitura das estufas sem JavaScript conferida")
        navegador.close()
