"""Confere a coerência do mapa, do convite e do histórico na atividade do capítulo 2."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/02-encontro.html").as_uri()


def verificar(pagina, sul, mapa=True):
    """Confere o resultado exibido, inclusive a posição física do marcador no SVG."""
    saida, referencia = ("Sul", "Jardim do Lago") if sul else ("Norte", "Praça do Relógio")
    expect(pagina.locator("#sul")).to_have_attribute("aria-pressed", str(sul).lower())
    expect(pagina.locator("#norte")).to_have_attribute("aria-pressed", str(not sul).lower())
    expect(pagina.locator("#resumo")).to_have_text(f"Saída {saida} · {referencia}")
    expect(pagina.locator("time")).to_have_text("17h30")
    convite = pagina.locator("#convite").text_content()
    assert all(t in convite for t in (f"Saída {saida}", referencia, "17h30", "Estação Central"))
    assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth")
    if mapa:
        expect(pagina.locator("#mapa")).to_be_visible()
        y = pagina.locator("#ponto").evaluate("p => p.getCTM().f / p.getCTM().d")
        assert abs(y - (293 if sul else 116)) < 0.1, y
        expect(pagina.locator("#descricao")).to_contain_text("abaixo" if sul else "acima")
    else:
        expect(pagina.locator("#mapa")).to_be_hidden()


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 820}, has_touch=toque,
                             reduced_motion="reduce", offline=True, locale="pt-BR")
    erros = []
    rede = []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda pedido: rede.append(pedido.url) if pedido.url.startswith("http") else None)
    pagina.goto(PAGINA)

    def ativar(alvo):
        controle = pagina.locator("#" + alvo)
        if toque:
            controle.tap()
        else:
            controle.press("Enter")

    verificar(pagina, False)
    expect(pagina.locator("#desfazer")).to_be_disabled()
    expect(pagina.locator("#refazer")).to_be_disabled()
    if not toque:
        pagina.keyboard.press("Tab")
        expect(pagina.locator("#norte")).to_be_focused()
        pagina.keyboard.press("Tab")
        expect(pagina.locator("#sul")).to_be_focused()
        assert pagina.locator("#sul").evaluate("e => parseFloat(getComputedStyle(e).outlineWidth) >= 2")
        verificar(pagina, False)
    ativar("sul")
    verificar(pagina, True)
    assert pagina.evaluate("document.getAnimations().length === 0")
    ativar("alternar")
    expect(pagina.locator("#titulo")).to_be_focused()
    expect(pagina.locator("#convite")).to_be_visible()
    verificar(pagina, True)
    ativar("desfazer")
    verificar(pagina, False)
    ativar("refazer")
    verificar(pagina, True)
    ativar("alternar")
    expect(pagina.locator("#sul")).to_be_focused()
    ativar("sul")
    ativar("desfazer")
    verificar(pagina, False)
    expect(pagina.locator("#desfazer")).to_be_disabled()
    if toque:
        pagina.locator("#ocultar").tap()
    else:
        pagina.locator("#ocultar").press("Space")
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
    ativar("sul")
    verificar(pagina, True, mapa=False)
    expect(pagina.locator("#refazer")).to_be_disabled()
    ativar("norte")
    ativar("desfazer")
    verificar(pagina, True, mapa=False)
    ativar("alternar")
    verificar(pagina, True, mapa=False)
    ativar("restaurar")
    verificar(pagina, False)
    expect(pagina.locator("#norte")).to_be_focused()
    expect(pagina.locator("#refazer")).to_be_disabled()
    if not toque:
        pagina.emulate_media(reduced_motion="no-preference")
        pagina.locator("#sul").press("Space")
        expect(pagina.locator("#resumo")).to_contain_text("Jardim do Lago")
        pagina.evaluate("() => Promise.all(document.getAnimations().map(a => a.finished))")
        verificar(pagina, True)
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · mapa, seleção, prévia, histórico e restauração conferidos")
    pagina.close()


if __name__ == "__main__":
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(channel="chrome")
        print("Chrome", navegador.version)
        for largura in (1280, 390, 320):
            testar(navegador, largura)
        pagina = navegador.new_page(java_script_enabled=False, offline=True)
        pagina.goto(PAGINA)
        expect(pagina.locator("#papel")).to_be_visible()
        expect(pagina.locator("#laboratorio")).to_be_hidden()
        print("Atividade do encontro sem JavaScript conferida")
        navegador.close()
