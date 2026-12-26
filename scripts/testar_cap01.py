"""Confere em Chrome o fluxo de edição da visita no laboratório do capítulo 1."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/01-roteiro.html").as_uri()


def verificar_layout(pagina):
    assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), "Rolagem lateral"
    assert pagina.evaluate("document.getAnimations().length === 0")
    expect(pagina.locator(".bilhete b")).to_have_text("10h")


def testar_fluxo(chrome, largura):
    erros = []
    toque = largura < 600
    pagina = chrome.new_page(
        viewport={"width": largura, "height": 840}, has_touch=toque,
        offline=True, reduced_motion="reduce", locale="pt-BR",
    )
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.goto(PAGINA)
    hora = pagina.get_by_label("Início", exact=True)
    acao = pagina.locator("#acao")
    aviso = pagina.get_by_role("status")
    restaurar = pagina.get_by_role("button", name="Restaurar valores")
    painel = pagina.locator("#controles summary")

    def ativar(controle):
        if toque:
            controle.tap()
        else:
            controle.press("Enter")

    expect(hora).to_have_value("10h")
    expect(acao).to_have_text("Salvar")
    verificar_layout(pagina)
    if toque:
        hora.select_option(label="11h30")
    else:
        pagina.keyboard.press("Tab")
        expect(hora).to_be_focused()
        assert hora.evaluate("e => parseFloat(getComputedStyle(e).outlineWidth) >= 2")
        pagina.keyboard.press("End")
        pagina.keyboard.press("Tab")
        expect(acao).to_be_focused()
    expect(hora).to_have_value("11h30")
    ativar(acao)
    expect(acao).to_have_attribute("aria-disabled", "true")
    expect(hora).to_be_disabled()
    # Um segundo acionamento imediato também precisa ser ignorado pelo código.
    acao.dispatch_event("click")
    expect(aviso).to_contain_text("O bilhete continua às 10h")
    expect(acao).to_have_text("Ver roteiro")
    ativar(acao)
    expect(pagina.locator("#horario")).to_have_text("11h30")
    expect(aviso).to_contain_text("Os horários são diferentes")
    verificar_layout(pagina)
    ativar(acao)
    expect(hora).to_be_focused()
    expect(hora).to_have_value("11h30")

    ativar(restaurar)
    ativar(painel)
    variante = pagina.get_by_label("B · Salvar no roteiro")
    falhar = pagina.get_by_label("Simular uma falha na próxima gravação")
    if toque:
        variante.tap()
        falhar.tap()
    else:
        variante.press("Space")
        falhar.press("Space")
    ativar(painel)
    expect(acao).to_have_text("Salvar no roteiro")
    hora.select_option(label="11h30")
    ativar(acao)
    expect(acao).to_have_text("Tentar novamente")
    expect(aviso).to_contain_text("O roteiro ainda indica 10h")
    expect(hora).to_have_value("11h30")
    expect(falhar).not_to_be_checked()
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
    verificar_layout(pagina)
    ativar(acao)
    expect(acao).to_have_text("Ver roteiro")
    expect(pagina.locator("#horario")).to_have_text("11h30")
    verificar_layout(pagina)
    ativar(restaurar)
    expect(hora).to_have_value("10h")
    expect(acao).to_have_text("Salvar")
    if largura == 1280:
        # Avança além dos 900 ms para detectar retorno tardio após a restauração.
        pagina.clock.install()
        hora.select_option(label="11h30")
        ativar(acao)
        ativar(restaurar)
        pagina.clock.fast_forward(1500)
        expect(aviso).to_contain_text("Valores restaurados")
        expect(hora).to_have_value("10h")
        expect(acao).to_have_text("Salvar")
    pagina.close()
    assert not erros, erros
    print(f"{largura} px · gravação, falha, nova tentativa e restauração conferidas")


if __name__ == "__main__":
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(channel="chrome")
        print("Chrome", navegador.version)
        for largura in (1280, 390, 320):
            testar_fluxo(navegador, largura)
        pagina = navegador.new_page(offline=True, java_script_enabled=False)
        pagina.goto(PAGINA)
        expect(pagina.locator("#editor")).to_be_hidden()
        pagina.locator("#alternativa summary").click()
        expect(pagina.locator("#alternativa details p")).to_be_visible()
        print("Atividade sem JavaScript conferida")
        navegador.close()
