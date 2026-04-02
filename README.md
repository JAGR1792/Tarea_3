# Tarea 3: Asociatividad y Precedencia con ANTLR4

README directo para correr el proyecto sin vueltas.

## 0) Dependencias del sistema (obligatorias para imagenes)

Instala herramientas del sistema antes del entorno Python:

```bash
# Debian/Ubuntu
sudo apt update
sudo apt install -y default-jdk antlr4 ghostscript
```

Chequeo rapido:

```bash
java -version
javac -version
antlr4 -version
gs --version
```

Si `antlr4` existe pero no encuentra el jar completo, agrega uno de estos archivos:
- `/usr/local/lib/antlr-4.13.2-complete.jar`
- `/usr/share/java/antlr4-complete.jar`
- `/usr/share/antlr4/antlr4-complete.jar`

## 1) Instalacion

```bash
git clone https://github.com/JAGR1792/Tareas.git
cd Tareas
git fetch --all
git switch Tarea_3
git pull --ff-only
```

Luego prepara el entorno local:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## 2) Ejecucion recomendada (todo automatico)

Desde la raiz del repo:

```bash
source .venv/bin/activate
python3 analizador_tarea3.py --max-imagenes 6 | tee reportes/salida_tarea3.txt
```

Que hace este comando:
- Lee `entradas/entrada_tarea3.txt`.
- Analiza cada entrada con 4 gramaticas.
- Muestra comparativas en consola.
- Guarda salida en `reportes/salida_tarea3.txt`.
- Genera imagenes de arboles en `reportes/grun/` (subset segun `--max-imagenes`).

o si prefiere ejecutar sin copiar la ejecución
```bash
source .venv/bin/activate
python3 analizador_tarea3.py --max-imagenes 6 
```

## 3) Comandos utiles de ejecucion

```bash
# Usar archivo de entradas alterno
python3 analizador_tarea3.py entradas/entrada_tarea3_rapida.txt --max-imagenes 4

# Ejecutar sin generar imagenes
python3 analizador_tarea3.py --sin-imagenes

# Generar mas imagenes (mas lento)
python3 analizador_tarea3.py --max-imagenes 10
```

## 4) Si cambiaste las gramaticas (.g4)

Regenera parsers y vuelve a ejecutar:

```bash
source .venv/bin/activate

cd gramatica
antlr4 -Dlanguage=Python3 -visitor -no-listener -o ../analizadores/antlr_generado/AsocIzq Aritmetica_AsocIzq.g4
antlr4 -Dlanguage=Python3 -visitor -no-listener -o ../analizadores/antlr_generado/AsocDer Aritmetica_AsocDer.g4
antlr4 -Dlanguage=Python3 -visitor -no-listener -o ../analizadores/antlr_generado/PrecedenciaCorrecta Aritmetica_PrecedenciaCorrecta.g4
antlr4 -Dlanguage=Python3 -visitor -no-listener -o ../analizadores/antlr_generado/PrecedenciaInvertida Aritmetica_PrecedenciaInvertida.g4
cd ..

python3 analizador_tarea3.py | tee reportes/salida_tarea3.txt
```

## 5) Arboles con grun (opcional, manual)

Este flujo sirve si quieres inspeccionar arboles directamente con `grun`.

```bash
mkdir -p build/grun_java reportes/grun/ps reportes/grun/png
cd build/grun_java

cp ../../gramatica/Aritmetica_AsocIzq.g4 .
cp ../../gramatica/Aritmetica_AsocDer.g4 .
cp ../../gramatica/Aritmetica_PrecedenciaCorrecta.g4 .
cp ../../gramatica/Aritmetica_PrecedenciaInvertida.g4 .

antlr4 -visitor -no-listener Aritmetica_AsocIzq.g4 Aritmetica_AsocDer.g4 Aritmetica_PrecedenciaCorrecta.g4 Aritmetica_PrecedenciaInvertida.g4
javac -cp "/usr/local/lib/antlr-4.13.2-complete.jar:." *.java

# Ver arbol en consola
echo "3 + 4 * 5" | grun Aritmetica_PrecedenciaCorrecta inicio -tree

# Generar PS
echo "3 + 4 * 5" | grun Aritmetica_PrecedenciaCorrecta inicio -ps ../../reportes/grun/ps/prec_ok_3mas4por5.ps

# Convertir PS a PNG
for f in ../../reportes/grun/ps/*.ps; do
  name="$(basename "$f" .ps)"
  gs -dSAFER -dBATCH -dNOPAUSE -dEPSCrop -sDEVICE=pngalpha -r220 \
    -sOutputFile="../../reportes/grun/png/${name}.png" "$f"
done

cd ../..
```

## 6) Estructura minima del repo

```text
Tareas/
├── analizador_tarea3.py
├── gramatica/
│   ├── Aritmetica_AsocIzq.g4
│   ├── Aritmetica_AsocDer.g4
│   ├── Aritmetica_PrecedenciaCorrecta.g4
│   └── Aritmetica_PrecedenciaInvertida.g4
├── analizadores/antlr_generado/
├── entradas/
│   ├── entrada_tarea3.txt
│   └── entrada_tarea3_rapida.txt
└── reportes/
```

## 7) Problemas comunes

`ModuleNotFoundError: No module named 'antlr4'`

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

`antlr4: command not found`

```bash
# Debian/Ubuntu
sudo apt install antlr4
```

`No se generaron imagenes: faltan ...`

```bash
# Instalar dependencias de imagenes
sudo apt install -y default-jdk antlr4 ghostscript

# Verificar que existen
command -v java
command -v javac
command -v antlr4
command -v gs
```

`FileNotFoundError` con entradas:

```bash
# Ejecuta desde la raiz del repo Tareas
pwd
python3 analizador_tarea3.py
```

## 8) Que representa cada gramatica

- `Aritmetica_AsocIzq.g4`: favorece asociatividad por izquierda en operaciones del mismo nivel.
- `Aritmetica_AsocDer.g4`: favorece asociatividad por derecha.
- `Aritmetica_PrecedenciaCorrecta.g4`: usa precedencia matematica usual (`*` y `/` antes de `+` y `-`).
- `Aritmetica_PrecedenciaInvertida.g4`: invierte ese orden para comparar resultados.
