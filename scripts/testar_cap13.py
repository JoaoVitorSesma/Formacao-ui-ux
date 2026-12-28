"""Confere o botão, o centroide e o enquadramento do guia no laboratório 13."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/13-geometria.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 900}, offline=True,
                             has_touch=toque, reduced_motion="reduce", locale="pt-BR")
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
    item = pagina.locator
    tecla = pagina.keyboard.press

    def acionar(seletor):
        alvo = item(seletor)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Space" if seletor == "#mostrar" else "Enter")

    def conferir_largura():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        for caixa in item(".amostra, #opcoes, fieldset, #estudo").all():
            assert caixa.evaluate("e => e.scrollWidth <= e.clientWidth"), largura

    def alvos():
        caixas = item(".tocar").evaluate_all("""botoes => botoes.map(b => {
            const r = b.getBoundingClientRect();
            return [r.x + scrollX, r.y + scrollY, r.width, r.height];
        })""")
        assert len(caixas) == 2 and all(c[2:] == [48, 48] for c in caixas), caixas
        return caixas

    def conferir_estado(acao):
        for letra in ("a", "b"):
            nome = f"{acao} guia do Farol da Enseada · Versão {letra.upper()}"
            expect(item("#" + letra)).to_have_accessible_name(nome)
        esperado = "Guia em pausa" if acao == "Reproduzir" else "Reprodução simulada em curso"
        expect(item("#estado")).to_have_text(esperado)

    def conferir_posicao(d):
        for nome, delta in (("a", 0), ("b", d)):
            pontos = item(f"#{nome} polygon").evaluate(
                "p => Array.from(p.points, ponto => [ponto.x, ponto.y])")
            x = 15 + delta
            assert pontos == [[x, 12], [x, 36], [x + 18, 24]], pontos
            centro = sum(p[0] for p in pontos) / 3
            dados = item("#dados" + nome.upper())
            expect(dados).to_have_text(f"Folgas de {x} e {30-x}. Centroide em {centro:g}.")
            marca = item(f"#{nome} + svg circle:last-child")
            expect(marca).to_have_attribute("cx", f"{centro:g}")

    def conferir_quadro(modo):
        expect(item("#quadro")).to_have_attribute("preserveAspectRatio", "xMidYMid " + modo)
        # Confere a transformação do SVG renderizado, inclusive as faixas ou o corte.
        largura_svg, altura, x, y, escala = item("#quadro").evaluate("""svg => {
            const r = svg.getBoundingClientRect(), m = svg.getScreenCTM();
            return [r.width, r.height, m.e - r.x, m.f - r.y, m.a];
        }""")
        assert abs(largura_svg - altura * 2) < 0.1
        esperado = (15, 0, .75) if modo == "meet" else (0, -10, 1)
        assert all(abs(valor * 120 / largura_svg - alvo) < .1
                   for valor, alvo in zip((x, y, escala), esperado)), (modo, x, y, escala)
        expect(item("#recorte")).to_contain_text("antena aparece" if modo == "meet" else "antena ficou fora")

    def inicio():
        expect(item("#ajuste")).to_have_value("3")
        expect(item("#mostrar")).not_to_be_checked()
        expect(item("#legenda")).to_be_hidden()
        expect(item(".lupa:visible")).to_have_count(0)
        conferir_estado("Reproduzir")
        conferir_posicao(3)
        conferir_quadro("meet")
        conferir_largura()
        alvos()

    inicio()
    if not toque:
        tecla("Tab")
        expect(item("#a")).to_be_focused()
        tecla("Tab")
        expect(item("#b")).to_be_focused()
        tecla("Tab")
        expect(item("#ajuste")).to_be_focused()
    acionar("#mostrar")
    expect(item(".lupa:visible")).to_have_count(2)
    expect(item("#legenda")).to_be_visible()
    fixos = alvos()
    item("#ajuste").focus()
    tecla("Home")
    for d in range(-3, 7):
        if d > -3:
            tecla("ArrowRight")
        conferir_posicao(d)
        assert alvos() == fixos
    conferir_largura()
    if toque:
        # A borda esquerda do disco deve responder mesmo longe do glifo.
        item("#b").tap(position={"x": 5, "y": 24})
    else:
        acionar("#b")
        expect(item("#b")).to_be_focused()
    conferir_estado("Pausar")
    assert alvos() == fixos
    expect(item(".tocar polygon")).to_have_count(0)
    assert item("#a path").get_attribute("d") == item("#b path").get_attribute("d")
    item("#ajuste").focus()
    tecla("ArrowLeft")
    expect(item("#dadosB")).to_have_text("Folgas de 15 e 15. Centroide em 24.")
    assert alvos() == fixos
    acionar("#a")
    if not toque:
        expect(item("#a")).to_be_focused()
    conferir_estado("Reproduzir")
    conferir_posicao(5)
    if toque:
        acionar("#cortar")
    else:
        item("#ajustar").focus()
        tecla("ArrowRight")
    conferir_quadro("slice")
    conferir_largura()
    acionar("#a")
    acionar("#restaurar")
    expect(item("#a")).to_be_focused()
    inicio()
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · dez posições, alvos, pausa, nomes, recorte e restauração conferidos")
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
        print("Atividade do farol sem JavaScript conferida")
        navegador.close()
