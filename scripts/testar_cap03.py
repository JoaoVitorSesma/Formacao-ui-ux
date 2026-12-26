"""Testa o laboratório de Serra Azul offline, em Chrome com Playwright."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/03-bilhete.html").as_uri()
ESTILOS = ("papel", "plano", "minimo", "bruto", "relevo", "vidro")
# Resultados da conta independente da atividade 03, com os três canais iguais.
AMOSTRAS = (
    (255, 40, 153, "2,85", "Fica abaixo"),
    (255, 60, 102, "5,74", "Atinge"),
    (85, 40, 51, "12,63", "Atinge"),
    (85, 60, 34, "15,91", "Atinge"),
)


def largura_util(pagina):
    assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), pagina.viewport_size


def testar(chrome, largura):
    toque = largura < 600
    pagina = chrome.new_page(viewport={"width": largura, "height": 860}, offline=True,
                             has_touch=toque, reduced_motion="reduce", locale="pt-BR")
    erros, rede = [], []
    pagina.on("pageerror", lambda erro: erros.append(str(erro)))
    pagina.on("request", lambda pedido: rede.append(pedido.url) if pedido.url.startswith("http") else None)
    pagina.goto(PAGINA)
    cartao = pagina.locator("#cartao")
    abrir = pagina.locator("#abrir")
    bilhete = pagina.locator("#comprovante")
    inicial = pagina.locator('[value="papel"]')
    opaco = pagina.locator("#opaco")

    def acionar(alvo):
        if toque:
            alvo.tap()
        else:
            alvo.press("Space")

    def amostra(base, alfa, canal, numero, parecer):
        for nome, valor in (("base", base), ("alfa", alfa)):
            acionar(pagina.locator(f'[name="{nome}"][value="{valor}"]'))
        saida = pagina.locator("#resultado")
        expect(saida).to_contain_text(numero + " para 1")
        expect(saida).to_contain_text("#" + f"{canal:02x}" * 3)
        expect(saida).to_contain_text(parecer)
        expect(pagina.locator("#tinta")).to_have_css("background-color", f"rgb({canal}, {canal}, {canal})")
        expect(pagina.locator("#tinta")).to_have_css("color", "rgb(255, 255, 255)")
        largura_util(pagina)

    expect(inicial).to_be_checked()
    expect(bilhete).to_be_hidden()
    expect(pagina.locator("#serra")).to_be_hidden()
    if not toque:
        pagina.keyboard.press("Tab")
        expect(inicial).to_be_focused()
        assert inicial.evaluate("e => parseFloat(getComputedStyle(e).outlineWidth) >= 2")
        pagina.keyboard.press("ArrowRight")
        expect(cartao).to_have_attribute("data-estilo", "plano")
        pagina.keyboard.press("Tab")
        expect(abrir).to_be_focused()
    acionar(abrir)
    expect(bilhete).to_be_visible()
    expect(abrir).to_have_attribute("aria-expanded", "true")
    assert pagina.evaluate("document.getAnimations().length === 0")
    if largura == 320:
        pagina.add_style_tag(content=":root {font-size:200%}")
    for estilo in ESTILOS:
        acionar(pagina.locator(f'[value="{estilo}"]'))
        expect(cartao).to_have_attribute("data-estilo", estilo)
        expect(cartao.locator("time")).to_have_text("08h10")
        expect(cartao.locator("dd")).to_have_text(["4", "12"])
        expect(bilhete).to_be_visible()
        expect(bilhete).to_contain_text("Serra Azul às 08h10. Embarque na plataforma 4. Ocupe o assento 12.")
        largura_util(pagina)

    expect(pagina.locator("#serra")).to_be_visible()
    if pagina.evaluate("CSS.supports('backdrop-filter:blur(1px)') && "
                       "matchMedia('(prefers-reduced-transparency:no-preference)').matches"):
        expect(cartao).to_have_css("backdrop-filter", "blur(12px)")
    acionar(opaco)
    expect(cartao).to_have_css("background-color", "rgb(255, 255, 255)")
    expect(cartao).to_have_css("backdrop-filter", "none")
    acionar(opaco)
    # Reproduz a ausência do bloco de melhoria progressiva sem desativar a lógica.
    pagina.evaluate("""() => {
        const css = document.styleSheets[0];
        const indice = [...css.cssRules].findIndex(r => r instanceof CSSSupportsRule);
        css.deleteRule(indice);
    }""")
    acionar(opaco)
    acionar(opaco)
    expect(cartao).to_have_css("background-color", "rgb(255, 255, 255)")
    expect(pagina.locator("#estado")).to_contain_text("Base opaca")
    acionar(abrir)
    expect(bilhete).to_be_hidden()
    if not toque:
        pagina.emulate_media(reduced_motion="no-preference")
    acionar(abrir)
    for caso in AMOSTRAS:
        amostra(*caso)
    expect(bilhete).to_be_visible()
    acionar(pagina.locator("#restaurar"))
    expect(inicial).to_be_focused()
    expect(inicial).to_be_checked()
    expect(abrir).to_have_attribute("aria-expanded", "false")
    expect(bilhete).to_be_hidden()
    expect(opaco).not_to_be_checked()
    expect(pagina.locator("#serra")).to_be_hidden()
    expect(pagina.locator("#resultado")).to_contain_text("2,85 para 1")
    largura_util(pagina)
    assert not erros, erros
    assert not rede, rede
    print(f"{largura} px · seis estilos, bilhete, base opaca, quatro contrastes e restauração conferidos")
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
        print("Atividade do bilhete sem JavaScript conferida")
        navegador.close()
