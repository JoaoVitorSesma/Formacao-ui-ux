"""Verifica a demonstração offline do capítulo 14 no Chrome com Playwright."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGINA = (Path(__file__).resolve().parents[1] / "laboratorio/14-concentricidade.html").as_uri()


def conferir_largura(pagina):
    assert pagina.evaluate("document.documentElement.scrollWidth <= innerWidth"), "Rolagem lateral"


def conferir_inicial(pagina):
    expect(pagina.locator("#raio")).to_have_value("28")
    expect(pagina.locator("#recuo")).to_have_value("12")
    expect(pagina.locator("#igual circle")).to_have_count(2)
    expect(pagina.locator("#ajustado circle")).to_have_count(1)
    expect(pagina.locator("#textoA")).to_contain_text("16,97")
    expect(pagina.locator("#textoB")).to_have_text("Raio interno 16 · Faixa na diagonal 12")


def testar(chrome):
    erros = []
    for largura in (320, 390, 1280):
        pagina = chrome.new_page(
            viewport={"width": largura, "height": 800},
            has_touch=largura < 600,
            reduced_motion="reduce",
            locale="pt-BR",
            offline=True,
        )
        pagina.on("pageerror", lambda erro: erros.append(str(erro)))
        pagina.goto(PAGINA)
        conferir_inicial(pagina)
        conferir_largura(pagina)
        assert pagina.evaluate("document.getAnimations().length === 0")
        restaurar = pagina.get_by_role("button", name="Restaurar valores")
        centros = pagina.get_by_role("checkbox")
        if largura < 600:
            centros.tap()
            expect(pagina.locator("circle")).to_have_count(0)
            restaurar.tap()
            conferir_inicial(pagina)
            pagina.add_style_tag(content=":root {font-size:200%}")
            conferir_largura(pagina)
        else:
            raio = pagina.get_by_role("slider", name="Raio externo (R)")
            recuo = pagina.get_by_role("slider", name="Recuo uniforme (d)")
            for controle in (raio, recuo, centros, restaurar):
                pagina.keyboard.press("Tab")
                expect(controle).to_be_focused()
                assert controle.evaluate("e => parseFloat(getComputedStyle(e).outlineWidth) >= 2")
                if controle == raio:
                    pagina.keyboard.press("ArrowRight")
                    expect(pagina.locator("#conta")).to_contain_text("29 − 12 = 17")
                    pagina.keyboard.press("Home")
                    expect(pagina.locator("#conta")).to_contain_text("vértice")
                elif controle == recuo:
                    pagina.keyboard.press("End")
                    expect(pagina.locator("#textoB")).to_have_text("Raio interno 0 · Faixa na diagonal 28,97")
                elif controle == centros:
                    pagina.keyboard.press("Space")
                    expect(pagina.locator("circle")).to_have_count(0)
                else:
                    pagina.keyboard.press("Enter")
                    conferir_inicial(pagina)
        print(f"{largura} px · controles e largura conferidos")
        pagina.close()
    pagina = chrome.new_page(java_script_enabled=False, offline=True)
    pagina.goto(PAGINA)
    expect(pagina.locator("#papel")).to_be_visible()
    expect(pagina.locator("#experimento")).to_be_hidden()
    pagina.close()
    assert not erros, erros
    print("Alternativa sem JavaScript conferida")


if __name__ == "__main__":
    with sync_playwright() as playwright:
        navegador = playwright.chromium.launch(channel="chrome")
        print("Chrome", navegador.version)
        testar(navegador)
        navegador.close()
