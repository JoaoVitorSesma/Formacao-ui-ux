"""Confere a anotação do armário, o foco e as medidas da grade em Chrome offline."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/07-armario.html").as_uri()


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
    grade = item("#grade")
    salvo = item("#salvo")
    escolha = item("#escolha")
    salvar = item("#salvar")
    portas = grade.get_by_role("radio")

    def porta(codigo):
        return grade.get_by_role("radio", name=codigo, exact=True)

    def estado(gravado, selecionado):
        expect(salvo).to_have_text(gravado)
        expect(escolha).to_have_text(selecionado)
        expect(porta(selecionado)).to_be_checked()
        expect(item("#grade input:checked")).to_have_count(1)
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura

    def acionar(seletor):
        if toque:
            item(seletor).tap()
        else:
            item(seletor).press("Space")

    def conferir_grade(colunas=None, tamanho=None):
        # A região medida é o próprio input, que se estende sobre todo o rótulo.
        caixas = portas.evaluate_all("""lista => lista.map(el => {
            const r = el.getBoundingClientRect(), texto = el.nextElementSibling;
            return [r.left, r.top, r.width, r.height, texto.scrollWidth - texto.clientWidth];
        })""")
        assert len(caixas) == 6
        n = sum(c[1] == caixas[0][1] for c in caixas)
        assert 1 <= n <= 3
        if colunas:
            assert n == colunas, caixas
        for i, (x, y, w, h, excesso) in enumerate(caixas):
            assert min(w, h) >= 48 and excesso <= 1, caixas
            if tamanho:
                assert abs(w - tamanho) < .1 and abs(h - 48) < .1, caixas
            if i % n:
                anterior = caixas[i-1]
                assert abs(x - anterior[0] - anterior[2] - 12) < .1, caixas
            if i >= n:
                acima = caixas[i-n]
                assert abs(y - acima[1] - acima[3] - 12) < .1, caixas
        expect(item("#medidas")).to_contain_text(f"{n} coluna")
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth")

    def circulos(vao, resultado):
        item("#vao").select_option(str(vao))
        expect(item("#conta")).to_contain_text(resultado)
        medidas = item("#circulos circle").evaluate_all("""itens => itens.map(c =>
          [c.transform.baseVal.getItem(0).matrix.e, c.r.baseVal.value])""")
        assert medidas == [[38 - (20+vao)/2, 12], [38 + (20+vao)/2, 12]]
        assert item("#circulos rect").evaluate_all(
            "itens => itens.every(r => r.width.baseVal.value === 20 && r.height.baseVal.value === 20)")

    estado("B12", "B12")
    conferir_grade()
    if toque:
        porta("B15").tap()
    else:
        tecla("Tab")
        expect(porta("B12")).to_be_focused()
        for codigo in ("B13", "B14", "B15"):
            tecla("ArrowRight")
            estado("B12", codigo)
            expect(porta(codigo)).to_be_focused()
        assert porta("B15").evaluate("el => parseFloat(getComputedStyle(el.nextElementSibling).outlineWidth) >= 2")
        tecla("Tab")
        expect(salvar).to_be_focused()
        porta("B16").hover()
        expect(salvar).to_be_focused()
        expect(item(".porta:hover span")).to_have_css("text-decoration-line", "underline")
        tecla("Shift+Tab")
        expect(porta("B15")).to_be_focused()
    estado("B12", "B15")
    acionar("#parar")
    expect(grade).to_be_hidden()
    expect(item("#retomar")).to_be_focused()
    acionar("#retomar")
    expect(porta("B15")).to_be_focused()
    estado("B12", "B15")
    if toque:
        acionar("#salvar")
    else:
        salvar.scroll_into_view_if_needed()
        b = salvar.bounding_box()
        pagina.mouse.move(b["x"] + b["width"]/2, b["y"] + b["height"]/2)
        pagina.mouse.down()
        estado("B12", "B15")
        pagina.mouse.move(5, b["y"] + b["height"]/2, steps=5)
        pagina.mouse.up()
        estado("B12", "B15")
        expect(salvar).to_be_focused()
        salvar.click()
    estado("B15", "B15")
    expect(item("#aviso")).to_have_text("Anotação salva. Armário B15.")
    acionar("#salvar")
    expect(item("#aviso")).to_contain_text("Sem alteração")
    if not toque:
        tecla("Shift+Tab")
        tecla("ArrowRight")
        estado("B15", "B16")
        tecla("Tab")
        expect(salvar).to_be_focused()
        tecla("Space")
        estado("B16", "B16")
    for util, colunas, alvo in [(240, 3, 72), (216, 3, 64), (156, 2, 72)]:
        item("#largura").select_option(f"{util}px")
        conferir_grade(colunas, alvo)
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
        conferir_grade(1)
        porta("B11").tap()
        estado("B15", "B11")
        acionar("#parar")
        acionar("#retomar")
        estado("B15", "B11")
        acionar("#salvar")
        estado("B11", "B11")
    circulos(2, "Sobreposição de 2 px")
    circulos(8, "Folga de 4 px")
    acionar("#parar")
    acionar("#restaurar")
    estado("B12", "B12")
    expect(porta("B12")).to_be_focused()
    expect(item("#largura")).to_have_value("auto")
    expect(item("#vao")).to_have_value("2")
    conferir_grade()
    assert pagina.evaluate("document.getAnimations().length === 0")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · escolha, pausa, foco, gravação, três larguras e dois espaçamentos conferidos")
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
        expect(pagina.get_by_role("heading", name="Espaçamento no papel")).to_be_visible()
        expect(pagina.locator("#laboratorio")).to_be_hidden()
        print("Atividade do armário sem JavaScript conferida")
        navegador.close()
