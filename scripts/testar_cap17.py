"""Confere os cálculos, a seleção e a recuperação da visita do capítulo 17."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/17-cores-e-contraste.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 920}, has_touch=toque,
                             reduced_motion="reduce", locale="pt-BR", offline=True)
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    item = pagina.locator
    tecla = pagina.keyboard.press
    tinta, fundo = item("#tinta"), item("#base")
    cedo, tarde = item(".opcao").first, item(".opcao").last
    resposta, roteiro = item("#resposta"), item("#roteiro")

    def acionar(alvo):
        if isinstance(alvo, str):
            alvo = item(alvo)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Space" if alvo.evaluate("e => e.type === 'checkbox'") else "Enter")

    def cabe():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        for bloco in item(".folha, #amostra, #avisos, button, dl, .campos").all():
            assert bloco.evaluate("e => e.scrollWidth <= e.clientWidth + 1"), bloco

    def ratio(valor, comum, marca, alto):
        expect(item("#razao")).to_have_text(valor + " para 1")
        for campo, ok in (("comum", comum), ("marca", marca), ("grande", marca), ("ampliado", alto)):
            expect(item("#" + campo)).to_have_text("Atinge" if ok else "Abaixo")

    def inicio():
        ratio("4,4781", False, True, False)
        expect(tinta).to_have_value("#777777")
        expect(fundo).to_have_value("#FFFFFF")
        expect(item("#semcor")).not_to_be_checked()
        expect(item("#falha")).not_to_be_checked()
        expect(roteiro).to_contain_text("vazio")
        for b in (cedo, tarde):
            expect(b).to_be_enabled()
            expect(b).to_have_attribute("aria-pressed", "false")
            expect(b).to_have_accessible_description("Com vagas")
        cabe()

    inicio()
    expect(cedo).to_have_accessible_name("16h30")
    expect(tarde).to_have_accessible_name("17h")
    tinta.fill("#767676")
    acionar("button[type=submit]")
    ratio("4,5422", True, True, False)
    acionar("#inverter")
    ratio("4,5422", True, True, False)
    expect(fundo).to_have_value("#767676")
    expect(item("#amostra")).to_have_css("background-color", "rgb(118, 118, 118)")
    fundo.fill("#1234GG")
    acionar("#inverter")
    expect(fundo).to_be_focused()
    expect(fundo).to_have_attribute("aria-invalid", "true")
    expect(item("#erro")).to_contain_text("Fundo")
    ratio("4,5422", True, True, False)
    cabe()
    for i, valor in enumerate(("7,4336", "11,4594", "13,4071", "17,1687")):
        acionar(item("#pares button").nth(i))
        expect(item("#erro")).to_be_empty()
        ratio(valor, True, True, True)
    tinta.fill("#116054")
    acionar("button[type=submit]")
    ratio("2,3096", False, False, False)
    fundo.fill("#83ccb6")
    acionar("button[type=submit]")
    ratio("3,9921", False, True, False)
    expect(fundo).to_have_value("#83CCB6")
    for cor, valor, ok in (("#000000", "21,0000", True), ("#FFFFFF", "1,0000", False)):
        tinta.fill(cor)
        fundo.fill("#FFFFFF")
        acionar("button[type=submit]")
        ratio(valor, ok, ok, ok)
    acionar("#restaurar")
    expect(tinta).to_be_focused()
    inicio()
    acionar("#salvar")
    expect(resposta).to_contain_text("Escolha um horário")
    acionar(cedo)
    if not toque:
        tecla("Tab")
        expect(tarde).to_be_focused()
        expect(tarde).to_have_css("outline-style", "solid")
    expect(cedo).to_have_attribute("aria-pressed", "true")
    expect(tarde).to_have_attribute("aria-pressed", "false")
    acionar("#semcor")
    expect(cedo).to_have_css("color", "rgb(23, 23, 23)")
    expect(cedo).to_have_accessible_description("Escolhido")
    acionar("#falha")
    acionar("#salvar")
    expect(cedo).to_be_disabled()
    expect(cedo).to_have_accessible_description("Lotado")
    expect(cedo).to_have_attribute("aria-pressed", "false")
    expect(item("#falha")).not_to_be_checked()
    expect(resposta).to_contain_text("16h30 lotou")
    expect(roteiro).to_contain_text("vazio")
    acionar(tarde)
    acionar("#salvar")
    expect(roteiro).to_contain_text("Orquídeas às 17h")
    cabe()
    acionar("#restaurar")
    inicio()
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
        cabe()
    acionar(tarde)
    acionar("#salvar")
    acionar(cedo)
    acionar("#falha")
    acionar("#salvar")
    expect(roteiro).to_contain_text("Orquídeas às 17h")
    expect(resposta).to_contain_text("16h30 lotou")
    expect(cedo).to_be_disabled()
    cabe()
    acionar("#restaurar")
    inicio()
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · contraste, campos, foco, escolha, lotação e roteiro anterior conferidos")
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
        print("Leitura do contraste sem JavaScript conferida")
        navegador.close()
