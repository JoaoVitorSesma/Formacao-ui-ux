"""Confere alvo, rótulo, medidas, recuperação e movimento do laboratório 18."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/18-iconografia.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 920}, has_touch=toque,
                             reduced_motion="reduce", locale="pt-BR", offline=True)
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    item, tecla = pagina.locator, pagina.keyboard.press
    medida, pino, ver = item("#largura"), item("#pino"), item("#ver")
    botao, aviso, sinal = item("#avancar"), item("#estado"), item("#sinal")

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
        for bloco in item("section, .quadro, button, label, #mapa").all():
            assert bloco.evaluate("e => e.scrollWidth <= e.clientWidth + 1"), bloco

    def geometria(px, traco):
        caixa, desenho = pino.bounding_box(), item("#pino svg").bounding_box()
        assert caixa["width"] == caixa["height"] == 44
        assert desenho["width"] == desenho["height"] == px
        recuo = (44 - px) / 2
        assert abs(desenho["x"] - caixa["x"] - recuo) < 0.1
        expect(item("#pino path")).to_have_css("stroke-width", f"{traco}px")
        expect(item("#medidas")).to_contain_text(f"{int(recuo)} px até o eixo e {int(recuo-traco/2)} px")

    def totais(n, setores, mb, dados):
        expect(item("#contagem")).to_have_text(f"{n} de 4 setores · {setores}%")
        expect(item("#dados")).to_have_text(f"{mb} de 8 MB · {dados}%")
        expect(item("#barra")).to_have_js_property("value", mb)
        expect(item("#setores .pronto")).to_have_count(n)

    def inicio():
        expect(medida).to_have_value("20")
        expect(ver).to_have_accessible_name("Ver horários")
        expect(item("#ver svg")).to_be_visible()
        for seletor in ("#agenda", "#mapa", "#sinal"):
            expect(item(seletor)).to_be_hidden()
        for opcao in item("input[type=checkbox]").all():
            expect(opcao).to_be_enabled()
            expect(opcao).not_to_be_checked()
        totais(0, 0, 0, 0)
        cabe()

    inicio()
    if not toque:
        tecla("Tab")
        expect(pino).to_be_focused()
        expect(pino).to_have_css("outline-style", "solid")
        tecla("Tab")
        expect(medida).to_be_focused()
    acionar("#guias")
    geometria(20, 2)
    medida.focus()
    for px in (24, 28):
        tecla("ArrowRight")
        geometria(px, 2)
    acionar("#peso")
    geometria(28, 4)
    acionar(pino)
    expect(item("#agenda")).to_contain_text("16h30 · Com vagas")
    expect(ver).to_have_attribute("aria-expanded", "true")
    acionar(ver)
    expect(item("#agenda")).to_be_hidden()
    acionar("#texto")
    expect(item("#ver svg")).to_be_hidden()
    expect(ver).to_have_accessible_name("Ver horários")
    acionar(ver)
    expect(item("#agenda")).to_be_visible()
    expect(pino).to_have_attribute("aria-expanded", "true")
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
        geometria(28, 4)
    cabe()
    acionar(botao)
    totais(1, 25, 1, "12,5")
    acionar(botao)
    totais(2, 50, 2, 25)
    acionar("#falha")
    acionar(botao)
    totais(2, 50, 2, 25)
    expect(aviso).to_contain_text("dois primeiros setores foram mantidos")
    expect(item("#setores .pendente")).to_have_text("3")
    expect(botao).to_have_accessible_name("Retomar no setor 3")
    if not toque:
        expect(botao).to_be_focused()
    cabe()
    acionar(botao)
    totais(3, 75, 4, 50)
    expect(item("#setores .pendente")).to_have_count(0)
    acionar(botao)
    totais(4, 100, 8, 100)
    expect(aviso).to_contain_text("Mapa disponível")
    expect(sinal).to_be_visible()
    expect(sinal).to_have_css("animation-name", "none")
    expect(botao).to_have_accessible_name("Abrir mapa")
    acionar(botao)
    expect(item("#mapa")).to_be_visible()
    expect(item("#mapa")).to_contain_text("Estufa de Orquídeas")
    expect(botao).to_have_attribute("aria-expanded", "true")
    cabe()
    acionar(botao)
    expect(item("#mapa")).to_be_hidden()

    pagina.emulate_media(reduced_motion="no-preference")
    for reduzir in (True, False):
        acionar("#restaurar")
        expect(medida).to_be_focused()
        inicio()
        if reduzir:
            acionar("#reduzir")
        for _ in range(4):
            acionar(botao)
        totais(4, 100, 8, 100)
        expect(sinal).to_have_css("animation-name", "none" if reduzir else "confirmar")
        sinal.evaluate("e => Promise.all(e.getAnimations().map(a => a.finished)).then(() => true)")
        expect(sinal).to_have_css("transform", "none")
        expect(aviso).to_contain_text("Mapa disponível")
        acionar(botao)
        expect(item("#mapa")).to_be_visible()
    acionar("#restaurar")
    inicio()
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · alvo, texto, horários, medidas, retomada, movimento e mapa conferidos")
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
        print("Leitura das medidas sem JavaScript conferida")
        navegador.close()
