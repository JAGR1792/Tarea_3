"""
Analizador de Asociatividad y Precedencia en Gramáticas Aritméticas.

Este script prueba 4 versiones de una gramática aritmética:
1. Asociatividad por izquierda (predeterminada)
2. Asociatividad por derecha
3. Precedencia correcta (matemática: *, / antes que +, -)
4. Precedencia invertida (+, - antes que *, /)

Se usa la entrada: 3 + 4 * 5
Para visualizar cómo varían los árboles sintácticos.
"""

import sys
from pathlib import Path
from antlr4 import InputStream, CommonTokenFactory, CommonTokenStream
from antlr4.tree.Trees import Trees

# Añadir rutas de los parsers generados
parser_paths = [
    Path('analizadores/antlr_generado/AsocIzq'),
    Path('analizadores/antlr_generado/AsocDer'),
    Path('analizadores/antlr_generado/PrecedenciaCorrecta'),
    Path('analizadores/antlr_generado/PrecedenciaInvertida'),
]

for p in parser_paths:
    sys.path.insert(0, str(p))

# Importar los parsers y lexers generados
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


class EvaluadorAritmetico(object):
    """Visitor para evaluar expresiones aritméticas."""
    
    def visitNumero(self, ctx):
        return int(ctx.NUMERO().getText())
    
    def visitParentesis(self, ctx):
        # Para AsocIzq
        if hasattr(ctx, 'expresion'):
            return self.visit(ctx.expresion())
        return None
    
    def visitSumaResta(self, ctx):
        children = list(ctx.getChildren())
        result = self.visit(children[0])
        
        i = 1
        while i < len(children):
            op = children[i].getText()
            operando = self.visit(children[i + 1])
            
            if op == '+':
                result += operando
            elif op == '-':
                result -= operando
            
            i += 2
        
        return result
    
    def visitMulDiv(self, ctx):
        children = list(ctx.getChildren())
        result = self.visit(children[0])
        
        i = 1
        while i < len(children):
            op = children[i].getText()
            operando = self.visit(children[i + 1])
            
            if op == '*':
                result *= operando
            elif op == '/':
                result //= operando  # División entera
            
            i += 2
        
        return result
    
    def visitBase(self, ctx):
        return self.visit(ctx.getChild(0))


class AnalizadorTarea3:
    def __init__(self):
        self.resultados = {}
        self.arboles = {}
    
    def analizar_asoc_izq(self, entrada):
        """Analiza con Asociatividad por Izquierda."""
        print("\n=== ANÁLISIS 1: Asociatividad por IZQUIERDA ===")
        print(f"Entrada: {entrada}")
        
        input_stream = InputStream(entrada)
        lexer = Aritmetica_AsocIzqLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = Aritmetica_AsocIzqParser(stream)
        
        tree = parser.inicio()
        
        # Imprimir árbol
        print(f"Árbol: {Trees.toStringTree(tree, None, parser)}")
        
        # Detallar estructura
        self._detallar_arbol(tree, parser, "AsocIzq")
        
        self.arboles['AsocIzq'] = Trees.toStringTree(tree, None, parser)
        self.resultados['AsocIzq'] = tree
    
    def analizar_asoc_der(self, entrada):
        """Analiza con Asociatividad por Derecha."""
        print("\n=== ANÁLISIS 2: Asociatividad por DERECHA ===")
        print(f"Entrada: {entrada}")
        
        input_stream = InputStream(entrada)
        lexer = Aritmetica_AsocDerLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = Aritmetica_AsocDerParser(stream)
        
        tree = parser.inicio()
        
        print(f"Árbol: {Trees.toStringTree(tree, None, parser)}")
        
        self._detallar_arbol(tree, parser, "AsocDer")
        
        self.arboles['AsocDer'] = Trees.toStringTree(tree, None, parser)
        self.resultados['AsocDer'] = tree
    
    def analizar_precedencia_correcta(self, entrada):
        """Analiza con Precedencia Correcta (matemática)."""
        print("\n=== ANÁLISIS 3: Precedencia CORRECTA (matemática) ===")
        print(f"Entrada: {entrada}")
        
        input_stream = InputStream(entrada)
        lexer = Aritmetica_PrecedenciaCorrectaLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = Aritmetica_PrecedenciaCorrectaParser(stream)
        
        tree = parser.inicio()
        
        print(f"Árbol: {Trees.toStringTree(tree, None, parser)}")
        
        self._detallar_arbol(tree, parser, "PrecedenciaCorrecta")
        
        self.arboles['PrecedenciaCorrecta'] = Trees.toStringTree(tree, None, parser)
        self.resultados['PrecedenciaCorrecta'] = tree
    
    def analizar_precedencia_invertida(self, entrada):
        """Analiza con Precedencia Invertida."""
        print("\n=== ANÁLISIS 4: Precedencia INVERTIDA ===")
        print(f"Entrada: {entrada}")
        
        input_stream = InputStream(entrada)
        lexer = Aritmetica_PrecedenciaInvertidaLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = Aritmetica_PrecedenciaInvertidaParser(stream)
        
        tree = parser.inicio()
        
        print(f"Árbol: {Trees.toStringTree(tree, None, parser)}")
        
        self._detallar_arbol(tree, parser, "PrecedenciaInvertida")
        
        self.arboles['PrecedenciaInvertida'] = Trees.toStringTree(tree, None, parser)
        self.resultados['PrecedenciaInvertida'] = tree
    
    def _detallar_arbol(self, ctx, parser, nombre_version):
        """Imprime estructura detallada del árbol."""
        def imprimir_recursivo(node, indent=0):
            if isinstance(node, str):
                print("  " * indent + f"'{node}'")
            else:
                if hasattr(node, 'getChildCount'):
                    for i in range(node.getChildCount()):
                        child = node.getChild(i)
                        if hasattr(child, 'symbol') and child.symbol.text:
                            print("  " * indent + f"└─ {child.symbol.text}")
                        elif hasattr(child, 'getText'):
                            print("  " * indent + f"└─ {child.getText()}")
        
        print(f"\nEstructura detallada ({nombre_version}):")
        imprimir_recursivo(ctx, 0)
    
    def generar_reporte_simple(self):
        """Genera un reporte simple comparando los 4 árboles."""
        print("\nÁRBOLES SINTÁCTICOS GENERADOS:")
        print("-" * 80)
        
        print("\n1. Asociatividad por IZQUIERDA:")
        print(f"   {self.arboles.get('AsocIzq', 'N/A')}\n")
        
        print("2. Asociatividad por DERECHA:")
        print(f"   {self.arboles.get('AsocDer', 'N/A')}\n")
        
        print("3. Precedencia CORRECTA (matemática):")
        print(f"   {self.arboles.get('PrecedenciaCorrecta', 'N/A')}\n")
        
        print("4. Precedencia INVERTIDA:")
        print(f"   {self.arboles.get('PrecedenciaInvertida', 'N/A')}\n")
    
    def generar_reporte(self):
        """Genera un reporte comparativo."""
        print("\n" + "="*80)
        print("REPORTE COMPARATIVO DE ÁRBOLES SINTÁCTICOS")
        print("="*80)
        
        print("\nEntrada de prueba: 3 + 4 * 5\n")
        
        print("COMPARACIÓN DE ÁRBOLES:")
        print("-" * 80)
        
        for nombre, arbol in self.arboles.items():
            print(f"\n{nombre}:")
            print(f"  {arbol}\n")
        
        print("\n" + "="*80)
        print("ANÁLISIS:")
        print("="*80)
        
        print("""
1. ASOCIATIVIDAD POR IZQUIERDA vs DERECHA:
   - Izquierda: operadores se evalúan de izquierda a derecha
   - Derecha: operadores se evalúan de derecha a izquierda
   - Ejemplo con 10 - 5 - 2:
     * Izquierda: (10 - 5) - 2 = 3
     * Derecha: 10 - (5 - 2) = 7

2. PRECEDENCIA CORRECTA (5 + 4 * 5 = 23):
   - Multiplicación y división tienen mayor precedencia
   - Se evalúa como: 3 + (4 * 5) = 3 + 20 = 23
   - Árbol: suma de 3 y producto de 4*5

3. PRECEDENCIA INVERTIDA (3 + 4 * 5 = 35):
   - Suma y resta tienen mayor precedencia
   - Se evalúa como: (3 + 4) * 5 = 7 * 5 = 35
   - Árbol: producto de suma de 3+4 y 5

CONCLUSIÓN:
La estructura de una gramática determina completamente cómo se evalúa una expresión.
Cambios en asociatividad y precedencia producen árboles sintácticos diferentes.
        """)


def main():
    print("TAREA 3: ASOCIATIVIDAD Y PRECEDENCIA EN GRAMÁTICAS ARITMÉTICAS")
    print("=" * 80)
    
    # Leer cadenas de entrada desde archivo
    try:
        with open('entradas/entrada_tarea3.txt', 'r') as f:
            entradas = [linea.strip() for linea in f if linea.strip()]
    except FileNotFoundError:
        print("Error: No se encontró entradas/entrada_tarea3.txt")
        entradas = ["3 + 4 * 5"]  # Fallback
    
    print(f"\nTotal de cadenas de prueba: {len(entradas)}\n")
    
    # Procesar cada entrada
    for i, entrada in enumerate(entradas, 1):
        print(f"\n{'='*80}")
        print(f"PRUEBA {i}/{len(entradas)}: {entrada}")
        print(f"{'='*80}")
        
        analizador = AnalizadorTarea3()
        
        try:
            analizador.analizar_asoc_izq(entrada)
            analizador.analizar_asoc_der(entrada)
            analizador.analizar_precedencia_correcta(entrada)
            analizador.analizar_precedencia_invertida(entrada)
            analizador.generar_reporte_simple()
        
        except Exception as e:
            print(f"⚠️  Error analizando '{entrada}': {e}")
    
    print("\n" + "="*80)
    print("ANÁLISIS COMPLETO FINALIZADO")
    print("="*80)


if __name__ == "__main__":
    main()
