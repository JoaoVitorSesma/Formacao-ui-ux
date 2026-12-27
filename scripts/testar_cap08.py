"""Confere o ensaio do encontro, as notas e a contagem em Chrome offline."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/08-encontro.html").as_uri()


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

    def fichas(quantidades):
        expect(item(".resultado")).to_have_text(quantidades)
        expect(item(".fichas")).to_have_text(["SSAP", "SSAS"])
        expect(item("#diferenca")).to_contain_text("25 pontos percentuais")

    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
    conferir_largura()
    expect(item("#a")).to_be_checked()
    expect(item("#ensaio")).to_be_hidden()
    expect(item("#captura h3")).to_have_text("Praça do Relógio")
    fichas(["2 de 4 (50%)", "3 de 4 (75%)"])

    if not toque:
        tecla("Tab")
        expect(item("#a")).to_be_focused()
        tecla("Tab")
        expect(item("#falha")).to_be_focused()
        tecla("Tab")
        expect(item("#iniciar")).to_be_focused()
    acionar("#iniciar")
    expect(item("#estudo")).to_be_hidden()
    expect(item("#anterior p")).to_have_text("Captura das 16h10")
    expect(item("#atual")).to_be_hidden()
    expect(item("#consultar")).to_be_focused()
    conferir_largura()
    acionar("#consultar")
    expect(item("#atual")).to_be_focused()
    expect(item("#assunto")).to_have_text("Encontro do grupo")
    expect(item("#destino")).to_have_text("Jardim do Lago")
    expect(item("#detalhes span")).to_have_text("Saída Sul")
    expect(item("#detalhes strong")).to_have_text("17h")
    inicial = item("#atual").inner_html()
    conferir_largura()
    if not toque:
        tecla("Tab")
        expect(item("#encerrar")).to_be_focused()
    acionar("#encerrar")
    expect(item("#iniciar")).to_be_focused()

    if toque:
        item("#b").tap()
    else:
        item("#a").focus()
        tecla("ArrowRight")
    expect(item("#b")).to_be_checked()
    marcar("#falha")
    acionar("#iniciar")
    expect(item("#atual")).to_be_empty()
    acionar("#consultar")
    expect(item("#aviso")).to_have_text("Não foi possível conferir o local atual.")
    expect(item("#consultar")).to_be_focused()
    expect(item("#consultar")).to_have_text("Tentar novamente")
    expect(item("#anterior h3")).to_have_text("Praça do Relógio")
    expect(item("#atual")).to_be_hidden()
    conferir_largura()
    acionar("#consultar")
    expect(item("#aviso")).to_be_empty()
    expect(item("#atual")).to_be_focused()
    assert item("#atual").inner_html() == inicial.replace("Encontro do grupo", "Novo local do encontro")
    conferir_largura()
    acionar("#encerrar")

    expect(item("#comparacao p")).to_have_text("Encontro do grupo")
    acionar("#alternar")
    expect(item("#comparacao p")).to_have_text("Novo local do encontro")
    acionar("#conferir")
    expect(item("#retorno")).to_contain_text("Escolha uma resposta")
    marcar('#notas input[value="2"]')
    acionar("#conferir")
    expect(item("#retorno")).to_contain_text("Reveja")
    for numero, indice in enumerate((0, 2, 1), 1):
        expect(item("#numero")).to_have_text(f"Nota {numero} de 3")
        marcar(f'#notas input[value="{indice}"]')
        acionar("#conferir")
        expect(item("#retorno")).to_contain_text("Correto.")
        conferir_largura()
        acionar("#proxima")
        expect(item("#retorno")).to_be_empty()
        expect(item("#notas input:checked")).to_have_count(0)
    expect(item("#numero")).to_have_text("Nota 1 de 3")
    marcar("#ajuda")
    fichas(["3 de 4 (75%)", "4 de 4 (100%)"])
    conferir_largura()
    acionar("#restaurar")
    expect(item("#a")).to_be_focused()
    expect(item("#a")).to_be_checked()
    expect(item("#falha")).not_to_be_checked()
    expect(item("#ajuda")).not_to_be_checked()
    expect(item("#comparacao p")).to_have_text("Encontro do grupo")
    fichas(["2 de 4 (50%)", "3 de 4 (75%)"])
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · convites, foco, falha, nova tentativa, três notas e contagens conferidos")
    pagina.close()


if __name__ == "__main__":
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(channel="chrome")
        print("Chrome", navegador.version)
        for largura in (1280, 390, 320):
            testar(navegador, largura)
        pagina = navegador.new_page(java_script_enabled=False, offline=True)
        pagina.goto(PAGINA)
        expect(pagina.get_by_role("heading", name="Ensaio no papel")).to_be_visible()
        expect(pagina.get_by_role("heading", name="Contagem no papel")).to_be_visible()
        expect(pagina.locator("#laboratorio")).to_be_hidden()
        print("Atividade do encontro sem JavaScript conferida")
        navegador.close()
