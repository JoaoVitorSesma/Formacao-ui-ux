"""Confere transferência, conferência, histórico e teste de rótulos no laboratório 27."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/27-estados.html").as_uri()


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
        falhas = item("button:visible, .opcao:visible, summary:visible, input[type=range]:visible, textarea:visible").evaluate_all("""
            els => els.filter(el => el.scrollWidth > el.clientWidth + 1 || el.offsetHeight < 48)
                .map(el => [el.id, el.scrollWidth, el.clientWidth, el.offsetHeight])
        """)
        assert not falhas, (largura, falhas)

    def reiniciar():
        acionar("#restaurar")
        expect(item("#etapa")).to_be_focused()
        expect(item("#situacao")).to_contain_text("Sem cópia")
        expect(item("#notaAtual")).to_have_text("Levar água e chapéu")
        expect(item("#abrir")).to_be_hidden()

    def receber(acao="#guardar", quantidade=4):
        acionar(acao)
        expect(item("#bloco")).to_be_focused()
        assert item("#progresso").get_attribute("value") is None
        expect(item("#guardar")).to_be_hidden()
        for i in range(1, quantidade + 1):
            acionar("#bloco")
            expect(item("#quantidade")).to_contain_text(f"{25 * i}%")
            expect(item("#progresso")).to_have_attribute("value", str(i))
        expect(item("#abrir")).to_be_hidden()
        if quantidade == 4:
            expect(item("#verificar")).to_be_focused()
            expect(item("#situacao")).to_contain_text("Conferindo")
        cabe()

    def conferir(arquivo, esperado):
        acionar("#" + arquivo)
        acionar("#conferir")
        expect(item("#situacao")).to_contain_text(esperado)
        expect(item("#rede")).to_contain_text("Sem rede")
        expect(item("#retentar")).to_be_hidden()
        cabe()

    cabe()
    receber(quantidade=2)
    acionar("#falhar")
    expect(item("#situacao")).to_contain_text("interrompido")
    expect(item("#andamento")).to_contain_text("reserva continua confirmada")
    receber("#retentar")
    acionar("#interromper")
    expect(item("#situacao")).to_contain_text("Conferência interrompida")
    expect(item("#hoje")).to_be_focused()
    conferir("bloqueado", "Pasta inacessível")
    expect(item("#conectar")).to_be_hidden()
    expect(item("#conferir")).to_be_visible()
    conferir("hoje", "Cópia verificada")
    acionar("#abrir")
    expect(item("#codigo")).to_be_focused()
    expect(item("#documento")).to_contain_text("K82")
    cabe()
    acionar("#fechar")
    expect(item("#abrir")).to_be_focused()
    acionar("#remover")
    expect(item("#pergunta")).to_be_focused()
    cabe()
    if toque:
        acionar("#manter")
    else:
        tecla("Escape")
    expect(item("#remover")).to_be_focused()
    expect(item("#abrir")).to_be_visible()
    acionar("#remover")
    acionar("#excluir")
    expect(item("#abrir")).to_be_hidden()
    expect(item("#mesa")).to_be_focused()
    acionar("#conectar")
    expect(item("#retentar")).to_be_focused()
    expect(item("#situacao")).to_contain_text("removida")

    for arquivo, resultado_local in [("ontem", "K81 de 17"), ("ausente", "Sem cópia")]:
        reiniciar()
        receber()
        acionar("#interromper")
        conferir(arquivo, resultado_local)
        expect(item("#abrir")).to_be_hidden()
        acionar("#mesa")
        expect(item("#ajuda")).to_be_focused()
        expect(item("#ajuda")).to_contain_text("Sala Sol")
        cabe()
        acionar("#conectar")
        expect(item("#retentar")).to_be_visible()
        expect(item("#abrir")).to_be_hidden()

    reiniciar()
    receber(quantidade=2)
    acionar("#cancelar")
    expect(item("#situacao")).to_contain_text("cancelado")
    receber("#retentar")
    acionar("#verificar")
    expect(item("#rede")).to_contain_text("Pedido 2")
    acionar("#tardio")
    expect(item("#ignorado")).to_contain_text("pedido 1")
    expect(item("#situacao")).to_have_text("Cópia verificada")
    expect(item("#abrir")).to_be_focused()
    acionar("#abrir")
    expect(item("#codigo")).to_have_text("Ingresso K82")
    tecla("Escape")
    expect(item("#abrir")).to_be_focused()

    item("#nota").fill("Levar água")
    acionar("#salvar")
    acionar("#desfazer")
    expect(item("#notaAtual")).to_have_text("Levar água e chapéu")
    expect(item("#refazer")).to_be_focused()
    acionar("#salvar")
    acionar("#refazer")
    expect(item("#notaAtual")).to_have_text("Levar água")
    acionar("#desfazer")
    item("#nota").fill("   ")
    acionar("#salvar")
    expect(item("#nota")).to_be_focused()
    acionar("#repor")
    expect(item("#refazer")).to_be_enabled()
    item("#nota").fill("Levar água e boné")
    acionar("#salvar")
    expect(item("#refazer")).to_be_disabled()
    acionar("#desfazer")
    acionar("#refazer")
    expect(item("#notaAtual")).to_have_text("Levar água e boné")
    acionar("#desfazer")
    expect(item("#abrir")).to_be_visible()

    def iniciar(versao):
        acionar("#" + versao)
        acionar("#iniciar")
        expect(item("#livre")).to_be_hidden()
        expect(item("#enunciado")).to_be_focused()
        expect(item("#principal")).to_have_accessible_name("Continuar" if versao == "a" else "Conferir cópia")
        if not toque:
            tecla("Tab")
            expect(item("#principal")).to_be_focused()
            tecla("Tab")
            expect(item("#reserva")).to_be_focused()
        cabe()
        return item("#principal").bounding_box()

    def resultado(primeira, desfecho, voltas=0, apoio="Não"):
        expect(item("#desfecho")).to_be_focused()
        expect(item("#desfecho")).to_contain_text(desfecho)
        expect(item("#primeira")).to_have_text(primeira)
        expect(item("#voltas")).to_have_text(str(voltas))
        expect(item("#apoio")).to_have_text(apoio)
        assert item("#exibido").is_visible() == desfecho.startswith("Conferiu")
        cabe()
        acionar("#retornar")
        expect(item("#iniciar")).to_be_focused()
        expect(item("#situacao")).to_have_text("Cópia verificada")
        expect(item("#notaAtual")).to_have_text("Levar água e chapéu")

    caixa = iniciar("a")
    acionar("#principal")
    resultado("Continuar", "Conferiu na primeira escolha, sem ajuda")
    assert iniciar("b") == caixa
    acionar("#reserva")
    expect(item("#nomeTela")).to_be_focused()
    acionar("#voltar")
    expect(item("#reserva")).to_be_focused()
    acionar("#principal")
    resultado("Ver reserva", "Conferiu após voltar, sem ajuda", 1)
    iniciar("a")
    acionar("#reserva")
    acionar("#orientar")
    acionar("#voltar")
    acionar("#principal")
    resultado("Ver reserva", "Conferiu com orientação", 1, "Sim")
    iniciar("b")
    acionar("#orientar")
    acionar("#principal")
    resultado("Conferir cópia", "Conferiu com orientação", 0, "Sim")
    iniciar("b")
    acionar("#reserva")
    acionar("#encerrar")
    resultado("Ver reserva", "Terminou em outra tela · Reserva")
    iniciar("a")
    acionar("#parar")
    resultado("Nenhuma", "Interrupção")

    acionar("#movimento summary")
    item("#quadro").focus()
    tecla("ArrowRight")
    expect(item("#cena")).to_have_attribute("data-passo", "2" if toque else "1")
    cabe()
    if toque:
        expect(item("#tocar")).to_be_disabled()
        expect(item("#estado")).to_contain_text("Visto completo")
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
    reiniciar()
    expect(item("#a")).to_be_checked()
    expect(item("#quadro")).to_have_value("0")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · progresso, incerteza, histórico, foco, rótulos e movimento conferidos")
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
