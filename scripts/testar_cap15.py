"""Testa a grade e a seleção de uma visita no laboratório 15."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/15-jardim.html").as_uri()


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
    radios = pagina.get_by_role("radio")
    expect(radios).to_have_count(6)
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")

    def acionar(seletor):
        alvo = item(seletor)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Space" if alvo.evaluate("e => e.type === 'checkbox'") else "Enter")

    def conferir_grade():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        for caixa in item("#estudo, #janela, #lista, #grade, .visita, #barra").all():
            assert caixa.evaluate("e => e.scrollWidth <= e.clientWidth"), largura
        dados = item("#grade").evaluate("""e => {
            const largura = e.getBoundingClientRect().width;
            const raiz = parseFloat(getComputedStyle(document.documentElement).fontSize);
            const minimo = raiz * (document.querySelector('#grande').checked ? 19 : 9.5);
            const colunas = getComputedStyle(e).gridTemplateColumns.split(' ').length;
            const cartao = e.firstElementChild.getBoundingClientRect().width;
            return {largura, minimo, colunas, cartao};
        }""")
        n = 2 if dados["largura"] >= 44 + 2 * dados["minimo"] else 1
        assert dados["colunas"] == n, dados
        assert abs(dados["cartao"] * n + 32 + 12 * (n - 1) - dados["largura"]) < .1, dados
        expect(item("#medidas")).to_contain_text(f"{n} coluna")
        return dados

    def conferir_ultima():
        expect(radios.last).to_be_checked()
        expect(radios.last).to_have_accessible_name("16h30 Portão Sul")
        pagina.wait_for_function("""() => {
            const rect = sel => document.querySelector(sel).getBoundingClientRect();
            const ultima = rect('.visita:last-child'), lista = rect('#lista');
            return ultima.top >= lista.top - .5 && ultima.bottom <= lista.bottom + .5
                && lista.bottom <= rect('#barra').top + .5;
        }""", timeout=3000)

    expect(radios.first).to_be_checked()
    inicial = conferir_grade()
    if not toque:
        # Compense barras de rolagem que ocupem espaço na janela.
        perda = round(360 - inicial["largura"])
        item("#largura").focus()
        tecla("Home")
        for _ in range(347 + perda - 320):
            tecla("ArrowRight")
        assert conferir_grade()["largura"] == 347
        tecla("ArrowRight")
        assert conferir_grade()["largura"] == 348
        for seletor in ("#baixa", "#grande", "#segura", "#restaurar"):
            tecla("Tab")
            expect(item(seletor)).to_be_focused()
        tecla("Tab")
        for i, hora in enumerate(("9h", "10h30", "12h", "13h30", "15h", "16h30")):
            if i:
                tecla("ArrowRight")
            expect(radios.nth(i)).to_be_focused()
            expect(radios.nth(i)).to_be_checked()
            expect(radios.nth(i)).to_have_value(hora)
        conferir_ultima()
        tecla("Tab")
        expect(item("#adicionar")).to_be_focused()
        tecla("Shift+Tab")
        expect(radios.last).to_be_focused()
    else:
        item(".visita").last.tap()
    conferir_ultima()
    altura = item("#lista").evaluate("e => e.clientHeight")
    acionar("#baixa")
    assert item("#lista").evaluate("e => e.clientHeight") < altura
    conferir_ultima()
    assert item("#faixa").bounding_box()["height"] == 20
    acionar("#segura")
    expect(item("#faixa")).to_be_hidden()
    conferir_ultima()
    if largura != 320:
        acionar("#grande")
        assert conferir_grade()["colunas"] == 1
        conferir_ultima()
    if largura == 390:
        pagina.set_viewport_size({"width": 844, "height": 390})
        conferir_grade()
        conferir_ultima()
        pagina.set_viewport_size({"width": largura, "height": 900})
        conferir_ultima()
    conferir_grade()
    acionar("#adicionar")
    expect(item("#resposta")).to_have_text("Visita adicionada ao roteiro simulado · 16h30 · Portão Sul")
    conferir_grade()
    acionar("#restaurar")
    expect(item("#largura")).to_be_focused()
    expect(item("#largura")).to_have_value("360")
    expect(item("#baixa")).not_to_be_checked()
    expect(item("#grande")).not_to_be_checked()
    expect(item("#segura")).to_be_checked()
    expect(item("#resposta")).to_be_empty()
    expect(radios.first).to_be_checked()
    assert item("#lista").evaluate("e => e.scrollTop") == 0
    assert conferir_grade() == inicial
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · grade, última visita, texto, rolagem, confirmação e restauração conferidos")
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
        print("Agenda sem JavaScript conferida")
        navegador.close()
