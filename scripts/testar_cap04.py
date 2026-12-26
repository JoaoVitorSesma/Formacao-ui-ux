"""Confere a tarefa do capítulo 4 em Chrome offline com Playwright."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/04-embarque.html").as_uri()


def largura_util(pagina):
    assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), pagina.viewport_size


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 860}, offline=True,
                             has_touch=toque, reduced_motion="reduce", locale="pt-BR")
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    estacao = pagina.locator("#estacao")
    museu = pagina.locator("#museu")
    teatro = pagina.locator("#teatro")
    inicial = pagina.locator('[value="ios"]')
    tela = pagina.locator("#tela")
    continuar = pagina.locator("#continuar")
    erro = pagina.locator("#erro")
    marcado = pagina.locator('[name="ponto"]:checked')

    def acionar(alvo):
        if toque:
            alvo.tap()
        else:
            alvo.press("Space")

    def revisar(anterior, novo):
        acionar(continuar)
        expect(pagina.locator("#rever")).to_be_focused()
        expect(pagina.locator("#anterior")).to_have_text(anterior)
        expect(pagina.locator("#novo")).to_have_text(novo)
        largura_util(pagina)

    def salvar(valor):
        acionar(pagina.locator("#salvar"))
        expect(pagina.locator("#fim")).to_be_focused()
        expect(pagina.locator("#salvo")).to_have_text(valor)
        expect(pagina.locator("#ensaio")).to_be_hidden()
        largura_util(pagina)
        acionar(pagina.locator("#editar"))

    expect(marcado).to_have_count(0)
    if not toque:
        pagina.keyboard.press("Tab")
        expect(inicial).to_be_focused()
        pagina.keyboard.press("Tab")
        expect(pagina.locator("#longo")).to_be_focused()
        pagina.keyboard.press("Tab")
        expect(estacao).to_be_focused()
        expect(marcado).to_have_count(0)
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
    acionar(pagina.locator("#longo"))
    expect(pagina.locator("#entrada")).to_be_visible()
    acionar(museu)
    for estilo in ("material", "fluent", "carbon", "gov", "ios"):
        acionar(pagina.locator(f'[value="{estilo}"]'))
        expect(tela).to_have_attribute("data-estilo", estilo)
        expect(museu).to_be_checked()
        expect(marcado).to_have_count(1)
        expect(tela.locator("time")).to_have_text("09h")
        expect(tela.get_by_role("radio")).to_have_count(3)
        assert tela.locator(".opcao").evaluate_all(
            "rows => rows.every(row => row.clientHeight >= 44 && row.scrollWidth <= row.clientWidth)")
        assert pagina.evaluate("document.getAnimations().length === 0")
        largura_util(pagina)

    if toque:
        # O texto explicativo na segunda linha também deve acionar a opção.
        linha = pagina.locator(".opcao").last
        linha.scroll_into_view_if_needed()
        caixa = pagina.locator("#entrada").bounding_box()
        pagina.touchscreen.tap(caixa["x"] + 5, caixa["y"] + caixa["height"] / 2)
        expect(teatro).to_be_checked()
        acionar(estacao)
        linha.tap(position={"x": linha.bounding_box()["width"] - 6, "y": 18})
        expect(teatro).to_be_checked()
    acionar(pagina.locator('[value="gov"]'))
    acionar(pagina.locator("#com"))
    expect(estacao).to_be_checked()
    revisar("Nenhum ponto", "Estação Central")
    acionar(pagina.locator("#alterar"))
    expect(estacao).to_be_focused()
    acionar(pagina.locator("#sem"))
    expect(tela).to_have_attribute("data-estilo", "gov")
    expect(marcado).to_have_count(0)
    acionar(continuar)
    expect(erro).to_be_focused()
    expect(pagina.locator("#aviso")).to_have_text(pagina.locator("#corrigir").inner_text())
    expect(estacao).to_have_attribute("aria-invalid", "true")
    largura_util(pagina)
    if toque:
        pagina.locator("#corrigir").tap()
    else:
        pagina.keyboard.press("Tab")
        expect(pagina.locator("#corrigir")).to_be_focused()
        pagina.keyboard.press("Enter")
    expect(estacao).to_be_focused()
    expect(marcado).to_have_count(0)
    assert pagina.locator(".opcao").first.evaluate("e => parseFloat(getComputedStyle(e).outlineWidth) >= 2")
    if toque:
        acionar(museu)
    else:
        pagina.keyboard.press("ArrowDown")
        expect(museu).to_be_focused()
        pagina.keyboard.press("Tab")
        expect(continuar).to_be_focused()
    expect(museu).to_be_checked()
    expect(erro).to_be_hidden()
    expect(pagina.locator("#aviso")).to_be_hidden()
    expect(tela.locator("[aria-invalid]")).to_have_count(0)
    revisar("Nenhum ponto", "Museu de Arte")
    acionar(inicial)
    expect(pagina.locator("#novo")).to_have_text("Museu de Arte")
    salvar("Museu de Arte")
    expect(museu).to_be_focused()
    acionar(teatro)
    revisar("Museu de Arte", "Teatro Municipal")
    acionar(pagina.locator("#alterar"))
    expect(teatro).to_be_focused()
    expect(teatro).to_be_checked()
    revisar("Museu de Arte", "Teatro Municipal")
    salvar("Teatro Municipal")
    expect(teatro).to_be_checked()
    acionar(pagina.locator("#restaurar"))
    expect(inicial).to_be_focused()
    expect(inicial).to_be_checked()
    expect(pagina.locator("#entrada")).to_be_hidden()
    expect(marcado).to_have_count(0)
    acionar(pagina.locator("#com"))
    revisar("Nenhum ponto", "Estação Central")
    salvar("Estação Central")
    acionar(museu)
    revisar("Estação Central", "Museu de Arte")
    acionar(pagina.locator("#alterar"))
    acionar(teatro)
    revisar("Estação Central", "Teatro Municipal")
    acionar(pagina.locator("#alterar"))
    acionar(museu)
    revisar("Estação Central", "Museu de Arte")
    salvar("Museu de Arte")
    expect(museu).to_be_checked()
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · cinco referências, escolha inicial, foco, correção, revisão e edição conferidos")
    pagina.close()


if __name__ == "__main__":
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(channel="chrome")
        print("Chrome", navegador.version)
        for largura in (1280, 390, 320):
            testar(navegador, largura)
        pagina = navegador.new_page(java_script_enabled=False, offline=True)
        pagina.goto(PAGINA)
        expect(pagina.get_by_role("heading", name="Teste em papel")).to_be_visible()
        expect(pagina.locator("#laboratorio")).to_be_hidden()
        print("Atividade do embarque sem JavaScript conferida")
        navegador.close()
