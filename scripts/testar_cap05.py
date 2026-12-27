"""Mede os vãos e os estímulos do capítulo 5 em Chrome offline."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/05-baldeacao.html").as_uri()


def largura_util(pagina):
    assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), pagina.viewport_size


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 860}, offline=True,
                             has_touch=toque, reduced_motion="reduce", locale="pt-BR")
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda req: rede.append(req.url) if req.url.startswith("http") else None)
    pagina.goto(PAGINA)
    distancia = pagina.locator("#distancia")
    inicial = pagina.locator('[data-d="16"]')
    painel = pagina.locator("#itinerario")
    aviso = pagina.locator("#aviso")
    partida = pagina.locator("#local")
    quadrados = pagina.locator(".centro")
    alvos = pagina.locator(".alvo")
    vizinhos = pagina.locator(".vizinhos circle")

    def acionar(seletor):
        alvo = pagina.locator(seletor)
        if toque:
            alvo.tap()
        else:
            alvo.press("Space")

    def medir(interno):
        esperado = [interno, 48 - 2 * interno, interno]
        # Mede as caixas de linha reais, independentemente da explicação ao lado.
        medidas = painel.locator("dt, dd").evaluate_all("""itens => {
            const caixas = itens.map(el => el.getBoundingClientRect());
            return caixas.slice(1).map((c, i) => c.top - caixas[i].bottom);
        }""")
        assert medidas == esperado, (medidas, esperado)
        expect(distancia).to_have_value(str(interno))
        expect(pagina.locator("#leitura")).to_have_text(" + ".join(map(str, esperado)) + " = 48 px")
        largura_util(pagina)

    def tamanhos():
        return alvos.evaluate_all("itens => itens.map(e => e.getBoundingClientRect().width)")

    def cinzas():
        cores = quadrados.evaluate_all("itens => itens.map(e => getComputedStyle(e).backgroundColor)")
        assert cores == ["rgb(128, 128, 128)"] * 2
        return pagina.locator("#cinzas .amostra").evaluate_all(
            "itens => itens.map(e => getComputedStyle(e).backgroundColor)")

    medir(16)
    expect(inicial).to_have_attribute("aria-pressed", "true")
    expect(aviso).to_be_hidden()
    expect(partida).to_have_text("Plataforma 5")
    if not toque:
        pagina.keyboard.press("Tab")
        expect(pagina.locator('[data-d="8"]')).to_be_focused()
        pagina.keyboard.press("Space")
        medir(8)
        for _ in range(3):
            pagina.keyboard.press("Tab")
        expect(distancia).to_be_focused()
        assert distancia.evaluate("el => parseFloat(getComputedStyle(el).outlineWidth) >= 2")
        pagina.keyboard.press("Home")
        for interno in range(4, 21):
            medir(interno)
            if interno < 20:
                pagina.keyboard.press("ArrowRight")
    else:
        caixa = distancia.bounding_box()
        distancia.tap(position={"x": 10, "y": caixa["height"] / 2})
        assert int(distancia.input_value()) < 16
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
    for interno in [8, 16, 20]:
        acionar(f'[data-d="{interno}"]')
        medir(interno)
        expect(pagina.locator('[aria-pressed="true"]')).to_have_count(1)
    expect(pagina.locator("#explicacao")).to_contain_text("pertence à chegada")
    altura = painel.bounding_box()["height"]
    acionar("#bordas")
    expect(painel.locator(".etapa").first).to_have_css("outline-style", "solid")
    medir(20)
    acionar("#ampliar")
    assert painel.bounding_box()["height"] > altura
    acionar("#mudanca")
    expect(painel.locator("dt")).to_have_text(["Chegada às 10h10", "Partida às 10h18"])
    expect(painel.locator("dd").first).to_have_text("Plataforma 2")
    expect(partida).to_have_text("Plataforma 8")
    expect(aviso).to_be_visible()
    expect(aviso).to_have_text("Mudou da 5 para a 8")
    medir(20)
    acionar('[data-d="8"]')
    medir(8)
    expect(partida).to_have_text("Plataforma 8")

    fundos = cinzas()
    assert fundos == ["rgb(34, 34, 34)", "rgb(238, 238, 238)"]
    acionar("#igualar")
    assert len(set(cinzas())) == 1
    expect(pagina.locator("#provaCinza")).to_be_visible()
    antes = tamanhos()
    assert len(antes) == 2 and min(antes) > 0 and abs(antes[0] - antes[1]) < .05
    expect(vizinhos).to_have_count(12)
    assert vizinhos.evaluate_all("itens => itens.map(e => e.getAttribute('r'))") == ["2.6"] * 6 + ["8"] * 6
    acionar("#ocultar")
    expect(vizinhos.first).to_be_hidden()
    expect(vizinhos.last).to_be_hidden()
    expect(pagina.locator("#provaCirculos")).to_be_visible()
    assert tamanhos() == antes
    largura_util(pagina)
    assert pagina.evaluate("document.getAnimations().length === 0")
    acionar("#restaurar")
    expect(inicial).to_be_focused()
    expect(pagina.locator('input[type="checkbox"]:checked')).to_have_count(0)
    medir(16)
    expect(aviso).to_be_hidden()
    expect(partida).to_have_text("Plataforma 5")
    expect(vizinhos.last).to_be_visible()
    assert cinzas() == fundos
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · espaçamento, plataforma, contraste, círculos e restauração conferidos")
    pagina.close()


if __name__ == "__main__":
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(channel="chrome")
        print("Chrome", navegador.version)
        for largura in (1280, 390, 320):
            testar(navegador, largura)
        pagina = navegador.new_page(java_script_enabled=False, offline=True)
        pagina.goto(PAGINA)
        expect(pagina.get_by_role("heading", name="Teste em papel")).to_be_visible()
        expect(pagina.locator("#laboratorio")).to_be_hidden()
        print("Atividade de Vila Nova sem JavaScript conferida")
        navegador.close()
