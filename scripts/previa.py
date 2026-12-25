"""Compila a prévia de leitura sem as páginas reservadas aos capítulos planejados."""

import csv
import re
import subprocess
from itertools import groupby

from validar import PLANO, VOLUME, ler, validar_curriculo

NIVEIS = {"1": "Fundamentos", "2": "Construção de interfaces", "3": "Prática profissional"}
COM_TEXTO = {"rascunho", "revisão", "aprovado"}
DESTINO = VOLUME / "build"


def indices(linhas, modulos):
    """Preserva o número curricular mesmo quando o primeiro texto for o capítulo 14."""
    amostra = not any(c["capitulo"] == "14" and c["estado"] in COM_TEXTO for c in linhas)
    roteiro = [r"\input{editorial/roteiro.tex}"]
    if amostra:
        roteiro.append(r"\input{editorial/amostra.tex}")
    leitura = []
    for nivel, grupo in groupby(linhas, key=lambda c: c["nivel"]):
        capitulos = list(grupo)
        inicio = int(capitulos[0]["capitulo"])
        fim = int(capitulos[-1]["capitulo"])
        roteiro.append(rf"\nivel{{{nivel}}}{{{NIVEIS[nivel]}}}{{{inicio:02d}–{fim:02d}}}")
        anterior = None
        for cap in capitulos:
            modulo = int(cap["modulo"])
            if modulo != anterior:
                roteiro.append(rf"\modulo{{{modulo:02d}}}{{{modulos[modulo]}}}")
                anterior = modulo
            numero = int(cap["capitulo"])
            titulo, estado = cap["titulo"], cap["estado"]
            detalhe = ""
            if estado in COM_TEXTO:
                titulo = rf"\hyperref[leitura{numero}]{{{titulo}}}"
                detalhe = rf"\hyperref[leitura{numero}]{{{estado} · p. \pageref*{{leitura{numero}}}}}"
                arquivo = cap["arquivo"].removeprefix("volume-1/")
                leitura.extend([rf"\def\nivelDeLeitura{{{nivel}}}",
                                rf"\setcounter{{chapter}}{{{numero - 1}}}",
                                rf"\input{{{arquivo}}}", rf"\clearpage"])
            elif numero == 14:
                titulo = rf"\hyperlink{{exemplo}}{{{titulo}}}"
                detalhe = r"\hyperlink{exemplo}{amostra · p. \pageref*{inicioAmostra}}"
            roteiro.append(rf"\itemPlano{{{numero:02d}}}{{{titulo}}}{{{detalhe}}}")
        if nivel == "1":
            roteiro.append(r"\input{editorial/sobre.tex}")
        roteiro.append(r"\fimNivel")
    return roteiro, leitura


def compilar():
    validar_curriculo()
    with (PLANO / "capitulos.csv").open(encoding="utf-8-sig", newline="") as arquivo:
        linhas = list(csv.DictReader(arquivo))
    modulos = {int(n): nome for n, nome in re.findall(
        r"^### Módulo (\d+) — (.+)$", ler(PLANO / "SUMARIO.md"), re.MULTILINE)}
    roteiro, leitura = indices(linhas, modulos)
    DESTINO.mkdir(exist_ok=True)
    for nome, itens in (("roteiro", roteiro), ("leitura", leitura)):
        (DESTINO / f"{nome}.tex").write_text("\n".join(itens) + "\n", encoding="utf-8")
    subprocess.run(["latexmk", "-pdf", "-no-shell-escape", "-interaction=nonstopmode",
                    "-halt-on-error", "-outdir=build", "previa.tex"], cwd=VOLUME, check=True)
    print(DESTINO / "previa.pdf")


if __name__ == "__main__":
    compilar()
