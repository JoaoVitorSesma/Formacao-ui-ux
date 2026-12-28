"""Confere a oficina de movimento e sua correspondência com os quadros impressos."""

from pathlib import Path
from xml.etree import ElementTree

from playwright.sync_api import expect, sync_playwright

RAIZ = Path(__file__).resolve().parents[1]
PAGINA = (RAIZ / "laboratorio/estudo-movimento.html").as_uri()
SEQUENCIA = ElementTree.parse(RAIZ / "planejamento/quadros-ingresso.svg")


def conferir_quadro(pagina, indice):
    """Compara recorte, origem, legibilidade da lista e aparição do detalhe."""
    prefixo = f"passo{indice}"
    recorte = SEQUENCIA.find(f".//*[@id='{prefixo}']")[0]
    for atributo in ("width", "height"):
        expect(pagina.locator("#cena rect")).to_have_attribute(atributo, recorte.get(atributo))
    for parte in ("folha", "roteiro", "fundo", "seta", "detalhe", "voltar"):
        elemento = SEQUENCIA.find(f".//*[@id='{prefixo}-{parte}']")
        atributo = "transform" if parte == "folha" else "opacity"
        expect(pagina.locator("#cena-" + parte)).to_have_attribute(atributo, elemento.get(atributo))


def testar(navegador, largura):
    toque = largura < 600
    pagina = navegador.new_page(offline=True, has_touch=toque, locale="pt-BR",
                                 viewport={"width": largura, "height": 900},
                                 reduced_motion="no-preference")
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    item = pagina.locator
    tempo, duracao, estado = item("#tempo"), item("#duracao"), item("#estado")
    pausa, abrir, voltar = item("#pausa"), item("#abrir"), item("#voltar")

    def usar(alvo):
        if toque:
            alvo.tap()
        else:
            alvo.press("Space")

    def cabe():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        for bloco in item("section, figure, button, select, .medidas").all():
            assert bloco.evaluate("e => e.scrollWidth <= e.clientWidth + 1"), bloco

    expect(item("#ensaio")).to_be_visible()
    conferir_quadro(pagina, 0)
    cabe()
    if not toque:
        pagina.keyboard.press("Tab")
        expect(tempo).to_be_focused()
        expect(tempo).to_have_css("outline-style", "solid")
        tempo.press("ArrowRight")
        expect(tempo).to_have_value("1")
    for i in range(1, 5):
        tempo.fill(str(i * 25))
        conferir_quadro(pagina, i)
        if i == 1:
            expect(item("#medidas")).to_have_text("25% do tempo · 16% do percurso")
    expect(estado).to_contain_text("K82")
    duracao.select_option("400")
    usar(voltar)
    expect(estado).to_contain_text("entre Museu e Jardim")
    conferir_quadro(pagina, 0)

    duracao.select_option("4000")
    usar(abrir)
    pagina.wait_for_function("document.getElementById('tempo').valueAsNumber >= 5")
    usar(pausa)
    expect(pausa).to_have_text("Retomar")
    valor = int(tempo.input_value())
    assert 0 < valor < 100
    usar(pausa)
    pagina.wait_for_function("limite => document.getElementById('tempo').valueAsNumber > limite", arg=valor)
    # A inversão deve conservar a posição no instante do clique.
    assert pagina.evaluate("""() => {
        const folha = document.getElementById('cena-folha');
        const posicao = folha.getAttribute('transform');
        document.getElementById('voltar').click();
        return posicao === folha.getAttribute('transform');
    }""")
    expect(estado).to_contain_text("entre Museu e Jardim")
    conferir_quadro(pagina, 0)

    if largura == 320:
        pagina.add_style_tag(content=":root { font-size: 200% }")
    usar(item("#reduzir"))
    expect(tempo).to_be_disabled()
    expect(duracao).to_be_disabled()
    usar(abrir)
    conferir_quadro(pagina, 4)
    expect(estado).to_contain_text("K82")
    cabe()
    usar(voltar)
    conferir_quadro(pagina, 0)
    usar(item("#restaurar"))
    expect(abrir).to_be_focused()
    expect(tempo).to_be_enabled()

    tempo.fill("50")
    pagina.emulate_media(reduced_motion="reduce")
    expect(tempo).to_be_disabled()
    conferir_quadro(pagina, 4)
    usar(item("#restaurar"))
    expect(tempo).to_be_disabled()
    expect(item("#reduzir")).not_to_be_checked()
    expect(item("#preferencia")).to_contain_text("sistema")
    usar(abrir)
    expect(estado).to_contain_text("K82")
    expect(pausa).to_be_disabled()
    usar(voltar)
    conferir_quadro(pagina, 0)
    cabe()
    assert not erros, erros
    assert not rede, rede
    print(f"Oficina de movimento · {largura} px · quadros, pausa, inversão, redução e retorno conferidos")
    pagina.close()


if __name__ == "__main__":
    with sync_playwright() as playwright:
        chrome = playwright.chromium.launch(channel="chrome")
        print("Chrome", chrome.version)
        for dimensao in (1280, 390, 320):
            testar(chrome, dimensao)
        papel = chrome.new_page(offline=True, java_script_enabled=False)
        papel.goto(PAGINA)
        expect(papel.get_by_role("heading", name="Ensaio em papel")).to_be_visible()
        expect(papel.locator("#ensaio")).to_be_hidden()
        print("Oficina de movimento · alternativa sem JavaScript conferida")
        chrome.close()
