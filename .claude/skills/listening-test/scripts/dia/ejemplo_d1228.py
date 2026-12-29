"""2026-12-28 Día 123：时间小词当整块记（有钟点 de la / 没钟点 por la）、gu（llegué / pagué）、
estar ocupado（忙用 estar，不用 es）、nadie（no llegó nadie）、el recibo / en la oficina。
②③④⑤ 按聊天里已发的题。听写 10 个短句（整句写），只用 Dalia。
注意：③ 短文本身就有 llegué / pagué / nadie / estaré / ocupado（聊天里已发），所以听写的泄题检查只查短文里没有的关键词。"""
import json
import motor_sin_audio as M

C = {}
C["TRES"] = [
    ("有钟点 de la · 没钟点 por la（整块记）", [
        ("Llego a las ocho de la mañana.", "我上午八点到", "有钟点：a las ocho de la mañana", ""),
        ("Trabajo por la mañana.", "我上午干活", "没钟点：por la mañana", ""),
        ("Salgo a las cinco de la tarde.", "我下午五点走", "有钟点：a las cinco de la tarde", ""),
        ("Luis viene por la tarde.", "Luis 下午来", "没钟点：por la tarde", ""),
    ]),
    ("yo 的过去：g 后面加 u", [
        ("Ayer llegué tarde.", "我昨天来晚了", "llegar → llegué（g + u + é）", ""),
        ("Ayer pagué el recibo.", "我昨天付了收据的钱", "pagar → pagué（g + u + é）· el recibo", ""),
        ("Ayer entregué el pedido.", "我昨天交了订单", "entregar → entregué（g + u + é）", ""),
    ]),
    ("忙不忙：用 estar，不用 es", [
        ("Hoy estoy ocupado.", "我今天很忙", "现在：estoy ocupado", ""),
        ("Ayer Luis estuvo ocupado.", "Luis 昨天很忙", "过去：estuvo ocupado", ""),
        ("Mañana estaré ocupado.", "我明天会很忙", "将来：estaré ocupado（é 带重音）", ""),
    ]),
    ("没有人：no + 动词 + nadie", [
        ("No llegó nadie.", "一个人都没来", "过去：no llegó nadie", ""),
        ("No hay nadie en la oficina.", "办公室里没人", "现在：no hay nadie + en la oficina", ""),
        ("Nadie vino ayer.", "昨天谁都没来", "nadie 放前面就不用 no", ""),
    ]),
]
C["CIEGAS"] = [
    ("Hoy estoy ocupado por la tarde.", "我今天下午很忙。", ""),
    ("No llegó nadie a la bodega.", "仓库一个人都没来。", ""),
    ("Ayer llegué a las nueve de la mañana.", "我昨天上午九点到的。", ""),
    ("El recibo está en la oficina.", "收据在办公室里。", ""),
    ("Ayer pagué la factura por la tarde.", "我昨天下午付的发票。", ""),
    ("Mañana estaré en la bodega.", "我明天在仓库。", ""),
]
C["BLOQUES"] = [
    ("¿Estás ocupado?", "你忙吗？", ""),
    ("Sí, estoy ocupado por la mañana.", "嗯，我上午忙。", ""),
    ("Pero estoy libre a las tres de la tarde.", "不过下午三点我有空。", ""),
    ("¿Llegó alguien?", "有人来了吗？", ""),
    ("No, no llegó nadie.", "没有，一个人都没来。", ""),
]
C["RAPIDO"] = [
    ("你忙吗？", "¿Estás ocupado?", ""),
    ("我上午忙。", "Estoy ocupado por la mañana.", ""),
    ("下午三点我有空。", "Estoy libre a las tres de la tarde.", ""),
    ("一个人都没来。", "No llegó nadie.", ""),
    ("我昨天付了收据的钱。", "Ayer pagué el recibo.", ""),
    ("这个用西语怎么说？", "¿Cómo se dice esto en español?", ""),
]
C["ESTRICTO"] = {"llegué", "pagué", "estaré", "nadie", "de la mañana"}
C["VIEJAS"] = [
    ("llegué", "「我到了」（ayer · llegar · g 后面加 u，é 带重音）", "Ayer llegué a las nueve.", "我昨天九点到的。"),
    ("pagué", "「我付了」（ayer · pagar · g 后面加 u，é 带重音）", "Ayer pagué el recibo.", "我昨天付了收据的钱。"),
    ("estaré", "「我会在 / 我会是（忙）」（mañana · estar · é 带重音）", "Mañana estaré ocupado.", "我明天会很忙。"),
    ("nadie", "没有人（no llegó ___）", "No llegó nadie.", "一个人都没来。"),
    ("el recibo", "收据（带 el，用 c 不用 s）", "El recibo está en la oficina.", "收据在办公室里。"),
    ("en la oficina", "在办公室（en + la 都别漏）", "Pagué la factura en la oficina.", "我在办公室付的发票。"),
    ("por la tarde", "在下午（没钟点，la 别漏）", "Luis viene por la tarde.", "Luis 下午来。"),
    ("de la mañana", "上午（跟在钟点后面，la 别漏）", "Llego a las ocho de la mañana.", "我上午八点到。"),
]
C["PREVIO"] = [
    ("nadie", "没有人", "no llegó nadie = 一个人都没来"),
    ("hasta las diez", "一直到十点", "no llegó nadie hasta las diez = 十点前一个人都没来"),
    ("estuvo ocupado", "他（当时）很忙", "estar → estuvo（él 的过去）· 忙用 estar"),
    ("toda la tarde", "整个下午", "toda + la tarde（la 别漏）"),
    ("estaré ocupado", "我会很忙", "estar 的将来：estaré（é 带重音）"),
    ("pero", "但是", "estaré ocupado, pero llegaré = 我会忙，但是会到"),
]
# ① 听写：10 个短句，整句写。带小词的整块：por la tarde、a las … de la mañana、el recibo、en la oficina；llegué、pagué、estoy ocupado、no llegó nadie
C["DICTADO"] = [
    "Ayer llegué a las siete de la mañana.",
    "Hoy estoy ocupado por la tarde.",
    "No llegó nadie a la oficina.",
    "El recibo está en la oficina.",
    "Ayer pagué el pedido por la noche.",
    "Luis está ocupado por la mañana.",
    "La reunión es a las cuatro de la tarde.",
    "Mañana trabajaré en la bodega por la tarde.",
    "Ayer no vino nadie por la noche.",
    "El camión llega a las diez de la mañana.",
]
C["PALABRAS"] = [
    ("收据（名词，带 el）", "el recibo", "Necesito el recibo, por favor."),
    ("办公室（名词，带 la）", "la oficina", "El recibo está en la oficina."),
    ("仓库（名词，带 la）", "la bodega", "Trabajo en la bodega."),
    ("下午（名词，带 la）", "la tarde", "Luis viene por la tarde."),
    ("上午（名词，带 la）", "la mañana", "Trabajo por la mañana."),
    ("卡车（名词，带 el，ó 带重音）", "el camión", "El camión llega a las diez."),
]
C["PALABRAS_EN_TEXTO_OK"] = True
C["TEXTO"] = [
    "Ayer llegué a la bodega a las ocho de la mañana.",
    "No llegó nadie hasta las diez.",
    "Por la tarde pagué la factura en la oficina y busqué el recibo.",
    "Luis estuvo ocupado toda la tarde.",
    "Mañana estaré ocupado por la mañana, pero llegaré a las tres de la tarde.",
]
C["LECTURA"] = [
    ("¿A qué hora llegué ayer?", ["a las ocho de la mañana", "a las tres de la tarde"], 0, "Ayer llegué a la bodega a las ocho de la mañana"),
    ("¿Quién llegó antes de las diez?", ["Luis", "nadie"], 1, "No llegó nadie hasta las diez"),
    ("¿Dónde pagué la factura?", ["en la bodega", "en la oficina"], 1, "pagué la factura en la oficina"),
    ("¿Cómo estaré mañana por la mañana?", ["ocupado", "libre"], 0, "Mañana estaré ocupado por la mañana"),
]
C["HABLA"] = [
    "Ayer yo ______ a las siete.（llegar）",
    "Ayer yo ______ la factura.（pagar）",
    "Llego a las nueve ______ mañana.（上午，有钟点）",
    "Trabajo ______ tarde.（下午，没有钟点）",
    "Mañana yo ______ ocupado.（estar）",
    "Ayer no llegó ______.（没有人）",
]
C["ESCRITO"] = {
    "titulo": "Un día en la bodega",
    "pide": "说时间<b>有钟点用 de la，没钟点用 por la</b>，la 别漏。ayer 的 yo 动词 <b>g 后面加 u</b>。忙用 <b>estar</b>。",
    "lineas": [
        ["Ayer yo ______ a la bodega a las siete", "llegar"],
        ["… ______ .", "上午，有钟点"],
        ["No ______ nadie.", "llegar"],
        ["Yo ______ la factura", "pagar"],
        ["… ______", "在办公室"],
        ["y busqué ______ .", "收据"],
        ["______ Luis estuvo ocupado.", "下午，没钟点"],
        ["Mañana yo ______ ocupado.", "estar"],
    ],
}

# 短文里本来就有 llegué / pagué / nadie / ocupado（聊天里已发），只查短文里没有的关键词
CLAVE = ["siete", "estoy", "está", "pedido", "noche", "reunión", "cuatro", "trabajaré", "vino", "camión", "llega"]
texto = set(M.fichas(" ".join(C["TEXTO"])))
fugas = [w for w in CLAVE if w in texto]
assert not fugas, f"短文泄听写答案: {fugas}"
TEX = C["TEXTO"]; C["TEXTO"] = ["-"]
M.construir(C, "d1228")
p = M.SP / "d1228_data.json"
D = json.loads(p.read_text())
D["texto"] = [{"i": i, "es": s} for i, s in enumerate(TEX)]
p.write_text(json.dumps(D, ensure_ascii=False))
print("ok d1228 data")
