from evaluador import Fallo, evaluar, texto_informe


def test_todo_acierta():
    respuestas = {"a": "x", "b": "y"}
    informe = evaluar(respuestas.__getitem__, [("a", "x"), ("b", "y")])
    assert informe.aciertos == 2
    assert informe.porcentaje == 100.0
    assert informe.fallos == ()


def test_cuenta_por_categoria_y_guarda_los_fallos():
    informe = evaluar(lambda texto: "x", [("a", "x"), ("b", "x"), ("c", "y")])
    assert informe.aciertos == 2
    assert informe.por_categoria == {"x": (2, 2), "y": (0, 1)}
    assert informe.fallos == (Fallo("c", "y", "x"),)


def test_sin_casos_no_divide_por_cero():
    informe = evaluar(lambda texto: texto, [])
    assert informe.total == 0
    assert informe.porcentaje == 0.0


def test_texto_informe_resume_y_enseña_los_fallos():
    informe = evaluar(lambda texto: "x", [("a", "x"), ("b", "x"), ("c", "y")])
    texto = texto_informe(informe)
    assert texto.splitlines()[0] == "2 de 3 (66.7 %)"
    assert "  y: 0 de 1" in texto
    assert "  era y, dice x: c" in texto
