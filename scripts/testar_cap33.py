"""Confere a consulta pelo teclado e pelo toque, os efeitos e os desfechos simulados."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright


PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/33-acessibilidade.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    p = chrome.new_page(viewport={"width": largura, "height": 920}, has_touch=toque,
                        color_scheme="dark" if largura == 390 else "light",
                        reduced_motion="reduce" if toque else "no-preference",
                        locale="pt-BR", offline=True)
    erros, rede = [], []
    p.set_default_timeout(5000)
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
        falhas = item("button:visible, .opcao:visible, summary:visible").evaluate_all("""
            itens => itens.filter(e => e.scrollWidth > e.clientWidth + 1 || e.offsetHeight < 48)
                          .map(e => [e.id, e.scrollWidth, e.clientWidth, e.offsetHeight])
        """)
        assert not falhas, falhas

    def abrir():
        acionar("#iniciar")
        expect(item("#percurso")).to_be_focused()
        if toque:
            acionar("#tarde")
        else:
            tecla("Tab")
            expect(item("#cedo")).to_be_focused()
            tecla("Tab")
            expect(item("#tarde")).to_be_focused()
            tecla("Enter")
        expect(p.get_by_role("dialog", name="Ingresso das 15h")).to_be_visible()
        expect(item("#fechar")).to_be_focused()
        expect(item("#sala")).to_have_text("Sala Sol")
        expect(item("#codigo")).to_have_text("K82")
        cabe()
        assert item("dialog").evaluate("e => e.scrollWidth <= e.clientWidth")

    def concluir():
        acionar("#jardim")
        expect(item("#visitaFinal")).to_be_focused()
        acionar("#acerto")
        expect(item("#desfecho")).to_be_focused()
        cabe()

    def animacoes():
        return p.evaluate("window.aberturas")

    # Registra a animação solicitada, mesmo se o navegador terminar antes da asserção.
    p.evaluate("""() => {
        window.aberturas = [];
        const dialogo = document.querySelector('dialog');
        const animar = dialogo.animate.bind(dialogo);
        dialogo.animate = (quadros, opcoes) => {
            window.aberturas.push(opcoes.duration);
            return animar(quadros, opcoes);
        };
    }""")
    cabe()
    expect(item("#b")).to_be_checked()
    expect(item("#cedo")).to_be_disabled()
    acionar("#alternativa summary")
    acionar("#mover")
    expect(item("#sugestoes li").first).to_have_text("Jardim")
    expect(item("#posicao")).to_contain_text("primeiro")
    acionar("#mover")
    expect(item("#sugestoes li").last).to_have_text("Jardim")
    acionar("#grande")
    abrir()
    assert not animacoes()
    if toque:
        acionar("#fechar")
    else:
        tecla("Tab")
        expect(item("#apoio summary")).to_be_focused()
        tecla("Shift+Tab")
        expect(item("#fechar")).to_be_focused()
        tecla("Escape")
    expect(item("#tarde")).to_be_focused()
    if not toque:
        tecla("Tab")
        expect(item("#jardim")).to_be_focused()
        tecla("Shift+Tab")
        expect(item("#tarde")).to_be_focused()
    concluir()
    expect(item("#desfecho")).to_have_text("Concluída de primeira")
    expect(item("#resumo")).to_contain_text("15h · troca direta · opaco")

    acionar("#nova")
    acionar("#a")
    acionar("#vidro")
    aceita = p.evaluate("matchMedia('(prefers-reduced-transparency: no-preference)').matches")
    abrir()
    assert (item("dialog").evaluate("e => e.classList.contains('vidro')")) == aceita
    assert animacoes() == ([] if toque else [180])
    # Mudar o movimento também dispara a verificação de preferências.
    # Só uma mudança efetiva de fundo pode aparecer no registro.
    p.emulate_media(forced_colors="active")
    expect(item("#material")).to_contain_text("fundo opaco")
    p.emulate_media(reduced_motion="no-preference" if toque else "reduce", forced_colors="active")
    expect(item("#material")).to_contain_text("Deslocamento" if toque else "Troca direta")
    expect(item("#fechar")).to_be_focused()
    expect(item("#fechar")).to_have_css("outline-style", "solid")
    acionar("#apoio summary")
    acionar("#dica")
    expect(item("#marcaDialogo")).to_have_text("Ajuda registrada.")
    acionar("#fechar")
    expect(item("#tarde")).to_be_focused()
    acionar("#corrigir")
    concluir()
    expect(item("#desfecho")).to_have_text("Concluída com ajuda")
    expect(item("#resumo")).to_contain_text("Com correção oral")
    assert item("#resumo").inner_text().count("ajuste durante a leitura") == int(aceita)

    p.emulate_media(forced_colors="none", reduced_motion="no-preference")
    acionar("#nova")
    acionar("#restaurar")
    expect(item("#grande")).not_to_be_checked()
    expect(item("#vidro")).not_to_be_checked()
    acionar("#a")
    acionar("#reduzir")
    antes = animacoes()
    acionar("#iniciar")
    acionar("#jardim")
    expect(item("#aviso")).to_contain_text("Falta consultar")
    expect(item("#chegada")).to_be_hidden()
    acionar("#cedo")
    expect(item("#codigo")).to_have_text("L14")
    expect(item("#sala")).to_have_text("Sala Lua")
    acionar("#fechar")
    expect(item("#cedo")).to_be_focused()
    acionar("#tarde")
    acionar("#fechar")
    acionar("#jardim")
    acionar("#rever")
    expect(item("#tarde")).to_be_focused()
    acionar("#tarde")
    acionar("#fechar")
    concluir()
    expect(item("#desfecho")).to_have_text("Concluída após correção autônoma")
    expect(item("#resumo")).to_contain_text("Primeira escolha · Jardim")
    assert antes == animacoes()

    acionar("#nova")
    acionar("#reduzir")
    abrir()
    assert animacoes() == antes + [180]
    acionar("#apoio summary")
    acionar("#dica")
    acionar("#encerrar")
    expect(item("#desfecho")).to_have_text("Interrompida")
    expect(item("#resumo")).to_contain_text("Com ajuda")
    expect(item("dialog")).to_be_hidden()
    acionar("#nova")
    p.emulate_media(reduced_motion="reduce")
    expect(item("#material")).to_contain_text("Troca direta")
    abrir()
    assert animacoes() == antes + [180]
    acionar("#fechar")
    acionar("#parar")
    expect(item("#resumo")).to_contain_text("Sem ajuda")
    expect(item("#resumo")).to_contain_text("Versão A")
    expect(item("#resumo")).to_contain_text("troca direta")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · foco, toque ou teclado, preferências, ordem e quatro desfechos conferidos")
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
