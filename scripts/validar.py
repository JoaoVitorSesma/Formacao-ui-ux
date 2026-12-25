"""Confere o currículo, os arquivos do Volume I e os links locais sem usar a rede."""

import csv
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

RAIZ = Path(__file__).resolve().parents[1]
VOLUME = RAIZ / "volume-1"
PLANO = RAIZ / "planejamento"
ESTADOS = {"planejado", "pesquisa", "rascunho", "revisão", "aprovado"}
REVISOES = {"pendente", "em revisão", "ajustes", "aprovada"}


def ler(caminho):
    return caminho.read_text(encoding="utf-8")


def conferir(condicao, mensagem):
    if not condicao:
        raise ValueError(mensagem)


def ler_sumario():
    """Retorna pares de identificação e listas de tópicos na ordem editorial."""
    capitulos = []
    modulos = []
    topicos = None
    for linha in ler(PLANO / "SUMARIO.md").splitlines():
        modulo = re.fullmatch(r"### Módulo (\d+) — .+", linha)
        capitulo = re.fullmatch(r"\*\*(\d+)\. (.+)\*\*", linha)
        if modulo:
            modulos.append(int(modulo[1]))
            topicos = None
        elif capitulo:
            conferir(modulos, "Capítulo sem módulo no sumário.")
            topicos = []
            capitulos.append((int(capitulo[1]), modulos[-1], capitulo[2], topicos))
        elif linha.startswith("- ") and topicos is not None:
            topicos.append(linha[2:])
    conferir(modulos == list(range(1, 13)), "Verifique a sequência dos 12 módulos.")
    conferir([c[0] for c in capitulos] == list(range(1, 61)),
             "O sumário deve ter capítulos de 01 a 60, em ordem.")
    conferir({c[1] for c in capitulos} == set(modulos), "Há módulo sem capítulos.")
    return capitulos


def validar_curriculo():
    sumario = ler_sumario()
    with (PLANO / "capitulos.csv").open(encoding="utf-8-sig", newline="") as arquivo:
        linhas = list(csv.DictReader(arquivo))
    conferir(len(linhas) == len(sumario), "Total de capítulos diferente no CSV e no sumário.")
    arquivos = []
    for (numero, modulo, titulo, topicos), linha in zip(sumario, linhas):
        prefixo = f"Capítulo {numero:02d} — "
        nivel = 1 if numero <= 12 else 2 if numero <= 35 else 3
        for campo, valor in (("capitulo", numero), ("modulo", modulo),
                             ("nivel", nivel), ("titulo", titulo)):
            conferir(linha[campo] == str(valor), prefixo + f"confira o campo {campo} do CSV.")
        conferir(topicos and linha["subtopicos"] == " | ".join(topicos),
                 prefixo + "subtópicos divergentes entre CSV e sumário.")
        conferir(linha["estado"] in ESTADOS and linha["revisao"] in REVISOES,
                 prefixo + "estado ou revisão inválidos.")
        aprovado = linha["estado"] == "aprovado"
        conferir(aprovado == (linha["revisao"] == "aprovada"),
                 prefixo + "aprovação e revisão divergentes.")
        nome = linha["arquivo"]
        conferir(re.fullmatch(rf"volume-1/capitulos/{numero:02d}-[\w-]+\.tex", nome),
                 prefixo + "caminho inesperado no CSV.")
        caminho = RAIZ / nome
        texto = ler(caminho)
        arquivos.append(caminho.relative_to(VOLUME).as_posix())
        conferir(re.findall(r"(?m)^\\chapter\{([^}]+)\}", texto) == [titulo],
                 prefixo + "título do arquivo LaTeX diferente do sumário.")
        if linha["estado"] in {"rascunho", "revisão", "aprovado"}:
            conferir("Capítulo planejado." not in texto,
                     prefixo + "o texto ainda contém o aviso de planejamento.")

    entradas = re.findall(r"(?m)^\\input\{(capitulos/[^}]+)\}", ler(VOLUME / "main.tex"))
    conferir(entradas == arquivos, "Verifique as inclusões e a ordem em volume-1/main.tex.")
    presentes = {p.relative_to(VOLUME).as_posix() for p in (VOLUME / "capitulos").glob("*.tex")}
    conferir(presentes == set(arquivos), "Há arquivos de capítulo fora do CSV.")


def validar_links():
    """Verifica destinos de links Markdown locais simples, sem testar âncoras ou URLs."""
    total = 0
    for documento in RAIZ.rglob("*.md"):
        if set(documento.relative_to(RAIZ).parts) & {".git", "build", "dist", "node_modules", ".venv"}:
            continue
        for link in re.findall(r"\]\(([^()\s]+)\)", ler(documento)):
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path:
                continue
            destino = (documento.parent / unquote(url.path)).resolve()
            conferir(destino.is_relative_to(RAIZ) and destino.exists(),
                     f"{documento.relative_to(RAIZ)} — destino local inválido: {link}")
            total += 1
    return total


if __name__ == "__main__":
    try:
        validar_curriculo()
        links = validar_links()
    except (OSError, ValueError, KeyError, csv.Error) as erro:
        sys.exit(f"Falha na validação: {erro}")
    print(f"Estrutura conferida. 60 capítulos, 12 módulos, 3 níveis e {links} links locais.")
