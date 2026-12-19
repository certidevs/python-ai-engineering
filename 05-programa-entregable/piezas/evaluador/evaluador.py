"""Mide un clasificador con casos escritos a mano y prepara un informe.

Recibe la función que clasifica y una lista de pares (texto, categoría esperada).
No le importa si por dentro hay reglas o un modelo: sirve para comparar los dos
con los mismos casos.
"""

from collections import Counter
from collections.abc import Callable, Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Fallo:
    texto: str
    esperada: str
    obtenida: str


@dataclass(frozen=True)
class Informe:
    total: int
    aciertos: int
    por_categoria: dict[str, tuple[int, int]]
    fallos: tuple[Fallo, ...] = ()

    @property
    def porcentaje(self) -> float:
        """Aciertos sobre el total, con un decimal. Sin casos, 0.0."""
        return round(100 * self.aciertos / self.total, 1) if self.total else 0.0


def evaluar(clasificar: Callable[[str], str], casos: Iterable[tuple[str, str]]) -> Informe:
    """Clasifica cada texto y compara con la categoría esperada."""
    total = 0
    aciertos = 0
    esperadas: Counter[str] = Counter()
    acertadas: Counter[str] = Counter()
    fallos: list[Fallo] = []
    for texto, esperada in casos:
        total += 1
        esperadas[esperada] += 1
        obtenida = clasificar(texto)
        if obtenida == esperada:
            aciertos += 1
            acertadas[esperada] += 1
        else:
            fallos.append(Fallo(texto, esperada, obtenida))
    por_categoria = {categoria: (acertadas[categoria], total_cat) for categoria, total_cat in esperadas.items()}
    return Informe(total, aciertos, por_categoria, tuple(fallos))


def texto_informe(informe: Informe, mostrar: int = 5) -> str:
    """Un texto para leer: el resumen, cada categoría y los primeros fallos."""
    lineas = [f"{informe.aciertos} de {informe.total} ({informe.porcentaje} %)"]
    for categoria, (bien, total) in sorted(informe.por_categoria.items()):
        lineas.append(f"  {categoria}: {bien} de {total}")
    for fallo in informe.fallos[:mostrar]:
        lineas.append(f"  era {fallo.esperada}, dice {fallo.obtenida}: {fallo.texto[:60]}")
    return "\n".join(lineas)
