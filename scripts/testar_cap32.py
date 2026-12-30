"""Confere decisões de linguagem, localização e respostas em voz alta simuladas."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright


PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/32-escrita.html").as_uri()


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
        falhas = item("button:visible, .opcao:visible, select:visible, input[type=text]:visible").evaluate_all("""
            itens => itens.filter(e => e.scrollWidth > e.clientWidth + 1 || e.offsetHeight < 48)
                          .map(e => [e.id, e.scrollWidth, e.clientWidth, e.offsetHeight])
        """)
        assert not falhas, falhas

    def mensagem(titulo, comando):
        expect(item("#titulo")).to_have_text(titulo)
        expect(item("#acao")).to_have_text(comando)

    # Varie primeiro a conexão, depois só a evidência da cópia.
    for online in (True, False):
        if not online:
            acionar("#rede")
        for valor, titulo, comando in [
            ("pronta", "Ingresso neste aparelho", "Abrir ingresso"),
            ("incerta", "Não foi possível conferir", "Conferir de novo"),
            ("falta", "Sem cópia neste aparelho", "Baixar ingresso" if online else "Ver opções")
        ]:
            item("#copia").select_option(valor)
            mensagem(titulo, comando)
            cabe()
    item("#copia").select_option("incerta")
    acionar("#acao")
    acionar("#alternativa")
    mensagem("Sem cópia neste aparelho", "Ver opções")
    acionar("#acao")
    acionar("#acao")
    expect(item("#rede")).to_be_checked()
    mensagem("Sem cópia neste aparelho", "Baixar ingresso")
    acionar("#acao")
    mensagem("Baixando ingresso", "Concluir transferência")
    acionar("#acao")
    mensagem("Conferindo a cópia", "Concluir conferência")
    acionar("#rede")
    acionar("#acao")
    mensagem("Ingresso neste aparelho", "Abrir ingresso")
    expect(item("#acao")).to_have_accessible_name("Abrir ingresso das 15h")
    acionar("#retirar")
    expect(item("#agenda")).to_contain_text("removida")
    acionar("#acao")
    expect(item("#bilhete")).to_be_focused()
    expect(item("#bilhete")).to_contain_text("K82")
    cabe()
    acionar("#acao")
    acionar("#retirar")
    expect(item("#agenda")).to_contain_text("Sala Sol")
    item("#copia").select_option("incerta")
    acionar("#acao")
    acionar("#acao")
    mensagem("Ingresso neste aparelho", "Abrir ingresso")
    acionar("#texto")
    item("#codigo").fill("K8")
    acionar("#busca button")
    expect(item("#codigo")).to_be_focused()
    expect(item("#codigo")).to_have_value("K8")
    expect(item("#aviso")).to_contain_text("dois números")
    item("#codigo").fill("K80")
    acionar("#busca button")
    expect(item("#relato")).to_contain_text("Nenhum ingresso")
    item("#codigo").fill("K82")
    acionar("#busca button")
    expect(item("#relato")).to_contain_text("Sala Sol")
    for n, esperado in [("0", "Nenhuma cópia"), ("1", "1 cópia"), ("2", "2 cópias")]:
        item("#quantidade").select_option(n)
        expect(item("#contador")).to_have_text(esperado)
    expect(item("#data")).to_contain_text("15:00")
    acionar("#ampliar")
    cabe()
    item("#idioma").select_option("en-US")
    expect(item("#contador")).to_have_text("2 copies")
    expect(item("#data")).to_contain_text("Jun 5, 2027")
    expect(item("#data")).to_contain_text("3:00")
    item("#idioma").select_option("ar-EG")
    expect(item("#amostra")).to_have_css("direction", "rtl")
    expect(item("#contador")).to_have_text("نسختان")
    expect(item("bdi")).to_have_css("direction", "ltr")
    expect(item("bdi")).to_have_text("K82")
    assert item("#seta").evaluate("e => getComputedStyle(e).transform").startswith("matrix(-1")
    cabe()
    acionar("#volta")
    expect(item("#ingresso")).to_be_focused()
    acionar("#reset")
    expect(item("#rede")).to_be_checked()
    expect(item("#codigo")).to_have_value("")
    acionar("#teste")
    geometrias = []
    for versao, desvio, ajuda, parar in [
        ("a", False, False, False), ("b", True, True, False), ("a", True, False, True)
    ]:
        acionar("#" + versao)
        mensagem("Sem conexão" if versao == "a" else "Sem cópia neste aparelho", "Ver opções")
        expect(item("#acao")).to_be_disabled()
        expect(item("#alternativa")).to_be_hidden()
        cabe()
        geometrias.append(item("#painel").evaluate("""e => {
            const r = e.getBoundingClientRect();
            return ['frase','acao'].map(id => {
              const b = document.getElementById(id).getBoundingClientRect();
              return [b.x-r.x, b.y-r.y, b.width, b.height];
            });
        }"""))
        acionar("#ouvi")
        item("#disponivel").select_option("Acertou")
        item("#passo").select_option("Errou" if desvio else "Acertou")
        acionar("#registro button")
        expect(item("#acao")).to_be_focused()
        if desvio:
            acionar("#alternativa")
            acionar("#acao")
        if ajuda:
            acionar("#ajuda")
        if parar:
            acionar("#parar")
        else:
            for _ in range(6):
                acionar("#acao")
        expect(item("#resultado")).to_be_focused()
        esperado = "Interrompeu" if parar else "Abriu com pista" if ajuda else "Abriu sem pista"
        expect(item("#resultado")).to_contain_text(esperado)
        expect(item("#explicacao")).to_contain_text("Próxima ação — " + ("Errou" if desvio else "Acertou"))
        expect(item("#caminho")).to_contain_text("Primeiro comando — " + ("Ver roteiro" if desvio else "Ver opções"))
        cabe()
        acionar("#outraRodada")
    assert geometrias[0] == geometrias[1], geometrias
    acionar("#a")
    acionar("#parar")
    expect(item("#explicacao")).to_contain_text("não foi registrada")
    acionar("#outraRodada")
    acionar("#reset")
    p.emulate_media(forced_colors="active")
    expect(item("#painel")).to_have_css("outline-style", "solid")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · seis condições, código, três idiomas, geometria e compreensão conferidos")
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
