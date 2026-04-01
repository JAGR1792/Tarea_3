# Tarea 3: Asociatividad y Precedencia en Gramáticas Aritméticas

## Descripción General

Esta Tarea implementa un análisis de cómo varían los resultados de expresiones aritméticas según la **asociatividad** y **precedencia** de la gramática utilizada.

Se crearon **4 versiones independientes** de gramáticas aritméticas usando ANTLR4:
1. **Asociatividad por Izquierda** - Operadores se evalúan de izquierda → derecha
2. **Asociatividad por Derecha** - Operadores se evalúan de derecha → izquierda
3. **Precedencia Correcta** - Matemática estándar: `*`, `/` antes que `+`, `-`
4. **Precedencia Invertida** - Opuesto: `+`, `-` antes que `*`, `/`

---

##  Estructura del Proyecto

```
Tareas (rama: Tarea_3)/
│
├── gramatica/                                    # Definiciones ANTLR4
│   ├── Aritmetica_AsocIzq.g4                    # Gramática con asoc. izquierda
│   ├── Aritmetica_AsocDer.g4                    # Gramática con asoc. derecha
│   ├── Aritmetica_PrecedenciaCorrecta.g4        # Precedencia matemática
│   └── Aritmetica_PrecedenciaInvertida.g4       # Precedencia invertida
│
├── analizadores/
│   ├── antlr_generado/                          # Parsers generados automáticamente
│   │   ├── AsocIzq/                             # Parser para asoc. izquierda
│   │   │   ├── Aritmetica_AsocIzqLexer.py
│   │   │   ├── Aritmetica_AsocIzqParser.py
│   │   │   └── Aritmetica_AsocIzqVisitor.py
│   │   ├── AsocDer/                             # Parser para asoc. derecha
│   │   ├── PrecedenciaCorrecta/                 # Parser para prec. correcta
│   │   └── PrecedenciaInvertida/                # Parser para prec. invertida
│   │
│   └── analizador_tarea3.py                     # Script principal de análisis
│
├── entradas/
│   └── entrada_tarea3.txt                       # 30 cadenas de prueba
│
├── reportes/
│   └── tarea_3_analisis.md                      # Análisis completo y resultados
│
├── requirements.txt                             # Dependencias Python
├── README.md                                    # Este archivo
└── .venv/                                       # Entorno virtual Python
```

---

## Requisitos Previos

### Versiones Requeridas
- **Python**: 3.7 o superior
- **ANTLR4**: 4.13.2 (o compatible)
- **pip**: para gestionar paquetes Python

### Verificar Instalación

```bash
# Verificar Python
python3 --version

# Verificar ANTLR4
antlr4 -version

# Si ANTLR4 no está instalado, se instala automáticamente en Linux
```

---

## Instalación y Configuración

### 1. Clonar el Repositorio

```bash
git clone https://github.com/JAGR1792/Tareas.git
cd Tareas
git fetch --all
git switch Tarea_3
git pull --ff-only
```

### 2. Crear Entorno Virtual

```bash
# Crear entorno virtual Python
python3 -m venv .venv

# Activar entorno (Linux/Mac)
source .venv/bin/activate

# Activar entorno (Windows)
# .venv\Scripts\activate
```

### 3. Instalar Dependencias

```bash
# Instalar el runtime de ANTLR4 para Python
pip install antlr4-python3-runtime

# Opcional: actualizar pip
pip install --upgrade pip
```

---

## 🔨 Compilación de Gramáticas ANTLR4

### ¿Qué es una Gramática ANTLR4?

Una gramática ANTLR4 (archivo `.g4`) define las **reglas sintácticas** de un lenguaje. ANTLR4 (ANother Tool for Language Recognition) genera automáticamente un **parser** que puede reconocer y analizar textos que sigan esa gramática.

### Estructura de una Gramática ANTLR4

```antlr
grammar NombreGramatica;

// Punto de entrada (primera regla a emparejar)
inicio: expresion EOF;

// Reglas sintácticas
expresion
    : termino (SUMA termino)*
    ;

termino
    : factor (MUL factor)*
    ;

factor
    : NUMERO
    | LPAREN expresion RPAREN
    ;

// Tokens (elementos básicos)
SUMA: '+';
MUL: '*';
LPAREN: '(';
RPAREN: ')';
NUMERO: [0-9]+;
WS: [ \t\n\r]+ -> skip;
```

### Compilar Gramáticas Manualmente

```bash
# Ejecutar desde la raíz del repositorio (directorio Tareas)
pwd

# Compilar Asociatividad por Izquierda
cd gramatica
antlr4 -Dlanguage=Python3 -visitor -no-listener \
  -o ../analizadores/antlr_generado/AsocIzq \
  Aritmetica_AsocIzq.g4

# Compilar Asociatividad por Derecha
antlr4 -Dlanguage=Python3 -visitor -no-listener \
  -o ../analizadores/antlr_generado/AsocDer \
  Aritmetica_AsocDer.g4

# Compilar Precedencia Correcta
antlr4 -Dlanguage=Python3 -visitor -no-listener \
  -o ../analizadores/antlr_generado/PrecedenciaCorrecta \
  Aritmetica_PrecedenciaCorrecta.g4

# Compilar Precedencia Invertida
antlr4 -Dlanguage=Python3 -visitor -no-listener \
  -o ../analizadores/antlr_generado/PrecedenciaInvertida \
  Aritmetica_PrecedenciaInvertida.g4

cd ..
```

### Parámetros de Compilación ANTLR4 Explicados

| Parámetro | Significado |
|-----------|-------------|
| `-Dlanguage=Python3` | Genera código para Python 3 |
| `-visitor` | Crea un patrón Visitor para procesar el árbol |
| `-no-listener` | No genera Listeners (no los usamos) |
| `-o <directorio>` | Directorio de salida para archivos generados |

### Archivos Generados por ANTLR4

Para cada gramática, ANTLR4 genera:

```
NombreGramaticaLexer.py         # Análisis léxico (tokenización)
NombreGramaticaParser.py        # Análisis sintáctico (parsing)
NombreGramaticaVisitor.py       # Base para procesar el árbol
NombreGramatica.tokens          # Tabla de tokens
NombreGramatica.interp          # Información de interpretación
```

---

## Ejecución

### Flujo 1: Ejecución estándar (sin cambios de gramática)

```bash
source .venv/bin/activate
python analizador_tarea3.py --max-imagenes 6 | tee reportes/salida_tarea3.txt
```

Este flujo:
1. Lee `entradas/entrada_tarea3.txt`.
2. Analiza cada cadena con las 4 gramáticas.
3. Muestra árboles y comparativas en consola.
4. Guarda evidencia de ejecución en `reportes/salida_tarea3.txt`.
5. Genera e inserta automáticamente imágenes `grun` en `reportes/tarea_3_analisis.md` para un subconjunto de casos.

Ejemplos adicionales:

```bash
# Usar archivo de entradas alterno
python analizador_tarea3.py entradas/entrada_tarea3.txt --max-imagenes 4

# Generar solo tabla (sin imágenes)
python analizador_tarea3.py --sin-imagenes

# Forzar más casos con imágenes (más lento)
python analizador_tarea3.py --max-imagenes 10
```

### Flujo 2: Actualización de entradas y regeneración del análisis

```bash
# Editar entradas
nano entradas/entrada_tarea3.txt

# Volver a ejecutar análisis con las nuevas entradas
source .venv/bin/activate
python analizador_tarea3.py | tee reportes/salida_tarea3.txt
```

En este flujo no se recompila ANTLR, porque las gramáticas no cambiaron.

### Flujo 3: Cambio en gramáticas (.g4) y regeneración completa

```bash
source .venv/bin/activate

# Regenerar parsers Python desde la raíz del repositorio
cd gramatica
antlr4 -Dlanguage=Python3 -visitor -no-listener -o ../analizadores/antlr_generado/AsocIzq Aritmetica_AsocIzq.g4
antlr4 -Dlanguage=Python3 -visitor -no-listener -o ../analizadores/antlr_generado/AsocDer Aritmetica_AsocDer.g4
antlr4 -Dlanguage=Python3 -visitor -no-listener -o ../analizadores/antlr_generado/PrecedenciaCorrecta Aritmetica_PrecedenciaCorrecta.g4
antlr4 -Dlanguage=Python3 -visitor -no-listener -o ../analizadores/antlr_generado/PrecedenciaInvertida Aritmetica_PrecedenciaInvertida.g4
cd ..

# Ejecutar nuevamente el análisis
python analizador_tarea3.py | tee reportes/salida_tarea3.txt
```

### Flujo 4: Generación de árboles gráficos con grun (PS + PNG)

```bash
# Ejecutar desde la raíz del repositorio
mkdir -p build/grun_java reportes/grun/ps reportes/grun/png
cd build/grun_java

# Copiar gramáticas al área de build (ordenado)
cp ../../gramatica/Aritmetica_AsocIzq.g4 .
cp ../../gramatica/Aritmetica_AsocDer.g4 .
cp ../../gramatica/Aritmetica_PrecedenciaCorrecta.g4 .
cp ../../gramatica/Aritmetica_PrecedenciaInvertida.g4 .

# 1) Generar clases Java para TestRig (grun)
antlr4 -visitor -no-listener Aritmetica_AsocIzq.g4 Aritmetica_AsocDer.g4 Aritmetica_PrecedenciaCorrecta.g4 Aritmetica_PrecedenciaInvertida.g4
javac -cp "/usr/local/lib/antlr-4.13.2-complete.jar:." *.java

# 3) Generar PS para una cadena de precedencia
echo "3 + 4 * 5" | grun Aritmetica_AsocIzq inicio -ps ../../reportes/grun/ps/asoc_izq_3mas4por5.ps
echo "3 + 4 * 5" | grun Aritmetica_AsocDer inicio -ps ../../reportes/grun/ps/asoc_der_3mas4por5.ps
echo "3 + 4 * 5" | grun Aritmetica_PrecedenciaCorrecta inicio -ps ../../reportes/grun/ps/prec_ok_3mas4por5.ps
echo "3 + 4 * 5" | grun Aritmetica_PrecedenciaInvertida inicio -ps ../../reportes/grun/ps/prec_inv_3mas4por5.ps

# 4) Generar PS para una cadena de asociatividad
echo "10 - 5 - 2" | grun Aritmetica_AsocIzq inicio -ps ../../reportes/grun/ps/asoc_izq_10menos5menos2.ps
echo "10 - 5 - 2" | grun Aritmetica_AsocDer inicio -ps ../../reportes/grun/ps/asoc_der_10menos5menos2.ps

# 5) Convertir PS a PNG recortado
for f in ../../reportes/grun/ps/*.ps; do
  name="$(basename "$f" .ps)"
  gs -dSAFER -dBATCH -dNOPAUSE -dEPSCrop -sDEVICE=pngalpha -r220 \
    -sOutputFile="../../reportes/grun/png/${name}.png" "$f"
done

cd ../..
```

Nota: este flujo manual es opcional. El script `analizador_tarea3.py` ya integra generación automática de imágenes `grun` cuando se usa `--max-imagenes`.

### Flujo 4.1: Comandos estilo profesor (ANTLR + grun -tree)

Equivalente al patrón:

```bash
antlr4 -no-listener Data.g4
javac Data*.java
grun Data file -tree t.data
```

Adaptado a este repositorio:

```bash
cd build/grun_java

# Generar Java para una gramática concreta
antlr4 -no-listener Aritmetica_PrecedenciaCorrecta.g4

# Compilar Java generado
javac -cp "/usr/local/lib/antlr-4.13.2-complete.jar:." Aritmetica_PrecedenciaCorrecta*.java

# Ver árbol en consola (-tree) estilo profesor (una cadena)
echo "3 + 4 * 5" | grun Aritmetica_PrecedenciaCorrecta inicio -tree

# Alternativa usando archivo de una sola línea
head -n 1 ../../entradas/entrada_tarea3_rapida.txt | grun Aritmetica_PrecedenciaCorrecta inicio -tree

cd ../..
```

Para evitar demoras altas en renderizado de imágenes, se recomienda usar `entradas/entrada_tarea3_rapida.txt` durante pruebas de `grun`.

### Flujo 5: Verificación rápida de artefactos generados

```bash
# Ver reporte de consola
wc -l reportes/salida_tarea3.txt

# Ver imágenes generadas por grun
ls -1 reportes/grun/ps
ls -1 reportes/grun/png

# Ver estado de cambios en git
git status --short
```

---

##  Cómo Funciona Todo

### Flujo General del Programa

```
entradas/entrada_tarea3.txt
          ↓
    [30 cadenas]
          ↓
    ┌─────────────────────────────────────┐
    │ analizador_tarea3.py                │
    │                                     │
    │  Para CADA cadena:                  │
    │  ├─→ CadaLexer.tokenizar()          │
    │  ├─→ CadaParser.analizar()          │
    │  ├─→ Generar árbol sintáctico       │
    │  └─→ Mostrar resultados             │
    │                                     │
    └─────────────────────────────────────┘
          ↓
  Árboles sintácticos de todas las versiones
```

### Paso 1: Tokenización (Análisis Léxico)

El **Lexer** convierte la entrada string en **tokens**:

```
Entrada:  "3 + 4 * 5"
          ↓ (Lexer)
Tokens:   [NUMERO(3), SUMA(+), NUMERO(4), MUL(*), NUMERO(5)]
```

**Ejemplo de regla en la gramática ANTLR4:**
```antlr
NUMERO: [0-9]+;      // Uno o más dígitos
SUMA: '+';
MUL: '*';
WS: [ \t\n\r]+ -> skip;  // Ignora espacios
```

### Paso 2: Parsing (Análisis Sintáctico)

El **Parser** toma los tokens y construye el **árbol sintáctico** siguiendo las reglas de la gramática.

#### Ejemplo: Precedencia Correcta

```
Entrada:  "3 + 4 * 5"
Tokens:   [3, +, 4, *, 5]

Gramática:
  expresion  → termino ((+|-) termino)*
  termino    → factor ((*|/) factor)*
  factor     → NUMERO | (expresion)

Parsing:
  expresion
    ├─ termino
    │  └─ factor(3)
    ├─ +
    ├─ termino
    │  ├─ factor(4)
    │  ├─ *
    │  └─ factor(5)
    └─ EOF

Estructura: 3 + (4 * 5)
Evaluación: 3 + 20 = 23 ✓
```

#### Ejemplo: Precedencia Invertida

```
Entrada:  "3 + 4 * 5"
Tokens:   [3, +, 4, *, 5]

Gramática (inversa):
  expresion  → termino ((*|/) termino)*
  termino    → factor ((+|-) factor)*
  factor     → NUMERO | (expresion)

Parsing:
  expresion
    ├─ termino
    │  ├─ factor(3)
    │  ├─ +
    │  └─ factor(4)
    ├─ *
    ├─ termino
    │  └─ factor(5)
    └─ EOF

Estructura: (3 + 4) * 5
Evaluación: 7 * 5 = 35
```

### Paso 3: Generación del Árbol

ANTLR4 genera la estructura del árbol automáticamente. Obtenemos:

```python
# Los parsers generados nos dan:
tree = parser.inicio()
arbol_str = Trees.toStringTree(tree, None, parser)
print(arbol_str)
# Salida: (inicio (expresion (termino (factor 3)) + (termino (factor 4) * (factor 5))) <EOF>)
```

### Paso 4: Comparación

El script compara los 4 árboles generados para la misma entrada:

```
Entrada: 10 - 5 - 2

Asoc. Izquierda:   (10 - 5) - 2 = 3
Asoc. Derecha:     10 - (5 - 2) = 7  ← Diferente resultado
Prec. Correcta:    (10 - 5) - 2 = 3  (resta es left-assoc por defecto)
Prec. Invertida:   (10 - 5) - 2 = 3  (no afecta en este caso)
```

---

##  Cadenas de Prueba (30 total)

```
3 + 4 * 5              # Precedencia básica
10 - 5 - 2             # Asociatividad con restas
2 * 3 + 4              # Multiplicación antes de suma
100 / 10 / 2           # Divisiones repetidas (izq vs decha)
( 3 + 4 ) * 5         # Paréntesis fuerzan agrupación
15 - 8 + 3             # Suma y resta combinadas
20 / 4 * 2             # Mult/Div compartidas (izq vs decha)
7 + 2 * 3 - 1          # Múltiples operadores diferentes
( 2 + 3 ) * ( 4 + 1 )  # Paréntesis anidados
100 - 50 - 25          # Restas repetidas
... (20 más)
```

Cada cadena se analiza con las 4 gramáticas para una comparación exhaustiva.

---

##  Conceptos Clave Explicados

### Asociatividad

Determina cómo se agrupan operadores **del mismo nivel** cuando aparecen consecutivos.

#### Izquierda (Left-Associative)

```
10 - 5 - 2

Se evalúa como:  (10 - 5) - 2
Pasos:           1. 10 - 5 = 5
                 2. 5 - 2 = 3
Resultado:       3
```

En ANTLR4: recursión a la izquierda
```antlr
expresion : expresion RESTA expresion;  //  Peligro: recursión infinita en Python
// Mejor:
expresion : termino (RESTA termino)*;   // ✓ Simula left-assoc
```

#### Derecha (Right-Associative)

```
10 - 5 - 2

Se evalúa como:  10 - (5 - 2)
Pasos:           1. 5 - 2 = 3
                 2. 10 - 3 = 7
Resultado:       7
```

En ANTLR4: recursión a la derecha
```antlr
expresion
    : primaria RESTA expresion   // Recursión a la derecha
    | primaria                    // Caso base
    ;
```

### Precedencia

Determina el **orden de evaluación** entre operadores **diferentes**.

#### Precedencia Correcta (Matemática)

Orden de precedencia (de menor a mayor):
1. **Suma y Resta** (menor precedencia)
2. **Multiplicación y División** (mayor precedencia)
3. **Números y Paréntesis** (máxima precedencia)

```
Expresión:  3 + 4 * 5

Evaluación:
  Paso 1: Identificar 4 * 5 (mult. tiene más precedencia)
  Paso 2: Multiplicar: 4 * 5 = 20
  Paso 3: Sumar: 3 + 20 = 23

Matemáticamente correcto ✓
```

Implementación en ANTLR4:
```antlr
// Reglas en orden de MENOR a MAYOR precedencia

// Nivel 1: suma y resta (MENOR precedencia)
expresion
    : termino ((SUMA | RESTA) termino)*
    ;

// Nivel 2: multiplicación y división (MAYOR precedencia)
termino
    : factor ((MUL | DIV) factor)*
    ;

// Nivel 3: factores (MÁXIMA precedencia)
factor
    : NUMERO
    | LPAREN expresion RPAREN
    ;
```

**Regla de oro:** Cuanto más profunda la regla en la gramática, MAYOR su precedencia.

#### Precedencia Invertida

Invertimos el orden:

```
Expresión:  3 + 4 * 5

Evaluación:
  Paso 1: Identificar 3 + 4 (suma tiene más precedencia en esta gramática)
  Paso 2: Sumar: 3 + 4 = 7
  Paso 3: Multiplicar: 7 * 5 = 35

Matemáticamente INCORRECTO ✗
```

---

##  Estructura de Archivos

### Gramáticas

#### `gramatica/Aritmetica_AsocIzq.g4`
Asociatividad por izquierda con recursión a la izquierda implícita.

#### `gramatica/Aritmetica_AsocDer.g4`
Asociatividad por derecha con recursión a la derecha explícita.

#### `gramatica/Aritmetica_PrecedenciaCorrecta.g4`
Precedencia correcta: 3 niveles de reglas (suma → multiplicación → factores).

#### `gramatica/Aritmetica_PrecedenciaInvertida.g4`
Precedencia invertida: 3 niveles al revés (multiplicación → suma → factores).

### Script Principal

#### `analizador_tarea3.py`
```python
# Componentes principales:

class AnalizadorTarea3:
    """Orquesta todos los análisis."""
    
    def analizar_asoc_izq(entrada): ...
    def analizar_asoc_der(entrada): ...
    def analizar_precedencia_correcta(entrada): ...
    def analizar_precedencia_invertida(entrada): ...
    def generar_reporte_simple(): ...

# Flujo:
# 1. Leer entradas desde archivo
# 2. Para cada entrada:
#    - Tokenizar con Lexer
#    - Parsear con Parser
#    - Generar árbol sintáctico
# 3. Mostrar comparativa
```

---

##  Resultados Esperados

### Tabla Comparativa Entrada `3 + 4 * 5`

| Gramática | Árbol Sintáctico | Estructura | Evaluación | Resultado |
|-----------|------------------|-----------|-----------|-----------|
| **Asoc. Izquierda** | `(expr mult + mult)` | `3 + (4*5)` | 3 + 20 | **23** ✓ |
| **Asoc. Derecha** | `(expr prim + expr)` | `(3+4)*5` | 7 * 5 | **35** |
| **Prec. Correcta** | `(expr term + term)` | `3 + (4*5)` | 3 + 20 | **23** ✓ |
| **Prec. Invertida** | `(expr term term)` | `(3+4)*5` | 7 * 5 | **35** |

### Salida Esperada

```
================================================================================
PRUEBA 1/30: 3 + 4 * 5
================================================================================

=== ANÁLISIS 1: Asociatividad por IZQUIERDA ===
Entrada: 3 + 4 * 5
Árbol: (inicio (expresion (multiplicacion (primaria 3)) + 
(multiplicacion (primaria 4) * (primaria 5))) <EOF>)

=== ANÁLISIS 2: Asociatividad por DERECHA ===
Entrada: 3 + 4 * 5
Árbol: (inicio (expresion (primaria 3) + (expresion (primaria 4))) * 5)

=== ANÁLISIS 3: Precedencia CORRECTA (matemática) ===
Entrada: 3 + 4 * 5
Árbol: (inicio (expresion (termino (factor 3)) + (termino (factor 4) * 
(factor 5))) <EOF>)

=== ANÁLISIS 4: Precedencia INVERTIDA ===
Entrada: 3 + 4 * 5
Árbol: (inicio (expresion (termino (factor 3) + (factor 4)) * 
(termino (factor 5))) <EOF>)

ÁRBOLES SINTÁCTICOS GENERADOS:
```

---

##  Casos de Prueba Específicos

### Caso 1: `10 - 5 - 2` (Prueba de Asociatividad)

**Con Asoc. Izquierda:**
```
Árbol: (expr mult RESTA mult RESTA mult)
Evaluación: (10 - 5) - 2 = 5 - 2 = 3
```

**Con Asoc. Derecha:**
```
Árbol: (expr prim RESTA (expr prim RESTA prim))
Evaluación: 10 - (5 - 2) = 10 - 3 = 7
```

### Caso 2: `2 * 3 + 4` (Precedencia)

**Precedencia Correcta:**
```
2 * 3 + 4 = (2 * 3) + 4 = 6 + 4 = 10
```

**Precedencia Invertida:**
```
2 * 3 + 4 = 2 * (3 + 4) = 2 * 7 = 14
```

### Caso 3: `( ( 2 + 3 ) * 4 )` (Paréntesis Anidados)

Los paréntesis **fuerzan la agrupación** independientemente de la precedencia:
```
Todas las gramáticas: ((2 + 3) * 4) = (5 * 4) = 20
```

---

##  Solución de Problemas

### Problema: `ModuleNotFoundError: No module named 'antlr4'`

**Solución:**
```bash
pip install antlr4-python3-runtime
```

### Problema: `FileNotFoundError: [Errno 2] No such file or directory: 'entradas/entrada_tarea3.txt'`

**Solución:**
```bash
# Asegurar que estás en el directorio correcto
cd /path/to/Tareas
python analizador_tarea3.py
```

### Problema: `antlr4: command not found`

**Linux/Mac:**
```bash
# Instalar antlr4 desde el gestor de paquetes
sudo apt install antlr4    # Debian/Ubuntu
brew install antlr         # macOS
```

**Windows (con Java instalado):**
```bash
# Descargar antlr4-4.13.2-complete.jar de antlr.org
# Crear un script batch o usar desde VS Code
```

---

##  Archivos de Referencia

### Entrada: `entradas/entrada_tarea3.txt`

30 cadenas de prueba:

```
1.  3 + 4 * 5              # Precedencia básica
2.  10 - 5 - 2             # Asociatividad (resta repetida)
3.  2 * 3 + 4              # Multiplicación antes de suma
4.  100 / 10 / 2           # Divisiones repetidas
5.  ( 3 + 4 ) * 5         # Paréntesis simples
6.  15 - 8 + 3             # Suma y resta alternadas
7.  20 / 4 * 2             # Mult/Div en el mismo nivel
8.  7 + 2 * 3 - 1          # Múltiples operadores
9.  ( 2 + 3 ) * ( 4 + 1 )  # Paréntesis múltiples
10. 100 - 50 - 25          # Restas encadenadas
... (20 más)
```

### Reporte: `reportes/tarea_3_analisis.md`

Análisis completo con:
- Explicación de gramáticas individuales
- Árboles sintácticos de referencia
- Tablas comparativas
- Ejemplos paso a paso
- Conclusiones teóricas

---

##  Referencia Rápida

### Compilar gramáticas

```bash
antlr4 -Dlanguage=Python3 -visitor -no-listener \
  -o analizadores/antlr_generado/AsocIzq gramatica/Aritmetica_AsocIzq.g4

antlr4 -Dlanguage=Python3 -visitor -no-listener \
  -o analizadores/antlr_generado/AsocDer gramatica/Aritmetica_AsocDer.g4

antlr4 -Dlanguage=Python3 -visitor -no-listener \
  -o analizadores/antlr_generado/PrecedenciaCorrecta gramatica/Aritmetica_PrecedenciaCorrecta.g4

antlr4 -Dlanguage=Python3 -visitor -no-listener \
  -o analizadores/antlr_generado/PrecedenciaInvertida gramatica/Aritmetica_PrecedenciaInvertida.g4
```

### Ejecutar análisis

```bash
python analizador_tarea3.py
```

### Ver cadenas de prueba

```bash
cat entradas/entrada_tarea3.txt | nl
```

### Leer reporte detallado

```bash
less reportes/tarea_3_analisis.md
# o
cat reportes/tarea_3_analisis.md | less
```

---

##  Conceptos Teóricos

### Árbol de Análisis Sintáctico (Parse Tree)

Representa cómo la gramática **interpreta** una cadena de entrada:

```
Nodo raíz: inicio
├─ Nodo: expresion
│  ├─ Nodo: termino
│  │  └─ Nodo: factor
│  │     └─ Hoja: 3
│  ├─ Hoja: +
│  └─ Nodo: termino
│     ├─ Nodo: factor
│     │  └─ Hoja: 4
│     ├─ Hoja: *
│     └─ Nodo: factor
│        └─ Hoja: 5
└─ Hoja: <EOF>
```

La posición en el árbol determina el **orden de evaluación**.

### Gramáticas Sin Contexto (Context-Free Grammar, CFG)

ANTLR4 usa CFG, donde cada regla tiene la forma:

```
No-terminal → secuencia de terminales y no-terminales
```

Ejemplo:
```antlr
expresion → termino SUMA termino
termino → factor MUL factor
```

---

## Para Aprender Más

- **ANTLR4 Official:** https://www.antlr.org/
- **The Definitive ANTLR4 Reference:** Parr et al.
- **Compiler Design (Precedencia):** https://en.wikipedia.org/wiki/Operator-precedence_grammar

---

## Autor

**Jorge** (JAGR1792) - 2026-03-31

Rama: `Tarea_3`  
Estado: ✓ Completo

---


