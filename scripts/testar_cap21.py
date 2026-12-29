"""Verifica pistas, ajuda, interrupção, identidade e movimento no laboratório 21."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/21-conteudo.html").as_uri()
ORDEM = {
    "sala": ["10h · Sala Mar", "15h · Sala Mar", "10h · Sala Sol", "15h · Sala Sol"],
    "hora": ["10h · Sala Mar", "10h · Sala Sol", "15h · Sala Mar", "15h · Sala Sol"],
}


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 920}, has_touch=toque,
                             color_scheme="light", reduced_motion="reduce", locale="pt-BR", offline=True)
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
        falhas = item("button:visible, select:visible, label:visible").evaluate_all("""
            els => els.filter(el => el.scrollWidth > el.clientWidth + 1 || el.offsetHeight < 44)
                .map(el => [el.id, el.scrollWidth, el.clientWidth, el.offsetHeight])
        """)
        assert not falhas, (largura, falhas)

    def iniciar(lista, pista):
        expect(item("#lista")).to_be_focused()
        item("#lista").select_option(lista)
        item("#pista").select_option(pista)
        acionar("#iniciar")
        expect(item("#aviso")).to_be_focused()
        expect(item("#aviso")).to_have_text("Sala Sol" if pista == "sala" else "15h")
        expect(item("#opcoes button > span:first-child")).to_have_text(ORDEM[lista])
        expect(item("#rodada")).not_to_contain_text("K82")
        expect(item("#rodada")).not_to_contain_text("Rosácea")
        cabe()

    def sessao(nome):
        return pagina.get_by_role("button", name=nome, exact=True)

    def restaurar():
        acionar("#restaurar")
        expect(item("#lista")).to_be_focused()
        expect(item("#lista")).to_have_value("sala")
        expect(item("#pista")).to_have_value("sala")
        for campo in ("indicacao", "primeira", "fim", "aberto", "dados", "ordem", "opcoes"):
            expect(item("#" + campo)).to_be_empty()

    cabe()
    for lista in ORDEM:
        for pista, nome, codigo in (("sala", "10h · Sala Sol", "S24"), ("hora", "15h · Sala Mar", "M63")):
            iniciar(lista, pista)
            acionar(sessao(nome))
            expect(item("#aviso")).to_be_focused()
            expect(item("#aviso")).to_have_text("Sala Sol · 15h")
            expect(item("#ingresso")).to_be_hidden()
            expect(item("#rodada")).not_to_contain_text("K82")
            acionar(sessao("15h · Sala Sol"))
            expect(item("#acerto")).to_be_focused()
            expect(item("#indicacao")).to_have_text(f"{codigo} · {nome} · compatível sem ajuda")
            expect(item("#primeira")).to_have_text("K82 · 15h · Sala Sol · correta sem ajuda")
            expect(item("#fim")).to_have_text("Acerto direto sem ajuda · Aberturas (1) · K82")
            restaurar()

    iniciar("sala", "sala")
    acionar("#encerrar")
    expect(item("#indicacao")).to_have_text("Sem indicação")
    expect(item("#primeira")).to_contain_text("segunda pista não foi apresentada")
    expect(item("#fim")).to_have_text("Interrupção sem ajuda · Aberturas (0)")
    restaurar()
    iniciar("sala", "sala")
    acionar(sessao("10h · Sala Sol"))
    acionar("#encerrar")
    expect(item("#indicacao")).to_contain_text("S24 · 10h · Sala Sol · compatível")
    expect(item("#primeira")).to_have_text("Nenhum ingresso aberto")
    expect(item("#fim")).to_have_text("Interrupção sem ajuda · Aberturas (0)")
    restaurar()

    iniciar("hora", "hora")
    acionar("#ajuda")
    expect(item("#ajuda")).to_be_disabled()
    acionar(sessao("10h · Sala Mar"))
    acionar(sessao("15h · Sala Mar"))
    acionar("#voltar")
    acionar("#encerrar")
    expect(item("#indicacao")).to_contain_text("incompatível com ajuda")
    expect(item("#primeira")).to_contain_text("incorreta com ajuda")
    expect(item("#fim")).to_have_text("Interrupção com ajuda · Aberturas (1) · M63")
    restaurar()

    iniciar("hora", "sala")
    acionar(sessao("10h · Sala Sol"))
    errada = sessao("15h · Sala Mar")
    acionar(errada)
    expect(item("#aberto")).to_have_text("Ingresso M63")
    expect(item("#voltar")).to_be_focused()
    cabe()
    if toque:
        acionar("#voltar")
    else:
        tecla("Escape")
    expect(errada).to_be_focused()
    if not toque:
        expect(errada).to_have_css("outline-style", "dashed")
        tecla("Tab")
        expect(sessao("15h · Sala Sol")).to_be_focused()
    acionar("#ajuda")
    acionar(sessao("15h · Sala Sol"))
    expect(item("#primeira")).to_have_text("M63 · 15h · Sala Mar · incorreta sem ajuda")
    expect(item("#fim")).to_have_text("Recuperação com ajuda · Aberturas (2) · M63 → K82")
    cabe()

    acionar("#comparar")
    expect(item("#titulo")).to_be_focused()
    expect(item("#posicao")).to_contain_text("M63 na 2ª linha")
    for codigo, lugar in (("M63", 3), ("S24", 3), ("K82", 4), ("R41", 1)):
        acionar("#" + codigo)
        acionar("#agrupar")
        expect(item("#agrupar")).to_be_focused()
        expect(item("#posicao")).to_contain_text(f"{codigo} na {lugar}ª linha")
        expect(item('#ordem [aria-pressed="true"]')).to_have_id(codigo)
        expect(item("#titulo")).to_have_text(f"Onde está {codigo}?")
        acionar("#localizar")
        expect(item("#" + codigo)).to_be_focused()
    pagina.emulate_media(color_scheme="dark", reduced_motion="reduce")
    expect(pagina.get_by_role("img", name="Quatro pétalas brancas em torno de um miolo dourado")).to_be_visible()
    acionar("#imagens")
    expect(item("#galeria svg:visible")).to_have_count(0)
    expect(item("#galeria figcaption").last).to_contain_text("15h · Sala Sol")
    acionar("#imagens")
    expect(item("#galeria svg:visible")).to_have_count(4)
    expect(item("#tocar")).to_be_disabled()
    item("#tempo").focus()
    tecla("ArrowRight")
    expect(item("#quadro")).to_contain_text("Nova ordem")
    posicao = item("#cartao").bounding_box()["y"]
    tecla("ArrowRight")
    expect(item("#quadro")).to_contain_text("Fim")
    assert abs(item("#cartao").bounding_box()["y"] - posicao) < 1
    acionar("#inicio")
    cabe()

    if not toque:
        pagina.emulate_media(reduced_motion="no-preference")
        expect(item("#tocar")).to_be_enabled()
        pagina.clock.install()
        acionar("#tocar")
        pagina.clock.fast_forward(850)
        expect(item("#quadro")).to_contain_text("Meio")
        acionar("#tocar")
        pagina.clock.fast_forward(1700)
        expect(item("#tempo")).to_have_value("1")
        acionar("#tocar")
        pagina.emulate_media(reduced_motion="reduce")
        expect(item("#tocar")).to_be_disabled()
        pagina.clock.fast_forward(1700)
        expect(item("#tempo")).to_have_value("1")
        pagina.emulate_media(reduced_motion="no-preference")
        acionar("#reduzir")
        expect(item("#tocar")).to_be_disabled()
        acionar("#reduzir")
        acionar("#inicio")
        acionar("#tocar")
        pagina.clock.run_for(1800)
        expect(item("#tocar")).to_have_text("Reproduzir")
        expect(item("#tempo")).to_have_value("2")
        pagina.emulate_media(forced_colors="active")
        expect(item("#R41")).to_have_css("border-top-width", "2px")
        acionar("#tocar")
    acionar("#retomar")
    expect(item("#acerto")).to_be_focused()
    expect(item("#fim")).to_contain_text("M63 → K82")
    expect(item("#tocar")).to_have_text("Reproduzir")
    restaurar()
    expect(item("#tempo")).to_have_value("0")
    expect(item("#imagens")).to_be_checked()
    expect(item("#reduzir")).not_to_be_checked()
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · pistas, ajuda, interrupção, recuperação, foco, galeria e movimento conferidos")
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
        expect(papel.locator("#estudo")).to_be_hidden()
        print("Alternativa em papel sem JavaScript conferida")
        navegador.close()
