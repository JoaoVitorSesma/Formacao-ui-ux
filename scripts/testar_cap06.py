"""Verifica os estados do lembrete e a geometria dos alvos em Chrome offline."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/06-lembrete.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 860}, offline=True,
                             has_touch=toque, reduced_motion="reduce", locale="pt-BR")
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    item = pagina.locator
    tecla = pagina.keyboard.press
    salvo, aviso, gravar = item("#salvo"), item("#aviso"), item("#gravar")
    falha, desfazer = item("#falha"), item("#desfazer")

    def conferir():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        expect(item("#bilhete")).to_contain_text("Partida às 16h")
        assert pagina.evaluate("""[...document.querySelectorAll('label, button')]
            .every(e => !e.getClientRects().length || e.getBoundingClientRect().height >= 44)""")

    def acionar(seletor):
        if toque:
            item(seletor).tap()
        else:
            item(seletor).press("Space")
        conferir()

    def opcao(minutos):
        return item(f'input[value="{minutos}"]')

    def escolher(minutos):
        if toque:
            opcao(minutos).tap()
        else:
            opcao(minutos).press("Space")
        expect(opcao(minutos)).to_be_checked()
        conferir()

    def medir(d, w, previsto):
        item("#distancia").select_option(str(d))
        item("#largura").select_option(str(w))
        expect(item("#indice")).to_have_text(f"ID = log₂(1 + {d}/{w}) = {previsto} bits")
        x, largura_alvo = item("#alvo").evaluate("r => [r.x.baseVal.value, r.width.baseVal.value]")
        assert largura_alvo == w and x + w / 2 - 24 == d
        conferir()

    conferir()
    expect(salvo).to_have_text("15h45")
    expect(desfazer).to_be_hidden()
    expect(aviso).to_have_attribute("role", "status")
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
        conferir()
    if toque:
        acionar("#editar")
    else:
        for alvo in ("#mostrar", "#restaurar", "#editar"):
            tecla("Tab")
            expect(item(alvo)).to_be_focused()
        assert item("#editar").evaluate("el => parseFloat(getComputedStyle(el).outlineWidth) >= 2")
        tecla("Enter")
    expect(opcao(15)).to_be_focused()
    expect(opcao(15)).to_be_checked()
    expect(item(".hora")).to_have_text(["15h45", "15h30", "15h15", "15h00"])
    if toque:
        escolher(45)
    else:
        tecla("ArrowDown")
        tecla("ArrowDown")
    expect(opcao(45)).to_be_checked()
    expect(aviso).to_contain_text("15h15 já passou")
    expect(gravar).to_have_text("Rever horários")
    acionar("#gravar")
    expect(opcao(15)).to_be_focused()
    expect(opcao(45)).to_be_checked()
    expect(salvo).to_have_text("15h45")
    if toque:
        escolher(30)
        acionar("#falha")
    else:
        tecla("ArrowDown")
        expect(opcao(30)).to_be_checked()
        tecla("Tab")
        expect(falha).to_be_focused()
        tecla("Space")
        tecla("Tab")
        expect(gravar).to_be_focused()
    expect(aviso).to_be_empty()
    expect(falha).to_be_checked()
    acionar("#gravar")
    expect(falha).not_to_be_checked()
    expect(salvo).to_have_text("15h45")
    expect(opcao(30)).to_be_checked()
    expect(aviso).to_contain_text("O aviso continua às 15h45. A escolha das 15h30 foi mantida.")
    expect(gravar).to_have_text("Tentar novamente")
    if not toque:
        expect(gravar).to_be_focused()
    acionar("#gravar")
    expect(salvo).to_have_text("15h30")
    expect(item("#editar")).to_be_focused()
    expect(desfazer).to_be_visible()
    acionar("#editar")
    escolher(15)
    acionar("#cancelar")
    expect(salvo).to_have_text("15h30")
    expect(item("#editar")).to_be_focused()
    acionar("#desfazer")
    expect(salvo).to_have_text("15h45")
    expect(desfazer).to_be_hidden()
    expect(item("#editar")).to_be_focused()

    # A visualização, uma entrada inválida e uma saída sem mudança não gastam a falha.
    acionar("#editar")
    acionar("#falha")
    escolher(60)
    acionar("#mostrar")
    expect(item(".hora").first).to_be_hidden()
    expect(opcao(60)).to_be_checked()
    expect(aviso).to_contain_text("15h00 já passou")
    acionar("#gravar")
    expect(falha).to_be_checked()
    acionar("#cancelar")
    acionar("#editar")
    acionar("#gravar")
    expect(aviso).to_contain_text("Sem alteração")
    expect(desfazer).to_be_hidden()
    acionar("#editar")
    expect(falha).to_be_checked()
    escolher(30)
    acionar("#gravar")
    expect(gravar).to_have_text("Tentar novamente")
    acionar("#gravar")
    acionar("#editar")
    escolher(15)
    acionar("#gravar")
    expect(salvo).to_have_text("15h45")
    acionar("#desfazer")
    expect(salvo).to_have_text("15h30")
    expect(desfazer).to_be_hidden()
    medir(144, 24, "2,81")
    medir(144, 48, "2,00")
    medir(72, 24, "2,00")
    medir(72, 48, "1,32")
    acionar("#editar")
    escolher(45)
    acionar("#restaurar")
    expect(item("#mostrar")).to_be_checked()
    expect(item("#mostrar")).to_be_focused()
    expect(item("#editor")).to_be_hidden()
    expect(desfazer).to_be_hidden()
    expect(salvo).to_have_text("15h45")
    expect(item("#indice")).to_contain_text("144/24) = 2,81 bits")
    assert pagina.evaluate("document.getAnimations().length === 0")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · validação, falha, repetição, cancelamento, histórico e quatro alvos conferidos")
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
        expect(pagina.get_by_role("heading", name="Alvos no papel")).to_be_visible()
        expect(pagina.locator("#laboratorio")).to_be_hidden()
        print("Atividade da balsa sem JavaScript conferida")
        navegador.close()
