"""Exercita a retomada da oficina e o registro das escolhas sem acessar a rede."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright


PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/31-comportamento.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    p = chrome.new_page(viewport={"width": largura, "height": 920}, has_touch=toque,
                        color_scheme="dark" if largura == 390 else "light",
                        reduced_motion="reduce" if toque else "no-preference",
                        locale="pt-BR", offline=True)
    erros, rede = [], []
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
        falhas = item("button:visible, .opcao:visible").evaluate_all("""
            itens => itens.filter(e => e.scrollWidth > e.clientWidth + 1 || e.offsetHeight < 48)
                          .map(e => [e.id, e.scrollWidth, e.clientWidth, e.offsetHeight])
        """)
        assert not falhas, falhas

    def estado(fase, numero, consultas=1):
        expect(item("#fase")).to_have_text(fase)
        expect(item("#ordem")).to_have_text(str(numero))
        expect(item("#total")).to_have_text(str(consultas))

    def altura():
        return item("#linha-S15").evaluate("""e => {
            const l = e.parentElement;
            return e.getBoundingClientRect().top - l.getBoundingClientRect().top - l.clientTop;
        }""")

    cabe()
    estado("Lista", 0, 0)
    if not toque:
        for pos, rotulo in [(0, "Roteiro do dia"), (70, "Roteiro do dia"), (96, "Roteiro"),
                            (95, "Roteiro"), (70, "Roteiro"), (48, "Roteiro do dia")]:
            item("#lista").evaluate("(e, y) => e.scrollTop = y", pos)
            expect(item("#barra")).to_have_text(rotulo)
        acionar("#restaurar")
        acionar("#passo")
        inicial = altura()
        assert abs(inicial - 80) < 1
        acionar("#linha-S15")
        estado("Abrindo", 1)
        expect(item("#nome")).to_be_focused()
        acionar("[data-ms='200']")
        expect(item("#abertura")).to_have_text("59,40%")
        acionar("#expansao")
        expect(item("#expansao")).to_have_attribute("aria-expanded", "true")
        tecla("Escape")
        tecla("Escape")
        estado("Voltando", 2)
        acionar("[data-ms='100']")
        expect(item("#abertura")).to_have_text("53,66%")
        expect(item("#velocidade")).to_have_text("-2,185 / s")
        acionar("#voltar")
        estado("Abrindo", 3)
        acionar("[data-ms='32']")
        expect(item("#tempo")).to_have_text("332 ms")
        expect(item("#abertura")).to_have_text("50,51%")
        acionar("#fim")
        estado("Abrindo", 3)
        expect(item("#status")).to_contain_text("Fim de 2 ignorado")
        expect(item("#caminho")).to_contain_text("porta azul")
        acionar("#inserir")
        acionar("#passo")
        estado("Ficha", 3)
        acionar("#voltar")
        estado("Lista", 4)
        expect(item("#linha-S15")).to_be_focused()
        assert abs(altura() - inicial) <= 1
        tecla("Tab")
        expect(item("#linha-J17")).to_be_focused()
        tecla("Shift+Tab")
        tecla("Shift+Tab")
        expect(item("#linha-M14")).to_be_focused()
        acionar("#passo")
        acionar("#linha-S15")
        acionar("[data-ms='100']")
        acionar("#expansao")
        acionar("#pausa")
        estado("Ficha", 5, 2)
        expect(item("#caminho")).to_be_visible()
        acionar("#voltar")
        acionar("#reduzir")
        estado("Lista", 6, 2)
        expect(item("#linha-S15")).to_be_focused()
        acionar("#restaurar")
        acionar("#passo")
        acionar("#linha-S15")
        acionar("[data-ms='100']")
        acionar("#voltar")
        acionar("[data-ms='100']")
        expect(item("#abertura")).to_have_text("32,98%")
        p.emulate_media(reduced_motion="reduce")
        estado("Lista", 2)
        expect(item("#linha-S15")).to_be_focused()
        expect(item("#fim")).to_be_enabled()
        acionar("#fim")
        estado("Lista", 2)
    acionar("#restaurar")
    expect(item("#passo")).to_be_disabled()
    acionar("#linha-S15")
    estado("Ficha", 1)
    expect(item("#sala")).to_contain_text("Sala Sol · Ingresso K82")
    acionar("#expansao")
    expect(item("#caminho")).to_be_visible()
    cabe()
    acionar("#remover")
    acionar("#voltar")
    expect(item("#aviso")).to_be_focused()
    expect(item("#linha-S15")).to_have_count(0)
    acionar("#linha-S13")
    expect(item("#sala")).to_contain_text("Sala Lua")
    expect(item("#caminho")).to_be_hidden()
    acionar("#voltar")
    expect(item("#linha-S13")).to_be_focused()

    for versao, passos, resultado, primeira in [
        ("a", ["#linha-J17"], "Acertou de primeira", "17h"),
        ("b", ["#linha-S15", "#linha-J17"], "Corrigiu sem ajuda", "15h"),
        ("a", ["#ajuda", "#linha-J17"], "Acertou com ajuda", "17h"),
        ("b", ["#parar"], "Interrompeu", "nenhuma")
    ]:
        acionar("#" + versao)
        acionar("#voltar")
        expect(item("#linha-S15")).to_be_focused()
        assert abs(altura() - (0 if versao == "a" else 80)) < 1, (versao, altura())
        if not toque:
            tecla("Tab")
            expect(item("#linha-J17")).to_be_focused()
        for passo in passos:
            acionar(passo)
        expect(item("#resultado")).to_contain_text(resultado)
        expect(item("#detalhes")).to_contain_text("Primeira escolha — " + primeira)
        cabe()
        acionar("#sair")
    p.emulate_media(forced_colors="active")
    expect(item(".painel").first).to_have_css("outline-style", "solid")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · estado, posição, foco e quatro desfechos conferidos")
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
