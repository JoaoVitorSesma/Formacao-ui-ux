"""Confere edição, foco, preferências de aparência e cinco quadros do laboratório 20."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

RAIZ = Path(__file__).resolve().parents[1]
PAGINA = (RAIZ / "laboratorio/20-aparencia.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 920}, has_touch=toque,
                             color_scheme="light", reduced_motion="reduce", locale="pt-BR", offline=True)
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    item, tecla = pagina.locator, pagina.keyboard.press

    def acionar(alvo):
        if isinstance(alvo, str):
            alvo = item(alvo)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Space" if alvo.evaluate("el => el.tagName === 'INPUT'") else "Enter")

    def cabe():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        falhas = pagina.locator("button:visible, label:visible").evaluate_all("""
          els => els.filter(e => e.scrollWidth > e.clientWidth + 1 || e.offsetHeight < 44)
            .map(e => [e.id || e.textContent.trim(), e.scrollWidth, e.clientWidth, e.offsetHeight])
        """)
        assert not falhas, (largura, falhas)

    def agenda(salva, escolha):
        expect(item("#resumo")).to_have_text(f"No roteiro · {salva} / Seleção · {escolha}")
        expect(item("#horaMapa")).to_have_text(salva)
        expect(item('.horas [aria-pressed="true"]')).to_have_attribute("value", escolha)
        expect(item(".horas .gravada")).to_have_attribute("value", salva)

    def caso(numero):
        expect(item("#caso")).to_contain_text(f"Caso {numero} de 8")

    if largura == 320:
        pagina.evaluate("document.documentElement.style.fontSize = '200%'")
    cabe()
    caso(1)
    agenda("16h30", "17h")
    expect(item("#tocar")).to_be_disabled()
    acionar("#neutra")
    if not toque:
        item("#h17").focus()
        tecla("Tab")
        expect(item("#h1730")).to_be_focused()
        expect(item("#h1730")).to_have_css("outline-style", "dashed")
        expect(item("#h1730")).to_contain_text("Com vagas")
        agenda("16h30", "17h")
        tecla("Tab")
        expect(item("#revisar")).to_be_focused()
    acionar("#revisar")
    expect(item("#cancelar")).to_be_focused()
    cabe()
    pagina.emulate_media(color_scheme="dark", reduced_motion="reduce")
    caso(5)
    expect(item("#folha")).to_be_visible()
    expect(item("#cancelar")).to_be_focused()
    acionar("#alternar")
    caso(1)
    expect(item("#tema")).to_have_value("clara")
    expect(item("#pergunta")).to_have_text("Salvar 17h no roteiro?")
    expect(item("#anterior")).to_contain_text("16h30")
    acionar("#cancelar")
    expect(item("#revisar")).to_be_focused()
    agenda("16h30", "17h")
    if not toque:
        acionar("#revisar")
        tecla("Escape")
        expect(item("#revisar")).to_be_focused()
        agenda("16h30", "17h")
    acionar("#revisar")
    acionar("#salvar")
    expect(item("#revisar")).to_be_focused()
    agenda("17h", "17h")
    expect(item("#aviso")).to_contain_text("17h salvo")
    expect(item("#lotar")).to_be_disabled()
    acionar("#revisar")
    expect(item("#folha")).to_be_hidden()
    expect(item("#aviso")).to_contain_text("já está no roteiro")

    acionar("#restaurar")
    expect(item("#tema")).to_be_focused()
    expect(item("#tema")).to_have_value("sistema")
    caso(5)
    acionar("#lotar")
    acionar("#revisar")
    acionar("#salvar")
    agenda("16h30", "16h30")
    expect(item("#h17")).to_be_disabled()
    expect(item("#aviso")).to_contain_text("17h lotado")
    pagina.emulate_media(color_scheme="light", reduced_motion="reduce")
    caso(1)
    expect(item("#aviso")).to_contain_text("16h30 continua")
    expect(item("#h17")).to_be_disabled()
    acionar("#h1730")
    acionar("#revisar")
    acionar("#salvar")
    agenda("17h30", "17h30")
    expect(item("#h17")).to_be_disabled()
    cabe()

    acionar("#restaurar")
    expect(item("#h17")).to_be_enabled()
    expect(item("#lotar")).not_to_be_checked()
    for inicio, tema in [(1, "clara"), (5, "escura")]:
        item("#tema").select_option(tema)
        caso(inicio)
        expect(item("#placa")).to_have_css("background-color", "rgba(16, 27, 49, 0.82)")
        acionar("#contraste")
        caso(inicio + 1)
        expect(item("#placa")).to_have_css("border-top-color", "rgb(255, 255, 255)")
        acionar("#opaca")
        caso(inicio + 3)
        expect(item("#placa")).to_have_css("background-color", "rgb(16, 27, 49)")
        acionar("#contraste")
        caso(inicio + 2)
        acionar("#opaca")
        agenda("16h30", "17h")
    item("#tempo").focus()
    for ponto in range(0, 101, 25):
        if ponto:
            tecla("ArrowRight")
        expect(item("#quadro")).to_have_text(f"{ponto}%")
        expect(item("#razaoB")).to_have_text("21:1")
        if ponto == 50:
            expect(item("#razaoA")).to_have_text("1:1")
            expect(item("#gradual")).to_have_css("color", "rgb(128, 128, 128)")
            expect(item("#gradual")).to_have_css("background-color", "rgb(128, 128, 128)")
    acionar("#inicio")
    expect(item("#quadro")).to_have_text("0%")
    expect(item("#razaoA")).to_have_text("21:1")
    if not toque:
        pagina.emulate_media(color_scheme="light", reduced_motion="no-preference")
        expect(item("#tocar")).to_be_enabled()
        acionar("#tocar")
        pagina.wait_for_function("document.querySelector('#tempo').valueAsNumber > 0")
        acionar("#tocar")
        expect(item("#tocar")).to_have_text("Reproduzir")
        acionar("#tocar")
        pagina.emulate_media(color_scheme="dark", reduced_motion="reduce")
        expect(item("#tocar")).to_be_disabled()
        parado = item("#tempo").input_value()
        pagina.wait_for_timeout(750)
        expect(item("#tempo")).to_have_value(parado)
        pagina.emulate_media(color_scheme="light", reduced_motion="no-preference")
        expect(item("#tocar")).to_be_enabled()
        acionar("#tocar")
        acionar("#reduzir")
        expect(item("#tocar")).to_be_disabled()
        acionar("#reduzir")
        acionar("#inicio")
        acionar("#tocar")
        expect(item("#quadro")).to_have_text("100%")
        expect(item("#tocar")).to_have_text("Reproduzir")
        acionar("#tocar")
        acionar("#restaurar")
        expect(item("#quadro")).to_have_text("0%")
        pagina.emulate_media(forced_colors="active", reduced_motion="reduce")
        expect(item("#h17")).to_have_css("border-top-style", "double")
        acionar("#h1730")
        agenda("16h30", "17h30")
        acionar("#restaurar")
    cabe()
    agenda("16h30", "17h")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · aparências, confirmação, lotação, oito casos e cinco quadros conferidos")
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
        print("Alternativa em papel sem JavaScript conferida")
        navegador.close()
