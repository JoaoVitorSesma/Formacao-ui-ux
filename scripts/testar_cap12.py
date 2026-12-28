"""Testa a escolha, a identidade do ingresso e a recuperação da cópia no laboratório 12."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/12-ingressos.html").as_uri()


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

    def conferir_largura():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        for caixa in item("#painel, .linha:visible, .bilhete:visible, dl:visible").all():
            assert caixa.evaluate("e => e.scrollWidth <= e.clientWidth"), largura

    def acionar(seletor):
        alvo = item(seletor)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Space" if alvo.evaluate("e => e.tagName === 'INPUT'") else "Enter")

    def inicio():
        expect(item("#a")).to_be_checked()
        for nome in ("#inverter", "#sem"):
            expect(item(nome)).not_to_be_checked()
        expect(item("#registro")).to_be_hidden()
        expect(item("#lista button")).to_have_count(0)
        expect(item("#final")).to_be_empty()
        conferir_largura()

    def iniciar(rotulos):
        acionar("#iniciar")
        expect(item("#titulo")).to_be_focused()
        expect(item("#registro")).to_be_hidden()
        expect(item(".linha small")).to_have_text(rotulos)
        for linha, rotulo in zip(item(".linha").all(), rotulos):
            expect(linha).to_have_accessible_name("Oficina de azulejos " + rotulo)
        conferir_largura()

    def apresentar(ref, fim):
        expect(item("#referencia")).to_have_text(ref)
        conferir_largura()
        acionar("#apresentar")
        expect(item("#resultado")).to_be_focused()
        expect(item("#final")).to_have_text(fim)
        conferir_largura()

    inicio()
    if not toque:
        tecla("Tab")
        expect(item("#a")).to_be_focused()
    iniciar(["Sala Mar", "Sala Sol"])
    if not toque:
        tecla("Tab")
        expect(item("#mar")).to_be_focused()
    acionar("#mar")
    expect(item("#oficina")).to_be_focused()
    expect(item("#referencia")).to_have_text("R41")
    acionar("#voltar")
    expect(item("#mar")).to_be_focused()
    acionar("#sol")
    apresentar("K82", "15h · K82")
    expect(item("#primeira")).to_have_text("10h · Sala Mar")
    expect(item("#voltas")).to_have_text("1")
    expect(item("#bloqueios")).to_have_text("0")

    acionar("#nova")
    if toque:
        acionar("#b")
    else:
        expect(item("#a")).to_be_focused()
        tecla("ArrowRight")
    expect(item("#b")).to_be_checked()
    acionar("#inverter")
    ordem = ["15h · Sala Sol", "10h · Sala Mar"]
    iniciar(ordem)
    acionar("#sol")
    expect(item("#referencia")).to_have_text("K82")
    acionar("#voltar")
    expect(item("#sol")).to_be_focused()
    acionar("#mar")
    apresentar("R41", "10h · R41")
    expect(item("#desfecho")).to_contain_text("A tarefa pedia o das 15h")
    expect(item("#primeira")).to_have_text("15h · Sala Sol")
    expect(item("#ordem")).to_have_text("Sol e Mar")

    acionar("#nova")
    acionar("#sem")
    iniciar(ordem)
    acionar("#sol")
    expect(item("#situacao")).to_contain_text("Sem cópia")
    expect(item("#referencia")).to_be_empty()
    expect(item("#apresentar")).to_be_hidden()
    expect(item("#baixar")).to_be_hidden()
    conferir_largura()
    acionar("#voltar")
    expect(item("#sol")).to_be_focused()
    acionar("#mar")
    expect(item("#referencia")).to_have_text("R41")
    acionar("#voltar")
    expect(item("#mar")).to_be_focused()
    acionar("#sol")
    expect(item("#referencia")).to_be_empty()
    acionar("#conectar")
    expect(item("#baixar")).to_be_focused()
    expect(item("#documento")).to_be_hidden()
    expect(item("#apresentar")).to_be_hidden()
    conferir_largura()
    acionar("#baixar")
    expect(item("#apresentar")).to_be_focused()
    expect(item("#situacao")).to_contain_text("Cópia disponível")
    acionar("#voltar")
    acionar("#sol")
    apresentar("K82", "15h · K82")
    expect(item("#copias")).to_have_text("Só a das 10h")
    expect(item("#bloqueios")).to_have_text("2")
    expect(item("#voltas")).to_have_text("3")
    expect(item("#download")).to_have_text("Sim")

    acionar("#nova")
    iniciar(ordem)
    acionar("#sol")
    expect(item("#conectar")).to_be_visible()
    acionar("#encerrar")
    expect(item("#final")).to_have_text("Nenhuma")
    expect(item("#download")).to_have_text("Não")
    expect(item("#bloqueios")).to_have_text("1")
    acionar("#restaurar")
    inicio()
    iniciar(["Sala Mar", "Sala Sol"])
    acionar("#encerrar")
    expect(item("#primeira")).to_have_text("Nenhuma")
    acionar("#nova")
    iniciar(["Sala Mar", "Sala Sol"])
    acionar("#sol")
    expect(item("#referencia")).to_have_text("K82")
    acionar("#restaurar")
    inicio()
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · listas, retorno, bloqueio, download simulado, apresentação e saída conferidos")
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
        expect(pagina.locator("#painel")).to_be_hidden()
        print("Atividade da oficina sem JavaScript conferida")
        navegador.close()
