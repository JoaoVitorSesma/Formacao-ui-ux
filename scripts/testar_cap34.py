"""Confere a agenda, as estimativas e a mesma consulta sem o gráfico."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright


PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/34-informacao.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    p = chrome.new_page(viewport={"width": largura, "height": 920}, has_touch=toque,
                        color_scheme="dark" if largura == 390 else "light",
                        reduced_motion="reduce" if toque else "no-preference",
                        locale="pt-BR", offline=True)
    erros, rede = [], []
    p.set_default_timeout(5000)
    p.on("pageerror", lambda erro: erros.append(str(erro)))
    p.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    p.goto(PAGINA)
    item, tecla = p.locator, p.keyboard.press
    if largura == 320:
        p.evaluate("document.documentElement.style.fontSize = '200%'")

    def acionar(seletor):
        alvo = item(seletor)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Space" if alvo.evaluate("el => el.tagName === 'INPUT'") else "Enter")

    def cabe():
        assert p.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        falhas = item("button:visible, .opcao:visible, summary:visible").evaluate_all("""
            itens => itens.filter(e => e.scrollWidth > e.clientWidth + 1 || e.offsetHeight < 48)
                          .map(e => [e.id, e.scrollWidth, e.clientWidth, e.offsetHeight])
        """)
        assert not falhas, falhas

    def percentual(seletor, propriedade, valor):
        atual = item(seletor).evaluate("(e, prop) => parseFloat(e.style[prop])", propriedade)
        assert abs(atual - valor) < .01, (seletor, atual, valor)

    cabe()
    expect(item("#lago")).to_be_checked()
    expect(item("#saldo")).to_have_text("8 min de folga")
    expect(item("#resultado")).to_contain_text("16h47 no Portão Sul")
    expect(item("#ultima")).to_contain_text("16h43")
    expect(item("#agenda li")).to_have_count(3)
    expect(p.get_by_role("columnheader", name="Minutos")).to_be_visible()
    expect(p.get_by_role("rowheader", name="Lago")).to_be_visible()
    expect(item("#tabela tr.escolhida")).to_contain_text("16h47")
    expect(item("#tabela tr").last).to_contain_text("16h57")
    percentual("#barraLago", "width", 48)
    percentual("#barraPonte", "width", 88)
    acionar("#corte")
    percentual("#barraLago", "width", 100 * 2 / 15)
    percentual("#barraPonte", "width", 80)
    expect(item("#explicacao")).to_contain_text("seis vezes")
    expect(item("#saldo")).to_have_text("8 min de folga")
    acionar("#corte")

    if toque:
        acionar("#ponte")
    else:
        item("#lago").focus()
        tecla("ArrowRight")
        expect(item("#ponte")).to_be_focused()
        tecla("Tab")
        expect(item("#demora")).to_be_focused()
    expect(item("#saldo")).to_have_text("2 min depois do limite")
    expect(item("#ultima")).to_contain_text("16h33")
    acionar("#cinco")
    expect(item("#resultado")).to_contain_text("17h02")
    expect(item("#saldo")).to_have_text("7 min depois do limite")
    expect(item("#tabela tr.escolhida")).to_contain_text("17h02")
    expect(item("#rotuloPonte")).to_contain_text("Em uso")
    percentual("#trecho", "left", 12.5)
    percentual("#trecho", "width", 55)
    percentual("#tarde", "width", 100 * 7 / 22)
    cabe()

    acionar("#utc")
    expect(item("#hora")).to_have_text("19h40")
    expect(item("#resultado")).to_contain_text("20h02")
    expect(item("#fonte")).to_contain_text("19h30")
    expect(item("#saldo")).to_have_text("7 min depois do limite")
    acionar("#texto")
    expect(item(".visual:visible")).to_have_count(0)
    expect(item("#lista")).to_contain_text("Ponte · 22 min a pé. Chegada às 20h02")
    expect(item("#rotaTexto")).to_contain_text("Portão Sul às 20h02")
    acionar("#falha")
    if not toque:
        expect(item("#falha")).to_be_focused()
    expect(item("#saldo")).to_have_text("Chegada indisponível")
    expect(item("#ponte")).to_be_disabled()
    expect(item("#agenda")).to_contain_text("a confirmar")
    expect(item("#indisponivel")).to_contain_text("Portão Norte")
    expect(item("#comparacao")).to_be_hidden()
    expect(item("#rotaTexto")).to_be_hidden()
    cabe()
    acionar("#falha")
    expect(item("#ponte")).to_be_checked()
    expect(item("#mapa")).to_be_hidden()
    expect(item("#saldo")).to_have_text("7 min depois do limite")
    acionar("#restaurar")
    expect(item("#lago")).to_be_focused()
    expect(item("#hora")).to_have_text("16h35")
    expect(item("#mapa")).to_be_visible()
    expect(item("#corte")).not_to_be_checked()
    expect(item("#menos")).to_have_attribute("aria-disabled", "true")

    acionar("#cinco")
    for _ in range(3):
        acionar("#mais")
    expect(item("#saldo")).to_have_text("No limite")
    expect(item("#resultado")).to_contain_text("16h55")
    if toque:
        acionar("#mais")
    else:
        item("#demora").focus()
        tecla("ArrowRight")
    expect(item("#saldo")).to_have_text("1 min depois do limite")
    expect(item("#resultado")).to_contain_text("16h56")
    acionar("#menos")
    expect(item("#saldo")).to_have_text("No limite")
    p.emulate_media(forced_colors="active", reduced_motion="reduce")
    expect(item("#trecho")).to_be_visible()
    item("#demora").focus()
    tecla("End")
    expect(item("#demora")).to_have_css("outline-style", "solid")
    expect(item("#hora")).to_have_text("16h50")
    expect(item("#mais")).to_be_disabled()
    expect(item("#cinco")).to_be_disabled()
    tecla("ArrowRight")
    expect(item("#hora")).to_have_text("16h50")
    acionar("#restaurar")
    cabe()
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · rotas, relógios, barras, painel, lista, falha e recuperação conferidos")
    p.close()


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
