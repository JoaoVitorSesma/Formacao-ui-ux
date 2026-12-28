"""Confere o percurso, o registro da primeira ação e a luz do laboratório 19."""

from pathlib import Path
from xml.etree import ElementTree

from playwright.sync_api import expect, sync_playwright

RAIZ = Path(__file__).resolve().parents[1]
PAGINA = (RAIZ / "laboratorio/19-identidade.html").as_uri()


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 920}, has_touch=toque,
                             reduced_motion="reduce", locale="pt-BR", offline=True)
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    item, tecla = pagina.locator, pagina.keyboard.press

    def acionar(alvo):
        if isinstance(alvo, str):
            alvo = item(alvo)
        if toque:
            alvo.tap()
        else:
            alvo.focus()
            tecla("Space" if alvo.evaluate("el => el.tagName === 'INPUT'") else "Enter")

    def cabe():
        assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), largura
        falhas = pagina.locator("button:visible, label:visible").evaluate_all("""
          els => els.filter(e => e.scrollWidth > e.clientWidth + 1 || e.offsetHeight < 44)
            .map(e => [e.id || e.textContent.trim(), e.scrollWidth, e.clientWidth, e.offsetHeight])
        """)
        assert not falhas, (largura, falhas)

    def escolher(texto):
        acionar(item("#escolhas button").filter(has_text=texto))

    def percurso(versao):
        acionar("#iniciar")
        expect(item("#pergunta")).to_be_focused()
        if not toque:
            tecla("Tab")
            expect(item("#escolhas button").first).to_be_focused()
        expect(item("#escolhas .app")).to_have_text(["Serra", "Dérive", "Notas"])
        figura = item("#escolhas .app").nth(1).locator("path")
        expect(figura).to_have_count(2 if versao == "A" else 3)
        cabe()
        escolher("Serra")
        expect(item("#resposta")).to_contain_text("Serra")
        escolher("Dérive")
        expect(item("#pergunta")).to_be_focused()
        cabe()
        escolher("Lago")
        escolher("Estufa")
        cabe()
        escolher("Ver mapa")
        escolher("Ver horários")
        cabe()
        escolher("17h")
        escolher("16h30")
        expect(item("#escolhas .app")).to_have_text(["Dérive", "Notas", "Serra"])
        expect(item("#escolhas .app").first.locator("path")).to_have_count(2 if versao == "A" else 3)
        escolher("Dérive")
        expect(item("#resultado")).to_be_focused()
        expect(item("#proposta")).to_contain_text("Proposta " + versao)
        expect(item("#historico li")).to_have_text([
            "Entrada · Serra primeiro. Avançou com Dérive.",
            "Lugar · Lago primeiro. Avançou com Estufa.",
            "Ação · Ver mapa primeiro. Avançou com Ver horários.",
            "Horário · 17h primeiro. Avançou com 16h30.",
            "Reencontro · Dérive no primeiro toque.",
        ])
        acionar("#comparar")
        expect(item("#tituloOficina")).to_be_focused()
        cabe()

    cabe()
    if toque:
        acionar("#b")
    else:
        tecla("Tab")
        expect(item("#a")).to_be_focused()
        tecla("ArrowRight")
    percurso("B")
    # Os dois desenhos devem coincidir com as páginas da oficina, mesmo sem rede.
    fontes = []
    for caminho in sorted((RAIZ / "assets/cap19").glob("*.svg")):
        forma = ElementTree.parse(caminho).find(".//{http://www.w3.org/2000/svg}path")
        fontes.append([forma.get("fill").upper(), forma.get("d")])
    assert len(fontes) == 3
    for n, grupo in enumerate((fontes[1:], fontes)):
        alvo = item(".amostra").nth(n).locator(".app").nth(1).locator("path")
        assert alvo.evaluate_all("els => els.map(e => [e.getAttribute('fill'), e.getAttribute('d')])") == grupo
    tamanhos = item("#pares svg")
    for seletor, tamanho in (("#pequeno", 32), ("#grande", 64)):
        acionar(seletor)
        assert tamanhos.evaluate_all("els => els.map(e => e.getBoundingClientRect().width)") == [tamanho] * 6
    expect(item("#faixa")).to_be_hidden()
    expect(item("#avanco")).to_be_disabled()
    expect(item("#tocar")).to_be_disabled()
    pagina.emulate_media(reduced_motion="no-preference")
    expect(item("#tocar")).to_be_enabled()
    item("#avanco").focus()
    tecla("ArrowRight")
    expect(item("#valor")).to_have_text("25%")
    acionar("#tocar")
    expect(item("#tocar")).to_have_text("Pausar")
    acionar("#tocar")
    parado = item("#avanco").input_value()
    pagina.wait_for_timeout(560)
    expect(item("#avanco")).to_have_value(parado)
    acionar("#voltar")
    acionar("#tocar")
    expect(item("#valor")).to_have_text("100%")
    expect(item("#tocar")).to_have_text("Reproduzir")
    acionar("#tocar")
    acionar("#reduzir")
    expect(item("#tocar")).to_be_disabled()
    expect(item("#faixa")).to_be_hidden()
    expect(item("#avanco")).to_have_value("0")
    acionar("#reduzir")
    acionar("#tocar")
    pagina.emulate_media(reduced_motion="reduce")
    expect(item("#tocar")).to_be_disabled()
    expect(item("#avanco")).to_have_value("0")
    acionar("#comparar")
    expect(item("#oficina")).to_be_hidden()
    acionar("#restaurar")
    expect(item("#a")).to_be_checked()
    expect(item("#a")).to_be_focused()
    expect(item("#historico li")).to_have_count(0)
    if largura == 320:
        pagina.add_style_tag(content="html {font-size:200%}")
        cabe()
    percurso("A")
    acionar("#restaurar")
    acionar("#iniciar")
    escolher("Notas")
    acionar("#restaurar")
    expect(item("#resposta")).to_be_empty()
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · versões, toque inicial, ordem, SVGs, luz, pausa e restauração conferidos")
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
        expect(pagina.locator("#estudo")).to_be_hidden()
        print("Alternativa em papel sem JavaScript conferida")
        navegador.close()
