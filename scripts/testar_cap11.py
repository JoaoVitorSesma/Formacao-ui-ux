"""Testa a separação entre consulta, rascunho e envio no laboratório 11."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/11-encontro.html").as_uri()
LAGO = "Encontro no Portão Lago às 18h."
SOL = "Encontro no Portão Sol às 18h."


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 900}, offline=True,
                             has_touch=toque, reduced_motion="reduce", locale="pt-BR")
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.add_init_script("""
        window.consultasReais = 0;
        for (const nome of ['getCurrentPosition', 'watchPosition']) {
            navigator.geolocation[nome] = () => { window.consultasReais++; };
        }
    """)
    pagina.goto(PAGINA)
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
    item = pagina.locator
    tecla = pagina.keyboard.press
    grupo = item("#mensagens li")

    def conferir_largura():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        for caixa in item("dialog[open], #mensagens:not(:empty)").all():
            assert caixa.evaluate("e => e.scrollWidth <= e.clientWidth"), largura

    def acionar(seletor):
        alvo = item(seletor)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Space" if seletor in ("#lago", "#sol") else "Enter")

    def revisar(texto):
        acionar("#revisar")
        expect(item("#editar")).to_be_focused()
        expect(item("#destino")).to_have_text("Grupo Trilha · 4 destinatários")
        expect(item("#convite")).to_have_text(texto)
        conferir_largura()

    def enviar(mensagens):
        acionar("#enviar")
        expect(item("#previa")).to_be_hidden()
        expect(grupo).to_have_text(mensagens)
        expect(item("#vazio")).to_be_hidden()
        expect(item("#lago")).to_be_focused()
        expect(item("#revisar")).to_be_disabled()
        conferir_largura()

    def conferir_inicio():
        expect(grupo).to_have_count(0)
        expect(item("#vazio")).to_be_visible()
        expect(item("#revisar")).to_be_disabled()
        expect(item("#apagar")).to_be_disabled()
        expect(item("#desfazer")).to_be_hidden()
        expect(item("#dica")).to_have_text("Consultas simuladas · 0")
        expect(item("#cenario")).to_have_value("negado")
        conferir_largura()

    conferir_inicio()
    if not toque:
        tecla("Tab")
        expect(item("#lago")).to_be_focused()
    acionar("#lago")
    expect(item("#dica")).to_have_text("Consultas simuladas · 0")
    revisar(LAGO)
    if toque:
        acionar("#editar")
    else:
        tecla("Escape")
    expect(item("#revisar")).to_be_focused()
    expect(grupo).to_have_count(0)

    acionar("#restaurar")
    acionar("#consultar")
    expect(item("#dica")).to_contain_text("1. Sem acesso")
    expect(item("#revisar")).to_be_disabled()
    acionar("#voltar")
    expect(item("#lago")).to_be_focused()
    acionar("#lago")
    acionar("#consultar")
    expect(item("#lago")).to_be_checked()
    revisar(LAGO)
    expect(grupo).to_have_count(0)
    enviar([LAGO])

    acionar("#sol")
    acionar("#apagar")
    expect(item("#desfazer")).to_be_focused()
    expect(item("#revisar")).to_be_disabled()
    expect(grupo).to_have_text([LAGO])
    acionar("#desfazer")
    expect(item("#revisar")).to_be_focused()
    expect(item("#sol")).to_be_checked()
    revisar(SOL)
    expect(grupo).to_have_text([LAGO])
    enviar([LAGO, SOL])

    acionar("#lago")
    acionar("#apagar")
    acionar("#sol")
    expect(item("#desfazer")).to_be_hidden()
    acionar("#restaurar")
    conferir_inicio()
    for i, (posicao, faixa, resultado) in enumerate([
        ("90", "50 a 130", "Portão Lago"), ("140", "100 a 180", "Sem indicação única"),
        ("205", "165 a 245", "Portão Sol"), ("110", "70 a 150", "Sem indicação única")
    ]):
        item("#cenario").select_option(posicao)
        expect(item("#dica")).to_contain_text(f"· {i}. Consulte")
        acionar("#consultar")
        expect(item("#dica")).to_contain_text(f"· {i + 1}. Faixa de {faixa} m")
        expect(item("#dica")).to_contain_text(resultado)
        expect(item("#revisar")).to_be_disabled()
        expect(grupo).to_have_count(0)
        conferir_largura()

    acionar("#sol")
    acionar("#apagar")
    acionar("#restaurar")
    conferir_inicio()
    assert pagina.evaluate("window.consultasReais") == 0
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · recusa, consulta, envio, desfazer, foco e ausência de GPS e rede conferidos")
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
        expect(pagina.locator("#laboratorio")).to_be_hidden()
        print("Atividade do encontro sem JavaScript conferida")
        navegador.close()
