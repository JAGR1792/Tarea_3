"""Genera un reporte tabular de comparacion y agrega imagenes grun automaticamente."""

import argparse
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener
from antlr4.tree.Trees import Trees


PROJECT_ROOT = Path(__file__).resolve().parent


for rel in (
    "analizadores/antlr_generado/AsocIzq",
    "analizadores/antlr_generado/AsocDer",
    "analizadores/antlr_generado/PrecedenciaCorrecta",
    "analizadores/antlr_generado/PrecedenciaInvertida",
):
    sys.path.insert(0, str(PROJECT_ROOT / rel))


from Aritmetica_AsocIzqLexer import Aritmetica_AsocIzqLexer
from Aritmetica_AsocIzqParser import Aritmetica_AsocIzqParser
from Aritmetica_AsocIzqVisitor import Aritmetica_AsocIzqVisitor

from Aritmetica_AsocDerLexer import Aritmetica_AsocDerLexer
from Aritmetica_AsocDerParser import Aritmetica_AsocDerParser
from Aritmetica_AsocDerVisitor import Aritmetica_AsocDerVisitor

from Aritmetica_PrecedenciaCorrectaLexer import Aritmetica_PrecedenciaCorrectaLexer
from Aritmetica_PrecedenciaCorrectaParser import Aritmetica_PrecedenciaCorrectaParser
from Aritmetica_PrecedenciaCorrectaVisitor import Aritmetica_PrecedenciaCorrectaVisitor

from Aritmetica_PrecedenciaInvertidaLexer import Aritmetica_PrecedenciaInvertidaLexer
from Aritmetica_PrecedenciaInvertidaParser import Aritmetica_PrecedenciaInvertidaParser
from Aritmetica_PrecedenciaInvertidaVisitor import Aritmetica_PrecedenciaInvertidaVisitor


class CollectingErrorListener(ErrorListener):
    def __init__(self):
        super().__init__()
        self.errors: List[str] = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors.append(f"L{line}:C{column} {msg}")


class EvalAsocIzq(Aritmetica_AsocIzqVisitor):
    def visitInicio(self, ctx):
        return self.visit(ctx.expresion())

    def visitSumaResta(self, ctx):
        children = list(ctx.getChildren())
        result = self.visit(children[0])
        i = 1
        while i < len(children):
            op = children[i].getText()
            rhs = self.visit(children[i + 1])
            result = result + rhs if op == "+" else result - rhs
            i += 2
        return result

    def visitMulDiv(self, ctx):
        children = list(ctx.getChildren())
        result = self.visit(children[0])
        i = 1
        while i < len(children):
            op = children[i].getText()
            rhs = self.visit(children[i + 1])
            result = result * rhs if op == "*" else result // rhs
            i += 2
        return result

    def visitNumero(self, ctx):
        return int(ctx.NUMERO().getText())

    def visitParentesis(self, ctx):
        return self.visit(ctx.expresion())


class EvalAsocDer(Aritmetica_AsocDerVisitor):
    def visitInicio(self, ctx):
        return self.visit(ctx.expresion())

    def visitSumaResta(self, ctx):
        children = list(ctx.getChildren())
        if len(children) == 1:
            return self.visit(children[0])
        left = self.visit(children[0])
        op = children[1].getText()
        right = self.visit(children[2])
        return left + right if op == "+" else left - right

    def visitMulDiv(self, ctx):
        children = list(ctx.getChildren())
        if len(children) == 1:
            return self.visit(children[0])
        left = self.visit(children[0])
        op = children[1].getText()
        right = self.visit(children[2])
        return left * right if op == "*" else left // right

    def visitNumero(self, ctx):
        return int(ctx.NUMERO().getText())

    def visitParentesis(self, ctx):
        return self.visit(ctx.expresion())


class EvalPrecCorrecta(Aritmetica_PrecedenciaCorrectaVisitor):
    def visitInicio(self, ctx):
        return self.visit(ctx.expresion())

    def visitSumaResta(self, ctx):
        children = list(ctx.getChildren())
        result = self.visit(children[0])
        i = 1
        while i < len(children):
            op = children[i].getText()
            rhs = self.visit(children[i + 1])
            result = result + rhs if op == "+" else result - rhs
            i += 2
        return result

    def visitMulDiv(self, ctx):
        children = list(ctx.getChildren())
        result = self.visit(children[0])
        i = 1
        while i < len(children):
            op = children[i].getText()
            rhs = self.visit(children[i + 1])
            result = result * rhs if op == "*" else result // rhs
            i += 2
        return result

    def visitNumero(self, ctx):
        return int(ctx.NUMERO().getText())

    def visitParentesis(self, ctx):
        return self.visit(ctx.expresion())


class EvalPrecInvertida(Aritmetica_PrecedenciaInvertidaVisitor):
    def visitInicio(self, ctx):
        return self.visit(ctx.expresion())

    def visitSumaResta(self, ctx):
        children = list(ctx.getChildren())
        result = self.visit(children[0])
        i = 1
        while i < len(children):
            op = children[i].getText()
            rhs = self.visit(children[i + 1])
            result = result + rhs if op == "+" else result - rhs
            i += 2
        return result

    def visitMulDiv(self, ctx):
        children = list(ctx.getChildren())
        result = self.visit(children[0])
        i = 1
        while i < len(children):
            op = children[i].getText()
            rhs = self.visit(children[i + 1])
            result = result * rhs if op == "*" else result // rhs
            i += 2
        return result

    def visitNumero(self, ctx):
        return int(ctx.NUMERO().getText())

    def visitParentesis(self, ctx):
        return self.visit(ctx.expresion())


@dataclass
class Variante:
    nombre: str
    short: str
    grammar: str
    lexer_cls: object
    parser_cls: object
    visitor_cls: object


VARIANTES: List[Variante] = [
    Variante("Asoc. Izquierda", "asoc_izq", "Aritmetica_AsocIzq", Aritmetica_AsocIzqLexer, Aritmetica_AsocIzqParser, EvalAsocIzq),
    Variante("Asoc. Derecha", "asoc_der", "Aritmetica_AsocDer", Aritmetica_AsocDerLexer, Aritmetica_AsocDerParser, EvalAsocDer),
    Variante("Prec. Normal", "prec_ok", "Aritmetica_PrecedenciaCorrecta", Aritmetica_PrecedenciaCorrectaLexer, Aritmetica_PrecedenciaCorrectaParser, EvalPrecCorrecta),
    Variante("Prec. Invertida", "prec_inv", "Aritmetica_PrecedenciaInvertida", Aritmetica_PrecedenciaInvertidaLexer, Aritmetica_PrecedenciaInvertidaParser, EvalPrecInvertida),
]


def parse_eval(entrada: str, variante: Variante) -> Tuple[Optional[int], str, str]:
    lexer = variante.lexer_cls(InputStream(entrada))
    tokens = CommonTokenStream(lexer)
    parser = variante.parser_cls(tokens)

    err_listener = CollectingErrorListener()
    parser.removeErrorListeners()
    parser.addErrorListener(err_listener)

    tree = parser.inicio()
    tree_str = Trees.toStringTree(tree, None, parser)

    if err_listener.errors:
        return None, "; ".join(err_listener.errors), tree_str

    try:
        value = variante.visitor_cls().visit(tree)
        return value, "", tree_str
    except Exception as exc:
        return None, f"Error de evaluacion: {exc}", tree_str


def _run(cmd: List[str], cwd: Path, text_input: Optional[str] = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        cwd=str(cwd),
        input=text_input,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )


def _find_antlr_jar() -> Optional[Path]:
    candidates = [
        Path("/usr/local/lib/antlr-4.13.2-complete.jar"),
        Path("/usr/local/lib/antlr-4.13.1-complete.jar"),
        Path("/usr/local/lib/antlr-4.13.0-complete.jar"),
        Path("/usr/share/java/antlr4-complete.jar"),
        Path("/usr/share/antlr4/antlr4-complete.jar"),
        Path("/usr/share/java/antlr-complete.jar"),
    ]
    for c in candidates:
        if c.exists():
            return c
    return None


def _select_cases_for_images(rows: List[Dict[str, str]], max_images: int) -> List[Dict[str, str]]:
    significant = [r for r in rows if r["diferente"] == "SI"]
    selected = significant[:max_images]
    if len(selected) < max_images:
        used = {r["idx"] for r in selected}
        for row in rows:
            if row["idx"] in used:
                continue
            selected.append(row)
            if len(selected) >= max_images:
                break
    return selected


def _slug_expr(expr: str) -> str:
    slug = expr.strip()
    slug = slug.replace("(", "").replace(")", "")
    slug = slug.replace(" ", "")
    slug = slug.replace("+", "mas")
    slug = slug.replace("-", "menos")
    slug = slug.replace("*", "por")
    slug = slug.replace("/", "div")
    return slug.lower()


def generate_grun_images(
    cases: List[Dict[str, str]],
    report_dir: Path,
    max_images: int,
) -> Tuple[Dict[str, Dict[str, str]], str]:
    images: Dict[str, Dict[str, str]] = {}
    if max_images <= 0:
        return images, "Generacion de imagenes desactivada (--max-imagenes 0)."

    antlr4_bin = shutil.which("antlr4")
    java_bin = shutil.which("java")
    javac_bin = shutil.which("javac")
    gs_bin = shutil.which("gs")
    jar = _find_antlr_jar()

    missing: List[str] = []
    if not javac_bin:
        missing.append("javac")
    if not gs_bin:
        missing.append("gs")
    if not java_bin:
        missing.append("java")
    if not jar:
        missing.append("antlr-complete.jar")

    # Acepta dos formas de invocar ANTLR: comando `antlr4` o `java + jar`.
    antlr_cmd: Optional[List[str]] = None
    if antlr4_bin:
        antlr_cmd = [antlr4_bin]
    elif java_bin and jar:
        antlr_cmd = [java_bin, "-Xmx500M", "-cp", str(jar), "org.antlr.v4.Tool"]

    if antlr_cmd is None:
        missing.append("antlr4 (o java + antlr-complete.jar)")

    if missing:
        return images, "No se generaron imagenes: faltan " + ", ".join(missing) + "."

    project_root = PROJECT_ROOT
    grammar_dir = project_root / "gramatica"
    build_dir = project_root / "build" / "grun_java"
    ps_dir = (project_root / report_dir / "grun" / "ps").resolve()
    png_dir = (project_root / report_dir / "grun" / "png").resolve()

    build_dir.mkdir(parents=True, exist_ok=True)
    ps_dir.mkdir(parents=True, exist_ok=True)
    png_dir.mkdir(parents=True, exist_ok=True)

    g4_sources = [
        grammar_dir / "Aritmetica_AsocIzq.g4",
        grammar_dir / "Aritmetica_AsocDer.g4",
        grammar_dir / "Aritmetica_PrecedenciaCorrecta.g4",
        grammar_dir / "Aritmetica_PrecedenciaInvertida.g4",
    ]

    g4_files = []
    for src in g4_sources:
        if not src.exists():
            return images, f"No se generaron imagenes: falta {src}."
        target = build_dir / src.name
        shutil.copy2(src, target)
        g4_files.append(src.name)

    cp = f"{jar}:."

    step1 = _run([*antlr_cmd, "-visitor", "-no-listener", *g4_files], cwd=build_dir)
    if step1.returncode != 0:
        return images, "No se generaron imagenes: fallo compilacion ANTLR Java."

    java_sources = [p.name for p in build_dir.glob("Aritmetica_*.java")]
    if not java_sources:
        return images, "No se generaron imagenes: no se encontraron .java para TestRig."

    step2 = _run([javac_bin, "-cp", cp, *java_sources], cwd=build_dir)
    if step2.returncode != 0:
        return images, "No se generaron imagenes: fallo javac para TestRig."

    selected = _select_cases_for_images(cases, max_images)
    generated_case_count = 0
    for row in selected:
        idx = row["idx"]
        entrada = row["entrada"]
        per_case: Dict[str, str] = {}
        slug = _slug_expr(entrada)
        for variante in VARIANTES:
            ps = ps_dir / f"{variante.short}_{slug}.ps"
            png = png_dir / f"{variante.short}_{slug}.png"

            run_ps = _run(
                ["java", "-Xmx500M", "-cp", cp, "org.antlr.v4.gui.TestRig", variante.grammar, "inicio", "-ps", str(ps)],
                cwd=build_dir,
                text_input=entrada + "\n",
            )
            if run_ps.returncode != 0 or not ps.exists():
                continue

            run_png = _run(
                [
                    gs_bin,
                    "-dSAFER",
                    "-dBATCH",
                    "-dNOPAUSE",
                    "-dEPSCrop",
                    "-sDEVICE=pngalpha",
                    "-r220",
                    f"-sOutputFile={png}",
                    str(ps),
                ],
                cwd=build_dir,
            )
            if run_png.returncode == 0 and png.exists():
                per_case[variante.nombre] = f"grun/png/{png.name}"

        if per_case:
            images[idx] = per_case
            generated_case_count += 1

    return images, f"Imagenes grun generadas para {generated_case_count} caso(s)."


def build_markdown(
    entradas: List[str],
    rows: List[Dict[str, str]],
    arboles: Dict[str, Dict[str, str]],
    image_map: Dict[str, Dict[str, str]],
    image_note: str,
) -> str:
    total = len(entradas)
    dif = sum(1 for r in rows if r["diferente"] == "SI")

    out: List[str] = []
    out.append("# Tarea 3 - Comparacion de Resultados")
    out.append("")
    out.append("## Resumen")
    out.append("")
    out.append(f"- Total de casos evaluados: **{total}**")
    out.append(f"- Casos con diferencia entre gramaticas: **{dif}**")
    out.append(f"- Casos sin diferencia: **{total - dif}**")
    out.append(f"- Imagenes grun: {image_note}")
    out.append("")

    out.append("## Tabla Comparativa (Todos los Casos)")
    out.append("")
    out.append("| # | Entrada | Asoc. Izquierda | Asoc. Derecha | Prec. Normal | Prec. Invertida | Diferente |")
    out.append("|---:|---|---:|---:|---:|---:|:---:|")
    for r in rows:
        out.append(
            f"| {r['idx']} | `{r['entrada']}` | {r['asoc_izq']} | {r['asoc_der']} | {r['prec_norm']} | {r['prec_inv']} | {r['diferente']} |"
        )

    out.append("")
    out.append("## Casos Significativos")
    out.append("")
    sig = [r for r in rows if r["diferente"] == "SI"]
    if not sig:
        out.append("No se detectaron diferencias en los casos analizados.")
    else:
        for r in sig:
            out.append(
                f"- Caso {r['idx']}: `{r['entrada']}` -> "
                f"Izq={r['asoc_izq']}, Der={r['asoc_der']}, Normal={r['prec_norm']}, Invertida={r['prec_inv']}"
            )

    out.append("")
    out.append("## Imagenes Generadas con grun")
    out.append("")
    if not image_map:
        out.append("No hay imagenes disponibles en esta corrida.")
    else:
        for row in rows:
            idx = row["idx"]
            if idx not in image_map:
                continue
            if not image_map[idx]:
                continue
            out.append(f"### Caso {idx}: `{row['entrada']}`")
            out.append("")
            for nombre in ("Asoc. Izquierda", "Asoc. Derecha", "Prec. Normal", "Prec. Invertida"):
                rel = image_map[idx].get(nombre)
                if rel:
                    out.append(f"- **{nombre}**")
                    out.append("")
                    out.append(f"  ![{nombre} caso {idx}]({rel})")
                    out.append("")

    out.append("")
    out.append("## Muestra de Arboles Sintacticos")
    out.append("")
    muestra = min(3, len(entradas))
    for i in range(muestra):
        key = str(i + 1)
        out.append(f"### Caso {key}: `{rows[i]['entrada']}`")
        out.append("")
        for nombre in ("Asoc. Izquierda", "Asoc. Derecha", "Prec. Normal", "Prec. Invertida"):
            out.append(f"- **{nombre}**: `{arboles[key][nombre]}`")
        out.append("")

    return "\n".join(out) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compara resultados entre 4 gramaticas y genera reporte.")
    parser.add_argument("input", nargs="?", default="entradas/entrada_tarea3.txt", help="Archivo de entradas")
    parser.add_argument("--max-imagenes", type=int, default=8, help="Cantidad maxima de casos a renderizar con grun")
    parser.add_argument("--sin-imagenes", action="store_true", help="No generar imagenes grun")
    return parser.parse_args()


def main():
    args = parse_args()
    entradas_path = Path(args.input)
    if not entradas_path.is_absolute():
        entradas_path = PROJECT_ROOT / entradas_path
    reporte_path = Path("reportes/tarea_3_analisis.md")
    if not reporte_path.is_absolute():
        reporte_path = PROJECT_ROOT / reporte_path

    if not entradas_path.exists():
        raise FileNotFoundError(f"No se encontro archivo de entradas: {entradas_path}")

    entradas = [ln.strip() for ln in entradas_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    rows: List[Dict[str, str]] = []
    arboles: Dict[str, Dict[str, str]] = {}

    print("Generando comparacion de resultados por gramatica...")
    print(f"Total de entradas: {len(entradas)}")

    for idx, entrada in enumerate(entradas, start=1):
        resultados: Dict[str, str] = {}
        arboles[str(idx)] = {}
        valores: List[str] = []

        for var in VARIANTES:
            value, err, tree = parse_eval(entrada, var)
            if err:
                resultados[var.nombre] = "ERROR"
                valores.append("ERROR")
            else:
                resultados[var.nombre] = str(value)
                valores.append(str(value))
            arboles[str(idx)][var.nombre] = tree

        rows.append(
            {
                "idx": str(idx),
                "entrada": entrada,
                "asoc_izq": resultados["Asoc. Izquierda"],
                "asoc_der": resultados["Asoc. Derecha"],
                "prec_norm": resultados["Prec. Normal"],
                "prec_inv": resultados["Prec. Invertida"],
                "diferente": "SI" if len(set(valores)) > 1 else "NO",
            }
        )

    image_map: Dict[str, Dict[str, str]] = {}
    image_note = "No solicitado."
    if not args.sin_imagenes:
        image_map, image_note = generate_grun_images(rows, reporte_path.parent, args.max_imagenes)

    reporte_path.parent.mkdir(parents=True, exist_ok=True)
    reporte = build_markdown(entradas, rows, arboles, image_map, image_note)
    reporte_path.write_text(reporte, encoding="utf-8")

    dif = sum(1 for r in rows if r["diferente"] == "SI")
    print(f"Reporte generado en: {reporte_path}")
    print(f"Casos con diferencia: {dif}/{len(rows)}")
    print(image_note)


if __name__ == "__main__":
    main()
