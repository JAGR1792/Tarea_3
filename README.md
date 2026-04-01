# Tarea 3: Asociatividad y Precedencia en Gramáticas Aritméticas

## Descripción

Este proyecto analiza cómo varían los resultados de una expresión aritmética según la **asociatividad** y **precedencia** de la gramática utilizada.

Se implementaron 4 versiones de una gramática aritmética:
1. **Asociatividad por Izquierda** - Operadores se evalúan de izq → decha
2. **Asociatividad por Derecha** - Operadores se evalúan de decha → izq
3. **Precedencia Correcta** - Matemática estándar: *, / antes que +, -
4. **Precedencia Invertida** - Opuesto: +, - antes que *, /

## Estructura del Proyecto

```
.
├── gramatica/                               # Gramáticas ANTLR4
│   ├── Aritmetica_AsocIzq.g4
│   ├── Aritmetica_AsocDer.g4
│   ├── Aritmetica_PrecedenciaCorrecta.g4
│   └── Aritmetica_PrecedenciaInvertida.g4
│
├── analizadores/
│   ├── antlr_generado/                     # Parsers generados por ANTLR4
│   │   ├── AsocIzq/
│   │   ├── AsocDer/
│   │   ├── PrecedenciaCorrecta/
│   │   └── PrecedenciaInvertida/
│   └── analizador_tarea3.py                # Script principal de análisis
│
├── entradas/
│   └── entrada_tarea3.txt                  # Cadenas de prueba
│
├── reportes/
│   └── tarea_3_analisis.md                 # Reporte detallado de resultados
│
└── README.md                               # Este archivo
```

## Requisitos

- Python 3.7+
- ANTLR4 Runtime para Python: `pip install antlr4-python3-runtime`

## Instalación

```bash
# Clonar el repositorio
git clone <url>
cd Tareas

# Activar entorno virtual
source .venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

## Ejecución

### Ejecutar análisis completo

```bash
python analizador_tarea3.py
```

Este comando:
- Analiza la entrada `3 + 4 * 5` con las 4 gramáticas
- Muestra el árbol sintáctico de cada una
- Genera un reporte comparativo

### Cadenas de prueba

Las cadenas de prueba se encuentran en `entradas/entrada_tarea3.txt`:

```
3 + 4 * 5          # Ejemplo principal
10 - 5 - 2         # Prueba de asociatividad
2 * 3 + 4          # Variación del orden
100 / 10 / 2       # División repetida
( 3 + 4 ) * 5     # Con paréntesis
```

## Resultados Clave

| Versión | Entrada | Árbol | Resultado |
|---------|---------|-------|-----------|
| Asoc. Izquierda | 3 + 4 * 5 | 3 + (4*5) | 23 |
| Asoc. Derecha | 3 + 4 * 5 | (3+4) * 5 | 35 |
| Precedencia Correcta | 3 + 4 * 5 | 3 + (4*5) | **23 ✓** |
| Precedencia Invertida | 3 + 4 * 5 | (3+4) * 5 | 35 |

## Conceptos Clave

### Asociatividad
- **Izquierda:** `10 - 5 - 2 = (10 - 5) - 2 = 3`
- **Derecha:** `10 - 5 - 2 = 10 - (5 - 2) = 7`

### Precedencia
- **Correcta (Matemática):** Multiplicación/división antes de suma/resta
  - `3 + 4 * 5 = 3 + (4 * 5) = 23` ✓
- **Invertida:** Suma/resta antes de multiplicación/división
  - `3 + 4 * 5 = (3 + 4) * 5 = 35` ✗

## Archivos Principales

### Gramáticas ANTLR4

- **Aritmetica_AsocIzq.g4** - Recursión a la izquierda
- **Aritmetica_AsocDer.g4** - Recursión a la derecha
- **Aritmetica_PrecedenciaCorrecta.g4** - Jerarquía de reglas correcta
- **Aritmetica_PrecedenciaInvertida.g4** - Jerarquía invertida

### Script Principal

- **analizador_tarea3.py** - Implementa `AnalizadorTarea3` que:
  - Carga cada parser
  - Analiza la entrada
  - Genera árboles sintácticos
  - Compara resultados

### Reporte

- **tarea_3_analisis.md** - Análisis completo con:
  - Explicación de gramáticas
  - Árboles sintácticos detallados
  - Tablas comparativas
  - Conclusiones

## Análisis de Asociatividad

```antlr
// Asociatividad por IZQUIERDA (recursión a la izquierda)
expresion
    : multiplicacion (SUMA multiplicacion)*
    ;

// Asociatividad por DERECHA (recursión a la derecha)
expresion
    : primaria SUMA expresion
    | primaria
    ;
```

## Análisis de Precedencia

```antlr
// PRECEDENCIA CORRECTA
expresion  → suma/resta (menor precedencia)
 └─ termino → multiplicación/división (mayor precedencia)
     └─ factor → números/paréntesis (máxima precedencia)

// PRECEDENCIA INVERTIDA
expresion  → multiplicación/división (menor precedencia)
 └─ termino → suma/resta (mayor precedencia)
     └─ factor → números/paréntesis (máxima precedencia)
```

## Interpretación de Resultados

### Ejemplo: `3 + 4 * 5`

**Precedencia Correcta:**
```
Árbol: (expresion (termino (factor 3)) + (termino (factor 4) * (factor 5)))
Valor: 3 + (4 * 5) = 3 + 20 = 23 ✓
```

**Precedencia Invertida:**
```
Árbol: (expresion (termino (factor 3) + (factor 4)) * (termino (factor 5)))
Valor: (3 + 4) * 5 = 7 * 5 = 35
```

## Conclusiones

1. **La estructura gramatical determina la interpretación** de cualquier expresión
2. **Asociatividad y precedencia son propiedades independientes** pero ambas afectan los resultados
3. **En ANTLR4:**
   - Profundidad de reglas = precedencia
   - Tipo de recursión = asociatividad
4. **Importancia:** Los parsers de lenguajes reales deben especificar estas propiedades correctamente

## Generación de Parsers (ANTLR4)

Para regenerar los parsers si se modifican las gramáticas:

```bash
cd gramatica
antlr4 -Dlanguage=Python3 -visitor -no-listener -o ../analizadores/antlr_generado/AsocIzq Aritmetica_AsocIzq.g4
antlr4 -Dlanguage=Python3 -visitor -no-listener -o ../analizadores/antlr_generado/AsocDer Aritmetica_AsocDer.g4
antlr4 -Dlanguage=Python3 -visitor -no-listener -o ../analizadores/antlr_generado/PrecedenciaCorrecta Aritmetica_PrecedenciaCorrecta.g4
antlr4 -Dlanguage=Python3 -visitor -no-listener -o ../analizadores/antlr_generado/PrecedenciaInvertida Aritmetica_PrecedenciaInvertida.g4
```

## Autor

**Jorge** (usuario: JAGR1792)

## Rama

Branch: `Tarea_3`

## Estado

✓ Completo - Análisis ejecutado y reporte generado

---

**Última actualización:** 2026-03-31
