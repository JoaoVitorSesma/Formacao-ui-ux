"""Confere o editor da visita, as saídas, a falha e o histórico em Chrome offline."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/10-editar-evento.html").as_uri()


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

    def conferir_largura():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        for dialogo in item("dialog[open]").all():
            assert dialogo.evaluate("e => e.scrollWidth <= e.clientWidth"), largura

    def acionar(seletor):
        alvo = item(seletor)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Enter")

    def marcar(seletor):
        alvo = item(seletor)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Space")

    def abrir():
        acionar("#editar")
        expect(item("#editor")).to_be_visible()
        expect(item("#confirmar")).to_be_hidden()
        conferir_largura()

    def resultado(hora):
        expect(item("#editor")).to_be_hidden()
        expect(item("#confirmar")).to_be_hidden()
        expect(item("#salvo")).to_have_text(hora)
        expect(item("#editar")).to_be_focused()
        conferir_largura()

    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
    conferir_largura()
    expect(item("#historico li")).to_have_count(0)
    expect(item("#salvo")).to_have_text("19h00")
    if not toque:
        tecla("Tab")
        expect(item("#editar")).to_be_focused()
    abrir()
    expect(item("#hora00")).to_be_focused()
    if toque:
        marcar("#hora30")
    else:
        tecla("ArrowRight")
        tecla("Tab")
        expect(item("#cancelar")).to_be_focused()
        tecla("Tab")
        expect(item("#salvar")).to_be_focused()
        tecla("Tab")
        expect(item("#gesto")).to_be_focused()
    expect(item("#hora30")).to_be_checked()
    acionar("#gesto")
    expect(item("#continuar")).to_be_focused()
    expect(item("#aviso")).to_contain_text("19h30")
    conferir_largura()
    acionar("#continuar")
    expect(item("#gesto")).to_be_focused()
    expect(item("#hora30")).to_be_checked()
    expect(item("#salvo")).to_have_text("19h00")
    if not toque:
        tecla("Escape")
        expect(item("#continuar")).to_be_focused()
        tecla("Escape")
        expect(item("#confirmar")).to_be_hidden()
        expect(item("#gesto")).to_be_focused()
        expect(item("#hora30")).to_be_checked()
    acionar("#cancelar")
    expect(item("#continuar")).to_be_focused()
    acionar("#descartar")
    resultado("19h00")
    expect(item("#historico li").last).to_contain_text("Alterações descartadas")
    abrir()
    expect(item("#hora00")).to_be_checked()
    marcar("#hora30")
    marcar("#hora00")
    acionar("#cancelar")
    resultado("19h00")
    abrir()
    acionar("#gesto")
    resultado("19h00")

    marcar("#falha")
    abrir()
    acionar("#salvar")
    resultado("19h00")
    expect(item("#falha")).to_be_checked()
    abrir()
    marcar("#hora30")
    acionar("#salvar")
    expect(item("#erro")).to_contain_text("Horário não salvo")
    expect(item("#resumo")).to_have_text("No roteiro 19h00 · Em edição 19h30")
    expect(item("#salvar")).to_have_text("Tentar novamente")
    expect(item("#salvar")).to_be_focused()
    expect(item("#falha")).not_to_be_checked()
    conferir_largura()
    acionar("#cancelar")
    expect(item("#confirmar")).to_be_visible()
    acionar("#continuar")
    expect(item("#cancelar")).to_be_focused()
    acionar("#salvar")
    resultado("19h30")
    abrir()
    expect(item("#hora30")).to_be_checked()
    expect(item("#erro")).to_be_empty()
    expect(item("#salvar")).to_have_text("Salvar")
    if toque:
        acionar("#cancelar")
    else:
        tecla("Escape")
    resultado("19h30")
    expect(item("#historico li")).to_have_count(12)
    expect(item("#historico li").last).to_contain_text("Roteiro 19h30 · Editor fechado")
    acionar("#restaurar")
    resultado("19h00")
    expect(item("#historico li")).to_have_count(0)
    expect(item("#vazio")).to_be_visible()
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · edição, saídas, foco, descarte, falha, recuperação e histórico conferidos")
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
        print("Atividade do evento sem JavaScript conferida")
        navegador.close()
