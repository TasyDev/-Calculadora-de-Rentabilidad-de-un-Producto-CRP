# Caculadora — Simulador de Rentabilidad de Productos

Aplicación de consola en Python para modelar y simular la rentabilidad financiera de productos comerciales.

## Diagrama de Arquitectura en Capas

```mermaid
graph TB
    subgraph Presentación
        CLI[src/cli.py<br/>Interfaz de consola]
        FMT[format_val<br/>Formateo de números]
    end

    subgraph Servicios
        SIM[src/services/simulation.py<br/>Lógica de negocio]
    end

    subgraph Dominio
        PROD[src/domain/product.py<br/>Producto - dataclass]
    end

    subgraph Configuración
        CFG[src/config/settings.py<br/>Config global mutable]
    end

    main.py --> CLI
    CLI --> CFG
    CLI --> PROD
    CLI --> SIM

    style main.py fill:#1a1a2e,color:#fff,stroke:#16213e
    style CLI fill:#0f3460,color:#fff,stroke:#16213e
    style SIM fill:#533483,color:#fff,stroke:#16213e
    style PROD fill:#e94560,color:#fff,stroke:#16213e
    style CFG fill:#e94560,color:#fff,stroke:#16213e
```

---

## Diagrama de Componentes y Relaciones

```mermaid
classDiagram
    class Producto {
        +costo_total: float
        +cantidad: int
        +precio_fijo: float
        +categoria: str
    }

    class settings {
        +commissions: float
        +fixed_expenses: float
        +taxes: float
    }

    class simulation {
        +calculate_gross_margin(price, cost) float
        +calculate_break_even_point(fixed_costs, price, variable_cost) float
        +calculate_roi(net_profit, investment) float
        +calculate_net_profit(revenue, total_costs) float
        +calculate_net_margin(net_profit, revenue) float
        +calculate_profitability(total_profit, total_cost) float
    }

    class run_console {
        +productos: list[Producto]
        +run_console()
    }

    run_console --> Producto : crea
    run_console --> settings : lee/configura
    run_console --> simulation : delega cálculos
```

---

## Flujo Principal del Programa

```mermaid
flowchart TD
    INICIO([Inicio]) --> CONFIG[Configuración inicial<br/>Comisiones, Gastos Fijos, Impuestos]
    CONFIG --> MENU{Menú Principal}

    MENU --> |1. Crear Producto| CREAR[Crear Producto<br/>Ver simulación]
    CREAR --> MENU

    MENU --> |2. Ver Categorías| CAT[Seleccionar Categoría<br/>Ver rentabilidad agregada]
    CAT --> MENU

    MENU --> |3. Salir| FIN([Fin])

    style INICIO fill:#1a1a2e,color:#fff,stroke:#16213e
    style FIN fill:#1a1a2e,color:#fff,stroke:#16213e
    style MENU fill:#533483,color:#fff,stroke:#16213e
    style CONFIG fill:#0f3460,color:#fff,stroke:#16213e
```

---

## Flujo de Creación de Producto

```mermaid
flowchart TB
    subgraph Entrada
        A[Costo Unitario] --> D[Costo Total = costo_unitario × cantidad]
        B[Cantidad] --> D
        C[Precio Fijo] --> E[Ingresos = precio_fijo × cantidad]
        F[Categoría]
    end

    subgraph Producto
        D --> G[Producto<br/>costo_total, cantidad<br/>precio_fijo, categoria]
        E --> G
        F --> G
        G --> LISTA[Agregar a lista<br/>global productos[]]
    end

    subgraph Cálculos
        E --> H[Comisión = comisiones% × ingresos]
        D --> I[Costo Variable Total = costo_total + comisión]
        H --> I
        I --> J[Costo Total = costo_variable + gastos_fijos]
        CFG[Config: gastos_fijos] --> J

        E --> K[Ganancia Neta Antes Imp. = ingresos - costos_totales]
        J --> K
        K --> L[Impuesto = impuestos% × max(0, ganancia_neta)]
        L --> M[Ganancia Neta = ganancia_neta_antes_imp - impuesto]

        subgraph Métricas
            N[Margen Bruto = (precio - costo) / precio × 100]
            O[Margen Neto = ganancia_neta / ingresos × 100]
            P[ROI = ganancia_neta / costo_total × 100]
            Q[Punto Equilibrio = gastos_fijos / (precio - costo_variable_unitario)]
        end
    end

    subgraph Salida
        R[Mostrar todas las métricas]
    end

    M --> R
    N --> R
    O --> R
    P --> R
    Q --> R

    style Entrada fill:#0f3460,color:#fff,stroke:#16213e
    style Producto fill:#533483,color:#fff,stroke:#16213e
    style Cálculos fill:#1a1a2e,color:#fff,stroke:#16213e
    style Métricas fill:#16213e,color:#fff,stroke:#0f3460
    style Salida fill:#e94560,color:#fff,stroke:#16213e
```

---

## Flujo de Rentabilidad por Categoría

```mermaid
flowchart LR
    subgraph Agregación
        FILTER[Filtrar productos<br/>por categoría]
        SUM[Sumar costos totales<br/>y ganancias netas]
    end

    subgraph Resultado
        RENT[Calcular Rentabilidad<br/>= ganancia_total / costo_total × 100]
        SHOW[Mostrar: total productos<br/>costo total, ganancia total<br/>rentabilidad %]
    end

    PRODUCTOS[(productos[])] --> FILTER
    FILTER --> SUM
    SUM --> RENT
    RENT --> SHOW

    style PRODUCTOS fill:#533483,color:#fff,stroke:#16213e
    style Agregación fill:#0f3460,color:#fff,stroke:#16213e
    style Resultado fill:#e94560,color:#fff,stroke:#16213e
```

---

## Mapa del Proyecto

```
Caculadora/
├── main.py                        # Punto de entrada
│
├── src/
│   ├── __init__.py                # Paquete src
│   ├── cli.py                     # UI de consola + orquestación
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py            # Comisiones, gastos fijos, impuestos
│   │
│   ├── domain/
│   │   ├── __init__.py
│   │   └── product.py             # Dataclass Producto
│   │
│   └── services/
│       ├── __init__.py
│       └── simulation.py          # Funciones de cálculo (sin estado)
```

---

## Cómo ejecutar

```bash
python main.py
```

1. Ingresar configuración global (comisiones %, gastos fijos $, impuestos %)
2. Elegir entre crear productos o ver rentabilidad por categoría
3. Las simulaciones muestran: ingresos, ganancia neta, márgenes, ROI y punto de equilibrio
