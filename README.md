# FIRST, FOLLOW y PRED para ASD

Implementación en **Python** de los conjuntos **PRIMEROS** (FIRST), **SIGUIENTES** (FOLLOW) y **PREDICCIÓN** (PRED) para análisis sintáctico descendente, según las definiciones habituales del curso.

## Estructura del proyecto

```text
.
├── README.md                 # Este archivo
├── .gitignore                # Artefactos Python / entornos / IDE
├── main.py                   # Ejecución desde la raíz del repositorio
└── src/
    ├── __init__.py
    ├── symbols.py            # ε, marcador de fin de entrada ($), utilidades
    ├── grammar.py            # Producción, gramática y lector de texto
    ├── algorithms.py         # FIRST, FOLLOW, PRED y formateo del informe
    └── grammars_data.py      # Gramáticas del Ejercicio 1 y 2
```

Las reglas están en `src/grammars_data.py` como texto multilínea; el parser acepta alternativas con `|` en la misma línea y la cadena vacía como `epsilon` (o `A ->` sin símbolos a la derecha).

## Definiciones implementadas

1. **PRIMEROS(α)**  
   Terminales que pueden aparecer al inicio de cadenas derivables de α. Si α ⇒* ε, entonces **ε** pertenece a PRIMEROS(α).

2. **SIGUIENTES(A)**  
   Terminales que pueden aparecer **inmediatamente a la derecha** de A en alguna forma sentencial. Al axioma se le añade **$** (fin de entrada).

3. **PRED(A → α)**  
   - Si **ε ∉ PRIMEROS(α)**: PRED = PRIMEROS(α).  
   - Si **ε ∈ PRIMEROS(α)**: PRED = (PRIMEROS(α) \\ {ε}) ∪ SIGUIENTES(A).

Los no terminales son símbolos de **una letra mayúscula** (`S`, `A`, …). Los terminales son cualquier otro token (por ejemplo `uno`, `dos`, `cinco`).

## Gramáticas incluidas

**Ejercicio 1** (tiene recursión por la izquierda en `S` y `A`; los conjuntos se calculan igual — la gramática **no tiene por qué ser LL(1)**):

```text
S -> A uno B C | S dos
A -> B C D | A tres | epsilon
B -> D cuatro C tres | epsilon
C -> cinco D B | epsilon
D -> seis
```

**Ejercicio 2:**

```text
S -> A B uno
A -> dos B | epsilon
B -> C D | tres | epsilon
C -> cuatro A B | cinco
D -> seis | epsilon
```

*(Cualquier línea accidental del enunciado que no sea producción válida se omite; la gramática 2 queda como arriba.)*

## Cómo ejecutar

Desde la **carpeta raíz** del repositorio (donde está `main.py`):

```powershell
python main.py
```

o, si tu sistema usa `python3`:

```powershell
python3 main.py
```

**Opciones:**

| Comando | Efecto |
|--------|--------|
| `python main.py` | Muestra Ejercicio 1 y Ejercicio 2 |
| `python main.py --ej 1` | Solo Ejercicio 1 |
| `python main.py --ej 2` | Solo Ejercicio 2 |

No hace falta instalar dependencias: solo la biblioteca estándar.

### Consola en Windows

El programa intenta configurar la salida en **UTF-8** para mostrar **ε** y acentos correctamente. Si la consola sigue sin mostrar bien los caracteres, puedes activar UTF-8 en la sesión antes de ejecutar:

```powershell
chcp 65001
$env:PYTHONIOENCODING = "utf-8"
python main.py
```

## Notas didácticas

- **Recursión por la izquierda** (Ej. 1): el algoritmo de conjuntos es el estándar por punto fijo; no elimina la recursión. Es normal que **PRED** de dos producciones distintas del mismo no terminal **compartan terminales** (conflicto de predicción): eso indica que la tabla LL(1) no estaría bien definida, coherente con que la gramática no sea adecuada para ASD predictivo sin transformar.

- **Marcador $**: solo se usa en SIGUIENTES del axioma (y se propaga según las reglas de FOLLOW).

## Requisitos

- **Python 3.10+** recomendado (se usa anotaciones de tipos con `list[str]`, etc.).
