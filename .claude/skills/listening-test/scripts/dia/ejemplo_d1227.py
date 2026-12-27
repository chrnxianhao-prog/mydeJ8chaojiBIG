"""2026-12-27 Día 122：时间词 por la mañana / tarde（没钟点）vs a las tres de la tarde（有钟点）；
看时间词选时态：ayer → 过去，todos los días → 现在，mañana → 将来；重音 llegaré / revisé、gu / qu（pagué / busqué）、ñ（mañana）、recibo 用 c。
②③④⑤ 按聊天里已发的题。听写 10 个短句（整句写），只用 Dalia。"""
import json
import motor_sin_audio as M

C = {}
C["TRES"] = [
    ("看时间词选时态：同一个 llegar", [
        ("Todos los días llego a las siete.", "我每天七点到", "todos los días → 现在：llego", ""),
        ("Ayer llegué a las nueve.", "我昨天九点到的", "ayer → 过去：llegué（g 后面加 u，é 带重音）", ""),
        ("Mañana llegaré a las seis.", "我明天六点到", "mañana → 将来：llegaré（原形 + é）", ""),
    ]),
    ("没钟点 por la · 有钟点 de la", [
        ("Trabajo por la mañana.", "我上午干活", "没钟点：por la mañana", ""),
        ("Salgo a las cinco de la tarde.", "我下午五点走", "有钟点：a las cinco de la tarde", ""),
        ("Luis viene por la noche.", "Luis 晚上来", "没钟点：por la noche", ""),
    ]),
    ("yo 的过去 -é：gu 和 qu 别丢", [
        ("Ayer pagué el recibo.", "我昨天付了收据上的钱", "pagar → pagué（g 变 gu）· recibo 用 c", ""),
        ("Ayer busqué la caja.", "我昨天找了箱子", "buscar → busqué（c 变 qu）", ""),
        ("Ayer revisé el camión.", "我昨天检查了卡车", "revisar → revisé（é 带重音）", ""),
    ]),
    ("将来式每个都带重音", [
        ("Mañana revisaré el pedido.", "我明天检查订单", "revisaré（é 带重音）", ""),
        ("Mañana Luis abrirá la bodega.", "明天 Luis 开仓库", "él：abrirá（á 带重音）", ""),
        ("Mañana pagaremos la factura.", "我们明天付发票", "nosotros：pagaremos（不带重音）", ""),
    ]),
]
C["CIEGAS"] = [
    ("Todos los días como a la una.", "我每天一点吃饭。", ""),
    ("Ayer saqué la basura por la noche.", "我昨天晚上倒的垃圾。", ""),
    ("Mañana trabajaré por la tarde.", "我明天下午上班。", ""),
    ("La reunión es a las diez de la mañana.", "会是上午十点开。", ""),
    ("Ayer el jefe llegó tarde.", "老板昨天来晚了。", ""),
    ("Mañana te mando el recibo.", "我明天把收据发给你。", ""),
]
C["BLOQUES"] = [
    ("Todos los días llego por la mañana.", "我每天上午到。", ""),
    ("Ayer llegué a las tres de la tarde.", "我昨天下午三点到的。", ""),
    ("Mañana llegaré temprano.", "我明天早点到。", ""),
    ("¿A qué hora vienes?", "你几点来？", ""),
    ("Vengo por la tarde.", "我下午来。", ""),
]
C["RAPIDO"] = [
    ("我每天上午到。", "Todos los días llego por la mañana.", ""),
    ("我昨天下午三点到的。", "Ayer llegué a las tres de la tarde.", ""),
    ("我明天早点到。", "Mañana llegaré temprano.", ""),
    ("我昨天付了发票。", "Ayer pagué la factura.", ""),
    ("你几点来？", "¿A qué hora vienes?", ""),
    ("这个用西语怎么说？", "¿Cómo se dice esto en español?", ""),
]
C["ESTRICTO"] = {"llegué", "llegaré", "pagué", "mañana", "revisé"}
C["VIEJAS"] = [
    ("llegué", "「我到了」（ayer · llegar · g 后面加 u，é 带重音）", "Ayer llegué a las nueve.", "我昨天九点到的。"),
    ("llegaré", "「我会到」（mañana · llegar · 原形 + é）", "Mañana llegaré a las seis.", "我明天六点到。"),
    ("pagué", "「我付了」（ayer · pagar · g 变 gu）", "Ayer pagué el recibo.", "我昨天付了收据上的钱。"),
    ("revisé", "「我检查了」（ayer · revisar · é 带重音）", "Ayer revisé el camión.", "我昨天检查了卡车。"),
    ("mañana", "上午 / 明天（ñ 别丢）", "Trabajo por la mañana.", "我上午干活。"),
    ("el recibo", "收据（带 el，用 c 不用 s）", "Necesito el recibo.", "我需要那张收据。"),
    ("por la tarde", "在下午（没钟点）", "Luis viene por la tarde.", "Luis 下午来。"),
    ("de la tarde", "下午（跟在钟点后面）", "Salgo a las cinco de la tarde.", "我下午五点走。"),
]
C["PREVIO"] = [
    ("porque", "因为", "llegué tarde porque tuve una reunión = 我来晚了，因为开了个会"),
    ("tuve una reunión", "我开了个会", "tener → tuve（yo 的过去，不带重音）"),
    ("abrió", "他开了（门 / 仓库）", "Luis abrió la bodega = Luis 开了仓库"),
    ("vendrá", "他会来", "venir 的将来：vendré / vendrá（多了个 d）"),
    ("a las tres de la tarde", "下午三点", "有钟点 → de la tarde"),
    ("a las ocho de la mañana", "上午八点", "有钟点 → de la mañana"),
]
# ① 听写：10 个短句，整句写。考时态（ayer / todos los días / mañana）、por la vs de la、-é / 将来重音、gu / qu、ñ、recibo
C["DICTADO"] = [
    "Ayer saqué las cajas por la tarde.",
    "Todos los días trabajo en la bodega.",
    "Mañana mandaré el recibo por la mañana.",
    "Ayer entregué el pedido a las once de la mañana.",
    "El camión sale a las cuatro de la tarde.",
    "Luis trabajará en la oficina por la noche.",
    "Ayer cargué el camión en la bodega.",
    "Todos los días como a la una de la tarde.",
    "Mañana iré a la oficina por la tarde.",
    "Ayer el jefe firmó el recibo por la noche.",
]
C["PALABRAS"] = [
    ("收据（名词，带 el）", "el recibo", "Necesito el recibo, por favor."),
    ("上午（名词，带 la）", "la mañana", "Trabajo por la mañana."),
    ("晚上（名词，带 la）", "la noche", "Luis viene por la noche."),
    ("会议（名词，带 la，ó 带重音）", "la reunión", "La reunión es a las diez."),
    ("邮件（名词，带 el）", "el correo", "Te mandé un correo."),
    ("发票（名词，带 la）", "la factura", "La factura está en la oficina."),
]
C["PALABRAS_EN_TEXTO_OK"] = True
C["TEXTO"] = [
    "Todos los días llego a la bodega por la mañana.",
    "Ayer llegué a las tres de la tarde porque tuve una reunión.",
    "Pagué la factura y revisé el correo.",
    "Luis abrió la bodega por la mañana.",
    "Mañana llegaré a las ocho de la mañana y Luis vendrá por la tarde.",
]
C["LECTURA"] = [
    ("¿Cuándo llego todos los días?", ["por la mañana", "por la tarde"], 0, "Todos los días llego a la bodega por la mañana"),
    ("¿Por qué llegué tarde ayer?", ["porque tuve una reunión", "porque abrí la bodega"], 0, "llegué a las tres de la tarde porque tuve una reunión"),
    ("¿Quién abrió la bodega?", ["yo", "Luis"], 1, "Luis abrió la bodega por la mañana"),
    ("¿Cuándo vendrá Luis mañana?", ["por la mañana", "por la tarde"], 1, "Luis vendrá por la tarde"),
]
C["HABLA"] = [
    "Todos los días yo ______ a las ocho.（llegar）",
    "Ayer yo ______ el correo.（revisar）",
    "Mañana yo ______ a la bodega.（llegar）",
    "Ayer yo ______ la factura.（pagar）",
    "Tengo una reunión a las tres ______ tarde.（下午，后面跟钟点）",
    "Trabajo en la bodega ______ mañana.（上午，没有钟点）",
]
C["ESCRITO"] = {
    "titulo": "Todos los días, ayer y mañana",
    "pide": "先看<b>时间词</b>：todos los días → 现在，ayer → 过去，mañana → 将来。说时间<b>没钟点用 por la，有钟点用 de la</b>。",
    "lineas": [
        ["Todos los días yo ______ a la bodega", "llegar"],
        ["… ______ .", "上午"],
        ["Pero ayer yo ______ a las dos", "llegar"],
        ["… ______ .", "下午"],
        ["Primero ______ la factura", "pagar"],
        ["y ______ el recibo en la oficina.", "buscar"],
        ["Mañana yo ______ el correo", "revisar"],
        ["… ______ .", "下午"],
    ],
}

CLAVE = ["saqué", "trabajo", "mandaré", "entregué", "sale", "trabajará", "cargué", "como", "iré", "firmó"]
texto = set(M.fichas(" ".join(C["TEXTO"])))
fugas = [w for w in CLAVE if w in texto]
assert not fugas, f"短文泄听写答案: {fugas}"
TEX = C["TEXTO"]; C["TEXTO"] = ["-"]
M.construir(C, "d1227")
p = M.SP / "d1227_data.json"
D = json.loads(p.read_text())
D["texto"] = [{"i": i, "es": s} for i, s in enumerate(TEX)]
p.write_text(json.dumps(D, ensure_ascii=False))
print("ok d1227 data")
