# Tarea 3 - Comparacion de Resultados

## Resumen

- Total de casos evaluados: **8**
- Casos con diferencia entre gramaticas: **7**
- Casos sin diferencia: **1**
- Imagenes grun: Imagenes grun generadas para 4 caso(s).

## Tabla Comparativa (Todos los Casos)

| # | Entrada | Asoc. Izquierda | Asoc. Derecha | Prec. Normal | Prec. Invertida | Diferente |
|---:|---|---:|---:|---:|---:|:---:|
| 1 | `3 + 4 * 5` | 23 | 23 | 23 | 35 | SI |
| 2 | `10 - 5 - 2` | 3 | 7 | 3 | 3 | SI |
| 3 | `100 / 10 / 2` | 5 | 20 | 5 | 5 | SI |
| 4 | `5 * 2 + 3 * 4` | 22 | 22 | 22 | 100 | SI |
| 5 | `50 / 5 / 2` | 5 | 25 | 5 | 5 | SI |
| 6 | `30 - 10 - 5 - 3` | 12 | 22 | 12 | 12 | SI |
| 7 | `5 + 10 * 2 - 3` | 22 | 22 | 22 | -15 | SI |
| 8 | `( 100 - 50 ) / 10` | 5 | 5 | 5 | 5 | NO |

## Casos Significativos

- Caso 1: `3 + 4 * 5` -> Izq=23, Der=23, Normal=23, Invertida=35
- Caso 2: `10 - 5 - 2` -> Izq=3, Der=7, Normal=3, Invertida=3
- Caso 3: `100 / 10 / 2` -> Izq=5, Der=20, Normal=5, Invertida=5
- Caso 4: `5 * 2 + 3 * 4` -> Izq=22, Der=22, Normal=22, Invertida=100
- Caso 5: `50 / 5 / 2` -> Izq=5, Der=25, Normal=5, Invertida=5
- Caso 6: `30 - 10 - 5 - 3` -> Izq=12, Der=22, Normal=12, Invertida=12
- Caso 7: `5 + 10 * 2 - 3` -> Izq=22, Der=22, Normal=22, Invertida=-15

## Imagenes Generadas con grun

### Caso 1: `3 + 4 * 5`

- **Asoc. Izquierda**

  ![Asoc. Izquierda caso 1](grun/png/asoc_izq_3mas4por5.png)

- **Asoc. Derecha**

  ![Asoc. Derecha caso 1](grun/png/asoc_der_3mas4por5.png)

- **Prec. Normal**

  ![Prec. Normal caso 1](grun/png/prec_ok_3mas4por5.png)

- **Prec. Invertida**

  ![Prec. Invertida caso 1](grun/png/prec_inv_3mas4por5.png)

### Caso 2: `10 - 5 - 2`

- **Asoc. Izquierda**

  ![Asoc. Izquierda caso 2](grun/png/asoc_izq_10menos5menos2.png)

- **Asoc. Derecha**

  ![Asoc. Derecha caso 2](grun/png/asoc_der_10menos5menos2.png)

- **Prec. Normal**

  ![Prec. Normal caso 2](grun/png/prec_ok_10menos5menos2.png)

- **Prec. Invertida**

  ![Prec. Invertida caso 2](grun/png/prec_inv_10menos5menos2.png)

### Caso 3: `100 / 10 / 2`

- **Asoc. Izquierda**

  ![Asoc. Izquierda caso 3](grun/png/asoc_izq_100div10div2.png)

- **Asoc. Derecha**

  ![Asoc. Derecha caso 3](grun/png/asoc_der_100div10div2.png)

- **Prec. Normal**

  ![Prec. Normal caso 3](grun/png/prec_ok_100div10div2.png)

- **Prec. Invertida**

  ![Prec. Invertida caso 3](grun/png/prec_inv_100div10div2.png)

### Caso 4: `5 * 2 + 3 * 4`

- **Asoc. Izquierda**

  ![Asoc. Izquierda caso 4](grun/png/asoc_izq_5por2mas3por4.png)

- **Asoc. Derecha**

  ![Asoc. Derecha caso 4](grun/png/asoc_der_5por2mas3por4.png)

- **Prec. Normal**

  ![Prec. Normal caso 4](grun/png/prec_ok_5por2mas3por4.png)

- **Prec. Invertida**

  ![Prec. Invertida caso 4](grun/png/prec_inv_5por2mas3por4.png)


## Muestra de Arboles Sintacticos

### Caso 1: `3 + 4 * 5`

- **Asoc. Izquierda**: `(inicio (expresion (multiplicacion (primaria 3)) + (multiplicacion (primaria 4) * (primaria 5))) <EOF>)`
- **Asoc. Derecha**: `(inicio (expresion (multiplicacion (primaria 3)) + (expresion (multiplicacion (primaria 4) * (multiplicacion (primaria 5))))) <EOF>)`
- **Prec. Normal**: `(inicio (expresion (termino (factor 3)) + (termino (factor 4) * (factor 5))) <EOF>)`
- **Prec. Invertida**: `(inicio (expresion (termino (factor 3) + (factor 4)) * (termino (factor 5))) <EOF>)`

### Caso 2: `10 - 5 - 2`

- **Asoc. Izquierda**: `(inicio (expresion (multiplicacion (primaria 10)) - (multiplicacion (primaria 5)) - (multiplicacion (primaria 2))) <EOF>)`
- **Asoc. Derecha**: `(inicio (expresion (multiplicacion (primaria 10)) - (expresion (multiplicacion (primaria 5)) - (expresion (multiplicacion (primaria 2))))) <EOF>)`
- **Prec. Normal**: `(inicio (expresion (termino (factor 10)) - (termino (factor 5)) - (termino (factor 2))) <EOF>)`
- **Prec. Invertida**: `(inicio (expresion (termino (factor 10) - (factor 5) - (factor 2))) <EOF>)`

### Caso 3: `100 / 10 / 2`

- **Asoc. Izquierda**: `(inicio (expresion (multiplicacion (primaria 100) / (primaria 10) / (primaria 2))) <EOF>)`
- **Asoc. Derecha**: `(inicio (expresion (multiplicacion (primaria 100) / (multiplicacion (primaria 10) / (multiplicacion (primaria 2))))) <EOF>)`
- **Prec. Normal**: `(inicio (expresion (termino (factor 100) / (factor 10) / (factor 2))) <EOF>)`
- **Prec. Invertida**: `(inicio (expresion (termino (factor 100)) / (termino (factor 10)) / (termino (factor 2))) <EOF>)`

