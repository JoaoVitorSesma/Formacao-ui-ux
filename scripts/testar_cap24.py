"""Confere a correção de um encontro, o rascunho e as tentativas no laboratório 24."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/24-formularios.html").as_uri()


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
        falhas = item("button:visible, select:visible, .opcao:visible, summary:visible, "
                     "input[type=text]:visible, textarea:visible, #links a:visible").evaluate_all("""
            els => els.filter(el => el.scrollWidth > el.clientWidth + 1 || el.offsetHeight < 48)
                .map(el => [el.id, el.scrollWidth, el.clientWidth, el.offsetHeight])
        """)
        assert not falhas, (largura, falhas)

    def iniciar(versao):
        acionar("#" + versao)
        acionar("#iniciar")
        expect(item("#enunciado")).to_be_focused()
        expect(item("#roteiro")).to_be_hidden()
        cabe()
        acionar("#corrigir")
        expect(item("#hora")).to_have_value("15:10")
        expect(item("#dia")).to_have_value("18")
        expect(item("#nota")).to_have_value("Levar água")
        expect(item("#tentativas")).to_be_empty()
        expect(item("#erroHora")).to_contain_text("14:50 ou antes")
        if versao == "a":
            expect(item("#resumo")).to_be_hidden()
            expect(item("#hora")).to_be_focused()
        else:
            expect(item("#resumo")).to_be_focused()
            expect(item("#links a")).to_have_count(1)
        cabe()

    def salvar(hora):
        item("#hora").fill(hora)
        acionar("#salvar")

    def retornar():
        expect(item("#fim")).to_be_focused()
        cabe()
        acionar("#voltar")
        expect(item("#iniciar")).to_be_focused()
        expect(item("#historico")).to_be_empty()
        expect(item("#salvoNota")).to_have_text("Levar água e chapéu")
        expect(item("#salvoHora")).to_have_text("14:50")
        expect(item("#passe")).to_contain_text("18 de maio · 15h · Sala Sol")

    expect(item("#a")).to_be_checked()
    cabe()
    acionar("#b")
    acionar("#editar")
    expect(item("#tituloEditor")).to_be_focused()
    item("#nota").fill("Levar água e chapéu")
    item("#titulo").fill(" ")
    item("#dia").select_option("18")
    expect(item("#limite")).to_contain_text("14:50")
    expect(item("#erroHora")).to_be_empty()
    expect(item("#resumo")).to_be_hidden()
    acionar("#salvar")
    expect(item("#resumo")).to_be_focused()
    expect(item("#links a")).to_have_count(2)
    expect(item("#salvoDia")).to_have_text("17 de maio")
    expect(item("#salvoNota")).to_have_text("Levar água")
    expect(item("#nota")).to_have_value("Levar água e chapéu")
    cabe()
    tecla("Tab")
    tecla("Enter")
    expect(item("#titulo")).to_be_focused()
    item("#titulo").fill("Reunir o grupo")
    expect(item("#titulo")).to_be_focused()
    expect(item("#links a")).to_have_count(1)
    expect(item("#links a")).to_contain_text("Hora")
    item("#resumo").focus()
    tecla("Tab")
    tecla("Enter")
    expect(item("#hora")).to_be_focused()
    expect(item("#hora")).to_have_attribute("aria-invalid", "true")
    expect(item("#hora")).to_have_attribute("aria-describedby", "formato limite erroHora")
    for valor, erro in [("", "Informe a hora"), ("905", "quatro algarismos"),
                        ("24:00", "00 a 23"), ("1475", "00 a 59"), ("14:51", "14:50 ou antes")]:
        item("#hora").fill(valor)
        expect(item("#erroHora")).to_contain_text(erro)
        expect(item("#hora")).to_have_value(valor)
        expect(item("#hora")).to_be_focused()
    item("#dia").select_option("17")
    expect(item("#resumo")).to_be_hidden()
    item("#hora").fill("23:59")
    expect(item("#erroHora")).to_be_empty()
    item("#dia").select_option("18")
    expect(item("#erroHora")).to_contain_text("14:50 ou antes")
    for valor in ("00:00", "0905", "9:05", "14:49", "1450"):
        item("#hora").fill(valor)
        expect(item("#erroHora")).to_be_empty()
        expect(item("#resumo")).to_be_hidden()
        assert item("#hora").get_attribute("aria-invalid") is None
    acionar("#salvar")
    expect(item("#editar")).to_be_focused()
    expect(item("#confirmacao")).to_contain_text("Tentativas · 2")
    expect(item("#salvoHora")).to_have_text("14:50")
    expect(item("#salvoDia")).to_have_text("18 de maio")
    expect(item("#salvoNota")).to_have_text("Levar água e chapéu")
    acionar("#a")
    acionar("#editar")
    item("#local").fill("  ")
    item("#nota").fill("")
    salvar("14:51")
    expect(item("#local")).to_be_focused()
    expect(item("#resumo")).to_be_hidden()
    expect(item("#erroLocal")).to_contain_text("Informe o local")
    acionar("#cancelar")
    expect(item("#salvoLocal")).to_have_text("Fonte")
    expect(item("#salvoNota")).to_have_text("Levar água e chapéu")

    # A recusa inicial é preparada. Só o que a pessoa envia conta como tentativa.
    acionar("#iniciar")
    acionar("#sair")
    expect(item("#iniciar")).to_be_focused()
    for versao in ("a", "b"):
        iniciar(versao)
        if versao == "b":
            acionar("#links a")
            expect(item("#hora")).to_be_focused()
        salvar("1450")
        expect(item("#leitura")).to_have_text("Acerto na primeira tentativa sem ajuda.")
        expect(item("#historico li")).to_have_count(1)
        expect(item("#objetivo")).to_have_text("Sim")
        expect(item("#aceito")).to_have_text("18 de maio às 14:50")
        expect(item("#usos")).to_have_text("1" if versao == "b" else "Sem resumo nesta versão")
        retornar()

    iniciar("a")
    salvar("14:51")
    expect(item("#hora")).to_be_focused()
    salvar("14:50")
    expect(item("#primeira")).to_contain_text("Recusa · Hora · Sem ajuda")
    expect(item("#leitura")).to_contain_text("nova tentativa sem ajuda")
    retornar()
    iniciar("b")
    salvar("14:45")
    expect(item("#objetivo")).to_have_text("Não")
    expect(item("#aceito")).to_have_text("18 de maio às 14:45")
    expect(item("#leitura")).to_contain_text("fora da tarefa")
    retornar()
    iniciar("a")
    item("#nota").fill("")
    salvar("14:50")
    expect(item("#objetivo")).to_have_text("Não")
    expect(item("#leitura")).to_contain_text("Dados alterados · nota")
    retornar()
    for antes in (True, False):
        iniciar("b")
        if not antes:
            salvar("15:01")
            expect(item("#resumo")).to_be_focused()
        acionar("#ajuda")
        expect(item("#ajuda")).to_be_disabled()
        salvar("1450")
        expect(item("#historico li")).to_have_count(1 if antes else 2)
        expect(item("#primeira")).to_contain_text("Com ajuda" if antes else "Sem ajuda")
        expect(item("#orientacao")).to_have_text("Antes da primeira tentativa" if antes else "Após 1 tentativa")
        expect(item("#leitura")).to_have_text("Cumpriu a tarefa com ajuda.")
        retornar()
    iniciar("a")
    acionar("#parar")
    expect(item("#objetivo")).to_have_text("Sem conclusão")
    expect(item("#primeira")).to_have_text("Nenhuma tentativa")
    expect(item("#historico li")).to_have_count(0)
    retornar()

    acionar("#movimento summary")
    item("#quadro").focus()
    tecla("ArrowRight")
    expect(item("#cena")).to_have_attribute("data-passo", "2" if toque else "1")
    cabe()
    if toque:
        expect(item("#tocar")).to_be_disabled()
        expect(item("#estado")).to_contain_text("Campo Hora")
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
        expect(item("#folha strong:last-child")).to_have_css("border-top-width", "2px")
    acionar("#restaurar")
    expect(item("#a")).to_be_focused()
    expect(item("#a")).to_be_checked()
    expect(item("#salvoDia")).to_have_text("17 de maio")
    expect(item("#salvoHora")).to_have_text("15:10")
    expect(item("#salvoNota")).to_have_text("Levar água")
    expect(item("#quadro")).to_have_value("0")
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · hora, preservação, resumo, tentativas, ajuda, interrupção, foco e movimento conferidos")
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
