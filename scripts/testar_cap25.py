"""Confere arrasto, foco, descarte e retomada no laboratório 25."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/25-apresentacao.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 920}, has_touch=toque,
                             color_scheme="dark" if largura == 390 else "light",
                             reduced_motion="reduce" if toque else "no-preference",
                             locale="pt-BR", offline=True)
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    item, tecla = pagina.locator, pagina.keyboard.press
    if largura == 320:
        pagina.evaluate("document.documentElement.style.fontSize = '200%'")

    def acionar(alvo):
        controle = item(alvo) if isinstance(alvo, str) else alvo
        if toque:
            controle.tap()
        else:
            controle.focus()
            tecla("Space" if controle.evaluate("el => el.tagName === 'INPUT'") else "Enter")

    def cabe():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        falhas = item("dialog:visible, button:visible, .opcao:visible, summary:visible, "
                      "#conteudo:visible, textarea:visible").evaluate_all("""
            els => els.filter(el => el.scrollWidth > el.clientWidth + 1 || el.offsetHeight < 48)
                .map(el => [el.id, el.scrollWidth, el.clientWidth, el.offsetHeight])
        """)
        assert not falhas, (largura, falhas)

    cdp = pagina.context.new_cdp_session(pagina)

    def arrastar(*pontos, interromper=False):
        caixa = item("#alca").bounding_box()
        x = round(caixa["x"] + caixa["width"] / 2)
        y = round(caixa["y"] + caixa["height"] / 2)

        def dedo(tipo, posicao=None):
            pontos = [] if posicao is None else [{"x": x, "y": y + posicao}]
            cdp.send("Input.dispatchTouchEvent", {"type": tipo, "touchPoints": pontos})

        if toque:
            dedo("touchStart", 0)
            for delta in pontos:
                dedo("touchMove", delta)
            dedo("touchCancel" if interromper else "touchEnd")
        else:
            pagina.mouse.move(x, y)
            pagina.mouse.down()
            for delta in pontos:
                pagina.mouse.move(x, y + delta, steps=3)
            pagina.mouse.up()
        expect(item("#distancia")).to_have_text("Arraste aqui")

    def abrir():
        acionar("#editar")
        expect(item("#tituloEditor")).to_be_focused()
        expect(item("#altura")).to_have_text("Altura média")
        expect(item("#nota")).to_be_editable()
        expect(item("#mudanca")).to_have_text("Sem alterações.")
        cabe()

    def pergunta():
        expect(item("#pergunta")).to_be_visible()
        expect(item("#continuar")).to_be_focused()
        cabe()

    def na_agenda(texto):
        expect(item("dialog[open]")).to_have_count(0)
        expect(item("#editar")).to_be_focused()
        expect(item("#salva")).to_have_text(texto)
        expect(item("#passe")).to_contain_text("Ingresso K82")

    def iniciar(versao):
        acionar("#" + versao)
        acionar("#iniciar")
        expect(item("#enunciado")).to_be_focused()
        expect(item("#app")).to_be_hidden()
        acionar("#comecar")
        pergunta()
        expect(item("#rotulo")).to_have_text("Cancelar" if versao == "a" else "Continuar editando")
        expect(item("#copia")).to_have_text("Levar água")
        expect(item("#nota")).to_have_value("Levar água e chapéu")
        return [item(alvo).bounding_box() for alvo in ("#continuar", "#descartar")]

    def resultado(caminho, sucesso, ajuda=False):
        expect(item("#fim")).to_be_focused()
        expect(item("#caminho")).to_have_text(caminho)
        expect(item("#orientacao")).to_have_text("Com ajuda" if ajuda else "Sem ajuda")
        expect(item("#independente")).to_have_text("Sim" if sucesso else "Não")
        cabe()
        acionar("#fechar")
        expect(item("#iniciar")).to_be_focused()
        expect(item("#caminho")).to_be_empty()
        expect(item("#salva")).to_have_text("Levar água e chapéu.")

    texto = "Levar água e chapéu"
    cabe()
    abrir()
    item("#nota").fill(texto)
    item("#nota").fill("Levar água")
    acionar("#sair")
    na_agenda("Levar água")

    abrir()
    item("#nota").fill(texto)
    expect(item("#copia")).to_have_text("Levar água")
    # Casos A a F da atividade 02. O critério usa o deslocamento ao soltar.
    for pontos in ((96, 20), (71,)):
        arrastar(*pontos)
        expect(item("#pergunta")).to_be_hidden()
        expect(item("#altura")).to_have_text("Altura média")
    arrastar(72)
    pergunta()
    tecla("Tab")
    expect(item("#descartar")).to_be_focused()
    tecla("Tab")
    expect(item("#continuar")).to_be_focused()
    tecla("Shift+Tab")
    expect(item("#descartar")).to_be_focused()
    tecla("Escape")
    expect(item("#nota")).to_be_focused()
    expect(item("#nota")).to_have_value(texto)
    arrastar(-72)
    expect(item("#altura")).to_have_text("Ampliada")
    arrastar(144)
    expect(item("#altura")).to_have_text("Altura média")
    if toque:
        arrastar(120, interromper=True)
        expect(item("#altura")).to_have_text("Altura média")
    expect(item("#pergunta")).to_be_hidden()
    expect(item("#nota")).to_have_value(texto)
    acionar("#tamanho")
    expect(item("#tamanho")).to_have_text("Recolher")
    acionar("#tamanho")
    expect(item("#tamanho")).to_have_text("Ampliar")
    tecla("Escape")
    pergunta()
    tecla("Escape")
    expect(item("#nota")).to_be_focused()
    expect(item("#nota")).to_be_in_viewport()
    pagina.keyboard.insert_text(".")
    expect(item("#nota")).to_have_value(texto + ".")
    acionar("#salvar")
    na_agenda(texto + ".")

    abrir()
    item("#nota").fill("")
    acionar("#sair")
    pergunta()
    acionar("#continuar")
    expect(item("#nota")).to_be_focused()
    expect(item("#nota")).to_have_value("")
    acionar("#sair")
    acionar("#descartar")
    na_agenda(texto + ".")
    abrir()
    item("#nota").fill(texto + ".x")
    item("#nota").fill(texto + ".")
    arrastar(96)
    na_agenda(texto + ".")

    acionar("#iniciar")
    acionar("#voltar")
    expect(item("#iniciar")).to_be_focused()
    geometrias = []
    for versao in ("a", "b"):
        geometrias.append(iniciar(versao))
        acionar("#continuar")
        expect(item("#nota")).to_be_focused()
        expect(item("#nota")).to_have_value(texto)
        acionar("#ver")
        expect(item("#fimNota")).to_have_text(texto)
        resultado("Botão", True)
    assert geometrias[0] == geometrias[1], geometrias
    iniciar("b")
    tecla("Escape")
    expect(item("#nota")).to_be_focused()
    acionar("#ver")
    resultado("Escape", True)
    iniciar("a")
    acionar("#ajuda")
    expect(item("#ajuda")).to_be_disabled()
    acionar("#continuar")
    acionar("#ver")
    resultado("Botão", False, ajuda=True)
    iniciar("b")
    acionar("#descartar")
    expect(item("#fimNota")).to_have_text("Descartado")
    resultado("Descarte", False)
    iniciar("a")
    acionar("#parar")
    resultado("Interrupção", False)

    acionar("#movimento summary")
    item("#quadro").focus()
    tecla("ArrowRight")
    expect(item("#cena")).to_have_attribute("data-passo", "2" if toque else "1")
    cabe()
    if toque:
        expect(item("#tocar")).to_be_disabled()
        expect(item("#estado")).to_contain_text("Ampliada")
    else:
        acionar("#inicio")
        pagina.clock.install()
        acionar("#tocar")
        pagina.clock.fast_forward(850)
        expect(item("#quadro")).to_have_value("1")
        acionar("#tocar")
        pagina.clock.fast_forward(1700)
        expect(item("#quadro")).to_have_value("1")
        acionar("#tocar")
        pagina.emulate_media(reduced_motion="reduce")
        expect(item("#tocar")).to_be_disabled()
        expect(item("#cena")).to_have_attribute("data-passo", "2")
        pagina.emulate_media(reduced_motion="no-preference")
        expect(item("#tocar")).to_be_enabled()
        acionar("#reduzir")
        expect(item("#tocar")).to_be_disabled()
        acionar("#reduzir")
        acionar("#inicio")
        acionar("#tocar")
        pagina.clock.run_for(1800)
        expect(item("#quadro")).to_have_value("2")
        expect(item("#tocar")).to_have_text("Reproduzir")
        pagina.emulate_media(forced_colors="active")
        expect(item("#plano")).to_have_css("border-top-width", "2px")
    acionar("#restaurar")
    na_agenda("Levar água")
    expect(item("#a")).to_be_checked()
    expect(item("#quadro")).to_have_value("0")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · arrasto, alturas, foco, retomada, ajuda, descarte e movimento conferidos")
    pagina.close()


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
