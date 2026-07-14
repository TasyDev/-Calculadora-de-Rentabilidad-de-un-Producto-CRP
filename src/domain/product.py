from dataclasses import dataclass

@dataclass
class Producto:
    costo_total: float
    cantidad: int
    precio_fijo: float
    categoria: str
