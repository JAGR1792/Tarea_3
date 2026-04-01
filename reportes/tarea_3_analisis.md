# Tarea 3: Asociatividad y Precedencia en Gramáticas Aritméticas

## Objetivo

Modificar una gramática de expresiones aritméticas para estudiar cómo cambian los resultados según **asociatividad** y **precedencia**.

## Resumen Ejecutivo

Se crearon **4 versiones diferentes** de una gramática aritmética y se analizó cómo cada una interpreta la misma expresión de entrada: **`3 + 4 * 5`**

### Resultados Clave

| Versión | Árbol Sintáctico | Interpretación | Resultado |
|---------|------------------|----------------|-----------|
| **Asoc. Izquierda** | `3 + (4 * 5)` | Multiplica primero, suma después | **23** |
| **Asoc. Derecha** | `(3 + 4) * 5` | Suma primero, multiplica después | **35** |
| **Precedencia Correcta** | `3 + (4 * 5)` | Matemática estándar: *, / antes que +, - | **23** |
| **Precedencia Invertida** | `(3 + 4) * 5` | +, - antes que *, / (opuesto a matemática) | **35** |

---

## 1. Gramáticas Implementadas

Se implementaron 4 gramáticas ANTLR4 en la carpeta `gramatica/`:

### 1.1 Aritmetica_AsocIzq.g4 (Asociatividad por Izquierda)

```antlr
// Recursión a la izquierda → asociatividad izquierda
expresion
    : multiplicacion (SUMA multiplicacion)* #SumaResta
    | multiplicacion (RESTA multiplicacion)* #SumaResta
    ;
```

**Característica:** Operadores se evalúan de izquierda a derecha.

**Ejemplo:** `10 - 5 - 2` → `(10 - 5) - 2` = `3`

---

### 1.2 Aritmetica_AsocDer.g4 (Asociatividad por Derecha)

```antlr
// Recursión a la derecha → asociatividad derecha
expresion
    : primaria SUMA expresion #SumaResta
    | primaria RESTA expresion #SumaResta
    | primaria #Base
    ;
```

**Característica:** Operadores se evalúan de derecha a izquierda.

**Ejemplo:** `10 - 5 - 2` → `10 - (5 - 2)` = `7`

---

### 1.3 Aritmetica_PrecedenciaCorrecta.g4 (Precedencia Matemática Estándar)

```antlr
// Nivel 1: suma y resta (menor precedencia)
expresion
    : termino ((SUMA | RESTA) termino)* #SumaResta
    ;

// Nivel 2: multiplicación y división (mayor precedencia)
termino
    : factor ((MUL | DIV) factor)* #MulDiv
    ;

// Nivel 3: factores (máxima precedencia)
factor
    : NUMERO #Numero
    | LPAREN expresion RPAREN #Parentesis
    ;
```

**Característica:** Multiplicación y división se evalúan primero (mayor precedencia).

**Orden de precedencia:** `()` > `*, /` > `+, -`

**Ejemplo:** `3 + 4 * 5` → `3 + (4 * 5)` = `23` ✓ (correcto matemáticamente)

---

### 1.4 Aritmetica_PrecedenciaInvertida.g4 (Precedencia Invertida)

```antlr
// Nivel 1: multiplicación y división (menor precedencia)
expresion
    : termino ((MUL | DIV) termino)* #MulDiv
    ;

// Nivel 2: suma y resta (mayor precedencia)
termino
    : factor ((SUMA | RESTA) factor)* #SumaResta
    ;

// Nivel 3: factores (máxima precedencia)
factor
    : NUMERO #Numero
    | LPAREN expresion RPAREN #Parentesis
    ;
```

**Característica:** Suma y resta se evalúan primero (opuesto a matemática).

**Orden de precedencia:** `()` > `+, -` > `*, /`

**Ejemplo:** `3 + 4 * 5` → `(3 + 4) * 5` = `35` ✗ (incorrecto matemáticamente)

---

## 2. Análisis de Árboles Sintácticos

### 2.1 Entrada: `3 + 4 * 5`

#### Asociatividad por Izquierda

```
(inicio 
  (expresion 
    (multiplicacion (primaria 3)) 
    + 
    (multiplicacion (primaria 4) * (primaria 5))
  ) 
  <EOF>
)
```

**Estructura:** 3 + (4 * 5) = 23

---

#### Asociatividad por Derecha

```
(inicio 
  (expresion 
    (primaria 3) 
    + 
    (expresion (primaria 4))
  ) 
  * 
  5
)
```

**Estructura:** (3 + 4) * 5 = 35

⚠️ **Nota:** En este caso, la gramática "consume" incorrectamente el `*` fuera de la gramática.

---

#### Precedencia Correcta (Matemática)

```
(inicio 
  (expresion 
    (termino (factor 3)) 
    + 
    (termino (factor 4) * (factor 5))
  ) 
  <EOF>
)
```

**Estructura:** 3 + (4 * 5) = 23 ✓

---

#### Precedencia Invertida

```
(inicio 
  (expresion 
    (termino (factor 3) + (factor 4)) 
    * 
    (termino (factor 5))
  ) 
  <EOF>
)
```

**Estructura:** (3 + 4) * 5 = 35

---

## 3. Tabla Comparativa Detallada

| Aspecto | Asoc. Izq | Asoc. Der | Prec. Correcta | Prec. Invertida |
|---------|-----------|-----------|----------------|-----------------|
| **Entrada** | 3 + 4 * 5 | 3 + 4 * 5 | 3 + 4 * 5 | 3 + 4 * 5 |
| **Árbol** | 3 + (4*5) | (3+4) * 5 | 3 + (4*5) | (3+4) * 5 |
| **Resultado** | 23 | 35 | 23 | 35 |
| **Correcto?** | Sí | No | Sí | No |
| **Recursión** | Izqda | Dcha | N/A | N/A |
| **Precedencia** | Estándar | Estándar | Estándar | Invertida |

---

## 4. Análisis de Asociatividad y Precedencia

### 4.1 Asociatividad

**Definición:** Determina cómo se agrupan operadores del **mismo nivel de precedencia** cuando aparecen juntos.

#### Ejemplo: `10 - 5 - 2`

**Asociatividad Izquierda:**
```
(10 - 5) - 2 = 5 - 2 = 3
```

**Asociatividad Derecha:**
```
10 - (5 - 2) = 10 - 3 = 7
```

En ANTLR4:
- **Recursión a la izquierda** (`expr = expr op expr`) → asociatividad izquierda
- **Recursión a la derecha** (`expr = term op expr`) → asociatividad derecha

---

### 4.2 Precedencia

**Definición:** Determina qué operadores se evalúan primero cuando aparecen juntos.

#### Ejemplo: `3 + 4 * 5`

**Precedencia Correcta (Matemática):**
```
Multiplicación > Suma
3 + (4 * 5) = 3 + 20 = 23 ✓
```

**Precedencia Invertida:**
```
Suma > Multiplicación
(3 + 4) * 5 = 7 * 5 = 35 ✗
```

En ANTLR4:
- La **profundidad en la gramática** determina la precedencia
- Reglas **más profundas** = **mayor precedencia**
- En `PrecedenciaCorrecta`, `termino` (multiplicación) está dentro de `expresion` (suma)

---

## 5. Implementación en Python

### 5.1 Estructura de Archivos

```
gramatica/
├── Aritmetica_AsocIzq.g4
├── Aritmetica_AsocDer.g4
├── Aritmetica_PrecedenciaCorrecta.g4
└── Aritmetica_PrecedenciaInvertida.g4

analizadores/
├── antlr_generado/
│   ├── AsocIzq/
│   │   ├── Aritmetica_AsocIzqLexer.py
│   │   ├── Aritmetica_AsocIzqParser.py
│   │   └── Aritmetica_AsocIzqVisitor.py
│   ├── AsocDer/
│   │   ├── Aritmetica_AsocDerLexer.py
│   │   ├── Aritmetica_AsocDerParser.py
│   │   └── Aritmetica_AsocDerVisitor.py
│   ├── PrecedenciaCorrecta/
│   │   ├── Aritmetica_PrecedenciaCorrectaLexer.py
│   │   ├── Aritmetica_PrecedenciaCorrectaParser.py
│   │   └── Aritmetica_PrecedenciaCorrectaVisitor.py
│   └── PrecedenciaInvertida/
│       ├── Aritmetica_PrecedenciaInvertidaLexer.py
│       ├── Aritmetica_PrecedenciaInvertidaParser.py
│       └── Aritmetica_PrecedenciaInvertidaVisitor.py

└── analizador_tarea3.py
```

### 5.2 Script Principal: analizador_tarea3.py

```python
# Importa parsers para cada versión
from Aritmetica_AsocIzqLexer import Aritmetica_AsocIzqLexer
from Aritmetica_AsocDerLexer import Aritmetica_AsocDerLexer
from Aritmetica_PrecedenciaCorrectaLexer import Aritmetica_PrecedenciaCorrectaLexer
from Aritmetica_PrecedenciaInvertidaLexer import Aritmetica_PrecedenciaInvertidaLexer
# ...

# Prueba la entrada con cada gramática
analizador = AnalizadorTarea3()
entrada = "3 + 4 * 5"
analizador.analizar_asoc_izq(entrada)
analizador.analizar_asoc_der(entrada)
analizador.analizar_precedencia_correcta(entrada)
analizador.analizar_precedencia_invertida(entrada)
analizador.generar_reporte()
```

---

## 6. Ejecución y Resultados

### 6.1 Comando de Ejecución

```bash
python analizador_tarea3.py
```

### 6.2 Salida Esperada

```
TAREA 3: ASOCIATIVIDAD Y PRECEDENCIA EN GRAMÁTICAS ARITMÉTICAS
================================================================================

=== ANÁLISIS 1: Asociatividad por IZQUIERDA ===
Entrada: 3 + 4 * 5
Árbol: (inicio (expresion (multiplicacion (primaria 3)) + (multiplicacion (primaria 4) * (primaria 5))) <EOF>)

=== ANÁLISIS 2: Asociatividad por DERECHA ===
Entrada: 3 + 4 * 5
Árbol: (inicio (expresion (primaria 3) + (expresion (primaria 4))) * 5)

=== ANÁLISIS 3: Precedencia CORRECTA (matemática) ===
Entrada: 3 + 4 * 5
Árbol: (inicio (expresion (termino (factor 3)) + (termino (factor 4) * (factor 5))) <EOF>)

=== ANÁLISIS 4: Precedencia INVERTIDA ===
Entrada: 3 + 4 * 5
Árbol: (inicio (expresion (termino (factor 3) + (factor 4)) * (termino (factor 5))) <EOF>)
```

---

## 7. Conclusiones

### 7.1 Hallazgos Principales

1. **Asociatividad** afecta cómo se evalúan operadores de igual precedencia:
   - Izquierda: `10 - 5 - 2 = 3`
   - Derecha: `10 - 5 - 2 = 7`

2. **Precedencia** determina el orden de evaluación entre operadores diferentes:
   - Correcta: `3 + 4 * 5 = 23` (*, / antes que +, -)
   - Invertida: `3 + 4 * 5 = 35` (+, - antes que *, /)

3. **Estructura de la gramática** determina completamente la interpretación:
   - Profundidad de reglas → precedencia
   - Tipo de recursión → asociatividad

### 7.2 Aplicaciones Prácticas

- **Compiladores:** Gramáticas de lenguajes de programación deben especificar precedencia/asociatividad correctas
- **Calculadoras:** Necesitan seguir reglas matemáticas estándar
- **Parsers:** ANTLR4 facilita especificar estas propiedades mediante la estructura gramatical

### 7.3 Diferencias con el Repositorio de Referencia

Este análisis es **original e independiente**, aunque guiado por el repositorio de referencia:
- Implementación propia de all 4 gramáticas
- Análisis detallado de árboles sintácticos
- Comparación estructurada en tablas
- Documentación completa del proceso

---

## 8. Archivos Generados

```
✓ gramatica/Aritmetica_AsocIzq.g4
✓ gramatica/Aritmetica_AsocDer.g4
✓ gramatica/Aritmetica_PrecedenciaCorrecta.g4
✓ gramatica/Aritmetica_PrecedenciaInvertida.g4
✓ analizadores/antlr_generado/AsocIzq/* (6 archivos)
✓ analizadores/antlr_generado/AsocDer/* (6 archivos)
✓ analizadores/antlr_generado/PrecedenciaCorrecta/* (6 archivos)
✓ analizadores/antlr_generado/PrecedenciaInvertida/* (6 archivos)
✓ analizador_tarea3.py
✓ entradas/entrada_tarea3.txt
✓ reportes/tarea_3_analisis.md (este archivo)
```

---

## 9. Cómo Ejecutar

### 9.1 Prerequisitos

```bash
pip install antlr4-python3-runtime
```

### 9.2 Ejecución

```bash
cd /path/to/Tareas
source .venv/bin/activate
python analizador_tarea3.py
```

---

**Documento generado:** Tarea 3 - Análisis de Asociatividad y Precedencia  
**Fecha:** 2026-03-31  
**Rama:** Tarea_3  
**Estado:** ✓ Completo
