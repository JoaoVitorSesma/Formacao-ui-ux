"""Confere viagem, lembrete, atendimento e teste do rótulo no laboratório 26."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/26-experiencia.html").as_uri()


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
        falhas = item("button:visible, .opcao:visible, summary:visible, input[type=range]:visible").evaluate_all("""
            els => els.filter(el => el.scrollWidth > el.clientWidth + 1 || el.offsetHeight < 48)
                .map(el => [el.id, el.scrollWidth, el.clientWidth, el.offsetHeight])
        """)
        assert not falhas, (largura, falhas)

    def avancar(vezes):
        for _ in range(vezes):
            acionar("#avancar")
            expect(item("#etapa")).to_be_focused()
            cabe()

    def reiniciar():
        acionar("#restaurar")
        expect(item("#etapa")).to_be_focused()
        expect(item("#etapa")).to_contain_text("13:40")
        expect(item("#copia")).to_contain_text("Sem cópia")

    cabe()
    expect(item("#mensagem")).to_have_text("18 de maio, 14:50")
    acionar("#local")
    expect(item("#mensagem")).to_have_text("18 de maio, 14:50 · Fonte, Ala oeste")
    acionar("#pedir")
    expect(item("#pergunta")).to_be_focused()
    expect(item("#avancar")).to_be_disabled()
    cabe()
    acionar("#permitir")
    expect(item("#situacao")).to_contain_text("Agendado")
    acionar("#guardar")
    expect(item("#situacao")).to_contain_text("removido")
    expect(item("#abrir")).to_be_focused()
    avancar(2)
    expect(item("#armazenamento")).to_contain_text("removido")
    acionar("#abrir")
    expect(item("#codigo")).to_be_focused()
    expect(item("#documento")).to_contain_text("18 de maio · 15h · Sala Sol")
    expect(item("#mostrar")).to_be_hidden()
    cabe()
    acionar("#fechar")
    expect(item("#abrir")).to_be_focused()
    avancar(1)
    acionar("#abrir")
    acionar("#mostrar")
    expect(item("#decisao")).to_contain_text("Falta a conferência")
    acionar("#autorizar")
    expect(item("#decisao")).to_be_focused()
    expect(item("#equipe")).to_contain_text("autorizada")
    cabe()

    reiniciar()
    expect(item("#local")).not_to_be_checked()
    acionar("#pedir")
    acionar("#negar")
    expect(item("#situacao")).to_contain_text("negada")
    acionar("#guardar")
    expect(item("#copia")).to_contain_text("conferida")
    reiniciar()
    acionar("#pedir")
    acionar("#permitir")
    acionar("#desligar")
    avancar(1)
    expect(item("#situacao")).to_contain_text("removido")
    reiniciar()
    acionar("#pedir")
    acionar("#permitir")
    avancar(1)
    expect(item("#situacao")).to_contain_text("confira seu ingresso")
    acionar("#guardar")
    expect(item("#situacao")).to_contain_text("Prévia simulada")

    for caso, resposta in [("ausente", "consultamos o emissor"), ("encontrado", "autorizada")]:
        reiniciar()
        if caso == "ausente":
            acionar("#dispensar")
            expect(item("#permissao")).to_be_hidden()
            expect(item("#situacao")).to_contain_text("Nenhuma permissão")
        avancar(2)
        acionar("#abrir")
        expect(item("#falta")).to_be_focused()
        expect(item("#falta")).to_contain_text("mesa")
        expect(item("#codigo")).to_be_hidden()
        avancar(1)
        acionar("#procurar")
        expect(item("#consulta")).to_be_focused()
        cabe()
        acionar("#" + caso)
        expect(item("#decisao")).to_contain_text(resposta)
        expect(item("#copia")).to_contain_text("Sem cópia")
        cabe()

    def iniciar(versao):
        acionar("#" + versao)
        acionar("#iniciar")
        expect(item("#livre")).to_be_hidden()
        expect(item("#enunciado")).to_be_focused()
        expect(item("#principal")).to_have_accessible_name("Ver detalhes" if versao == "a" else "Abrir ingresso")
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
        assert item("#exibido").is_visible() == desfecho.startswith("Apresentou")
        cabe()
        acionar("#retornar")
        expect(item("#iniciar")).to_be_focused()
        expect(item("#equipe")).to_contain_text("autorizada")
        expect(item("#copia")).to_contain_text("Sem cópia")

    caixa = iniciar("a")
    acionar("#principal")
    resultado("Ver detalhes", "Apresentou na primeira escolha, sem ajuda")
    assert iniciar("b") == caixa
    acionar("#reserva")
    expect(item("#nomeTela")).to_be_focused()
    acionar("#voltar")
    expect(item("#reserva")).to_be_focused()
    acionar("#ajuda")
    acionar("#voltar")
    expect(item("#ajuda")).to_be_focused()
    acionar("#principal")
    resultado("Consultar reserva", "Apresentou após voltar, sem ajuda", 2)
    iniciar("a")
    acionar("#reserva")
    acionar("#orientar")
    acionar("#voltar")
    acionar("#principal")
    resultado("Consultar reserva", "Apresentou com orientação", 1, "Sim")
    iniciar("b")
    acionar("#orientar")
    acionar("#principal")
    resultado("Abrir ingresso", "Apresentou com orientação", 0, "Sim")
    iniciar("b")
    acionar("#reserva")
    acionar("#encerrar")
    resultado("Consultar reserva", "Terminou em outra tela · Reserva")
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
        expect(item("#estado")).to_contain_text("K82 · Sala Sol")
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
    print(f"{largura} px · lembrete, cópia, mesa, foco, rótulos, orientação e movimento conferidos")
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
