"""Confere a hierarquia do bilhete, os controles e a largura em Chrome offline."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/09-travessia.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 900}, offline=True,
                             has_touch=toque, reduced_motion="reduce", locale="pt-BR")
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    item = pagina.locator
    tecla = pagina.keyboard.press

    def conferir_largura():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura

    def acionar(seletor):
        alvo = item(seletor)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Enter")

    def marcar(seletor):
        alvo = item(seletor)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Space")

    def tamanho(seletor):
        return item(seletor).evaluate("e => parseFloat(getComputedStyle(e).fontSize)")

    def estilo(seletor):
        return item(seletor).evaluate("""e => {
          const estilo = getComputedStyle(e);
          return [estilo.backgroundColor, e.offsetWidth, e.offsetHeight];
        }""")

    def medir(valor):
        expect(item("#largura")).to_have_value(str(valor))
        coluna = (valor - 48) / 2
        cabem = coluna >= 144
        medida = coluna if cabem else valor - 32
        x, y = item("#primeiro"), item("#segundo")
        assert float(x.get_attribute("width")) == float(y.get_attribute("width")) == medida
        assert float(x.get_attribute("x")) - float(item("#papel").get_attribute("x")) == 16
        assert float(y.get_attribute("x")) - float(x.get_attribute("x")) == (coluna + 16 if cabem else 0)
        assert int(y.get_attribute("y")) == (16 if cabem else 83)
        expect(item("#resultado")).to_contain_text("duas colunas" if cabem else "uma coluna")
        conferir_largura()

    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
    conferir_largura()
    expect(item("dl dt")).to_have_text(["Fim do embarque", "Partida"])
    expect(item("dl dd")).to_have_text(["14h20", "14h40"])
    expect(item("#escala")).to_be_checked()
    expect(item("#a")).to_be_checked()
    medir(320)
    original = tamanho("#partida")
    assert tamanho("#prazo") == original
    if toque:
        marcar("#b")
    else:
        tecla("Tab")
        expect(item("#escala")).to_be_focused()
        tecla("Tab")
        expect(item("#a")).to_be_focused()
        tecla("ArrowRight")
    expect(item("#b")).to_be_checked()
    assert tamanho("#prazo") > original == tamanho("#partida")
    assert estilo("#abrir")[0] == estilo("#trajeto")[0]
    conferir_largura()
    marcar("#botoes")
    assert tamanho("#prazo") == tamanho("#partida") == original
    primario, secundario = estilo("#abrir"), estilo("#trajeto")
    assert primario[0] != secundario[0]
    marcar("#a")
    assert estilo("#abrir") == primario
    assert estilo("#trajeto")[0] == primario[0]
    assert estilo("#trajeto")[1:] == secundario[1:]
    marcar("#b")
    for botao, titulo in [("#abrir", "Passagem demonstrativa"), ("#trajeto", "Da entrada ao Cais 3")]:
        if not toque:
            tecla("Tab")
            expect(item(botao)).to_be_focused()
            expect(item(botao)).to_have_css("outline-style", "solid")
        acionar(botao)
        expect(item(botao)).to_have_attribute("aria-expanded", "true")
        expect(item("#titulo")).to_be_focused()
        expect(item("#titulo")).to_have_text(titulo)
        conferir_largura()
        acionar("#voltar")
        expect(item(botao)).to_be_focused()
        expect(item(botao)).to_have_attribute("aria-expanded", "false")
        expect(item("#detalhe")).to_be_hidden()
    acionar("summary")
    expect(item("#resposta p")).to_be_visible()
    acionar('[data-valor="335"]')
    medir(335)
    expect(item("#formula")).to_contain_text("143,5")
    if toque:
        acionar('[data-valor="336"]')
    else:
        item("#largura").focus()
        tecla("ArrowRight")
    medir(336)
    for tecla_limite, valor in [("Home", 288), ("End", 416)]:
        item("#largura").focus()
        tecla(tecla_limite)
        medir(valor)
    acionar("#restaurar")
    expect(item("#escala")).to_be_focused()
    expect(item("#escala")).to_be_checked()
    expect(item("#a")).to_be_checked()
    expect(item("#resposta p")).to_be_hidden()
    medir(320)
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · horários, botões, foco, retorno, empilhamento e cinco larguras conferidos")
    pagina.close()


if __name__ == "__main__":
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(channel="chrome")
        print("Chrome", navegador.version)
        for largura in (1280, 390, 320):
            testar(navegador, largura)
        pagina = navegador.new_page(java_script_enabled=False, offline=True)
        pagina.goto(PAGINA)
        expect(pagina.get_by_role("heading", name="Bilhete no papel")).to_be_visible()
        expect(pagina.get_by_role("heading", name="Largura no papel")).to_be_visible()
        expect(pagina.locator("#laboratorio")).to_be_hidden()
        print("Atividade da travessia sem JavaScript conferida")
        navegador.close()
