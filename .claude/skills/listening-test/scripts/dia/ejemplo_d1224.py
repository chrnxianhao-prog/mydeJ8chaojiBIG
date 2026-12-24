"""2026-12-24 Día 121：小词别漏（el / la、en la、a la / al、por la tarde）+ yo 的过去 -é（llegué gu、busqué qu、revisé），
单词 la reunión / el recibo / el correo，重音 sí / qué。②③④⑤ 按聊天里已发的题。听写 10 个短句（整句写），只用 Dalia。"""
import json
import motor_sin_audio as M

C = {}
C["TRES"] = [
    ("yo 的过去 -é：llegar → llegué（g 变 gu）· buscar → busqué（c 变 qu）", [
        ("Ayer llegué a las ocho.", "我昨天八点到的", "yo · llegar：llegué（g 后面加 u）", ""),
        ("Busqué la caja toda la mañana.", "我找了一上午箱子", "yo · buscar：busqué（c 变 qu）", ""),
        ("Ya revisé el pedido.", "我已经检查过订单了", "yo · revisar：revisé（é 带重音）", ""),
    ]),
    ("名词前带 el / la，别漏", [
        ("El jefe está en la oficina.", "老板在办公室", "el jefe · la oficina", ""),
        ("La reunión es a las diez.", "会议十点开", "la reunión（ó 带重音）", ""),
        ("Mandé el correo y el recibo.", "我发了邮件和收据", "el correo · el recibo", ""),
    ]),
    ("在哪儿 en la · 到哪儿 a la / al", [
        ("Trabajo en la bodega.", "我在仓库干活", "en la bodega = 在仓库里", ""),
        ("Luis vino a la bodega.", "Luis 来仓库了", "a la bodega = 到仓库（bodega 是阴性）", ""),
        ("Voy al almacén.", "我去库房", "a + el = al（almacén 是阳性）", ""),
    ]),
    ("时间带 la · sí 和 qué 带重音", [
        ("Llegué por la tarde.", "我下午到的", "por la tarde · por la mañana · por la noche", ""),
        ("Sí, ya llegó.", "对，已经到了", "sí（是的）带重音 · si（如果）不带", ""),
        ("¿Qué pasó ayer?", "昨天发生什么了？", "问句里的 qué 带重音", ""),
    ]),
]
C["CIEGAS"] = [
    ("El jefe vino por la mañana.", "老板是上午来的。", ""),
    ("Busqué el correo en la oficina.", "我在办公室找了那封邮件。", ""),
    ("Sí, la caja está en la bodega.", "对，箱子在仓库里。", ""),
    ("¿Qué le dijiste al jefe?", "你跟老板说了什么？", ""),
    ("Ayer llegué tarde a la oficina.", "我昨天到办公室晚了。", ""),
    ("La reunión fue por la tarde.", "会是下午开的。", ""),
]
C["BLOQUES"] = [
    ("Llegué a la bodega por la tarde.", "我下午到的仓库。", ""),
    ("El jefe está en la oficina.", "老板在办公室。", ""),
    ("¿Qué pasó?", "发生什么了？", ""),
    ("Busqué el recibo.", "我找了收据。", ""),
    ("Sí, ya lo encontré.", "对，我已经找到了。", ""),
]
C["RAPIDO"] = [
    ("我下午到的仓库。", "Llegué a la bodega por la tarde.", ""),
    ("老板在办公室。", "El jefe está en la oficina.", ""),
    ("我找了收据。", "Busqué el recibo.", ""),
    ("对，我看了邮件。", "Sí, revisé el correo.", ""),
    ("发生什么了？", "¿Qué pasó?", ""),
    ("这个用西语怎么说？", "¿Cómo se dice esto en español?", ""),
]
C["ESTRICTO"] = {"llegué", "busqué", "revisé", "la reunión", "sí"}
C["VIEJAS"] = [
    ("llegué", "「我到了」（llegar · yo · g 后面加 u，é 带重音）", "Ayer llegué a las ocho.", "我昨天八点到的。"),
    ("busqué", "「我找了」（buscar · yo · c 变 qu，é 带重音）", "Busqué el recibo.", "我找了收据。"),
    ("revisé", "「我检查了」（revisar · yo · é 带重音）", "Ya revisé el correo.", "我已经看过邮件了。"),
    ("la reunión", "会议（带 la，ó 带重音）", "Tuve una reunión con el jefe.", "我跟老板开了个会。"),
    ("el recibo", "收据（带 el）", "Necesito el recibo.", "我需要那张收据。"),
    ("el correo", "邮件（带 el，两个 r）", "Te mandé un correo.", "我给你发了封邮件。"),
    ("por la tarde", "在下午（别漏 la）", "Llegué por la tarde.", "我下午到的。"),
    ("sí", "是的（带重音）", "Sí, ya llegó.", "对，已经到了。"),
]
C["PREVIO"] = [
    ("toda la tarde", "一整个下午", "estuvo en la oficina toda la tarde = 整个下午都在办公室"),
    ("encontré", "我找到了", "encontré un recibo = 我找到一张收据"),
    ("me preguntó", "他问我", "el jefe me preguntó = 老板问我"),
    ("pasó", "发生了", "¿Qué pasó? = 发生什么了？"),
    ("me esperó", "他等我", "el jefe me esperó = 老板等我"),
    ("la oficina", "办公室", "en la oficina = 在办公室"),
]
# ① 听写：10 个短句，整句写。考 yo -é（pagué gu、saqué qu、trabajé、mandé）、小词、sí / qué
C["DICTADO"] = [
    "Pagué la factura por la noche.",
    "Saqué las cajas de la bodega.",
    "Trabajé en la oficina toda la mañana.",
    "Mandé el recibo por correo.",
    "Luis vino a la tienda.",
    "Sí, el camión ya salió.",
    "¿Qué hiciste por la mañana?",
    "El jefe está en la reunión.",
    "Mañana trabajaré en la bodega.",
    "Puse la caja en la mesa.",
]
C["PALABRAS"] = [
    ("会议（名词，带 la，ó 带重音）", "la reunión", "La reunión es a las diez."),
    ("收据（名词，带 el）", "el recibo", "Necesito el recibo, por favor."),
    ("邮件（名词，带 el）", "el correo", "Te mandé un correo."),
    ("仓库（名词，带 la）", "la bodega", "La bodega está cerrada."),
    ("老板（名词，带 el）", "el jefe", "El jefe llegó temprano."),
    ("下午（名词，带 la）", "la tarde", "Nos vemos en la tarde."),
]
C["PALABRAS_EN_TEXTO_OK"] = True   # ② 和 ③ 是聊天里已发的题，短文里本来就有 reunión / recibo / correo / bodega / jefe / tarde
C["TEXTO"] = [
    "Ayer por la tarde llegué a la bodega a las tres.",
    "El jefe estuvo en la oficina toda la tarde.",
    "Revisé el correo y encontré un recibo.",
    "Después tuve una reunión con el jefe.",
    "Él me preguntó: «¿Qué pasó con la caja?».",
    "Yo le dije: «Sí, ya llegó».",
    "Mañana llegaré a la bodega por la mañana.",
]
C["LECTURA"] = [
    ("¿Cuándo llegué a la bodega?", ["por la tarde", "por la mañana"], 0, "Ayer por la tarde llegué a la bodega"),
    ("¿Dónde estuvo el jefe?", ["en la bodega", "en la oficina"], 1, "El jefe estuvo en la oficina toda la tarde"),
    ("¿Qué encontré en el correo?", ["un recibo", "una factura"], 0, "Revisé el correo y encontré un recibo"),
    ("¿Cuándo llegaré mañana?", ["por la noche", "por la mañana"], 1, "Mañana llegaré a la bodega por la mañana"),
]
C["HABLA"] = [
    "Ayer yo ______ a las ocho.（llegar）",
    "Ayer trabajé ______ bodega.（在仓库）",
    "Ayer Luis vino ______ bodega.（到仓库）",
    "Ayer yo no ______ el correo.（revisar）",
    "Tengo una reunión ______ tarde.（下午）",
    "¿Vienes mañana? ______, vengo.（是的）",
]
C["ESCRITO"] = {
    "titulo": "Una tarde en la bodega",
    "pide": "动词先看<b>是谁、什么时候</b>（ayer + yo → -é，mañana → 将来）。中文提示的空要写西语，<b>小词别漏</b>（el / la、en la、por la）。",
    "lineas": [
        ["Ayer yo ______ a la bodega", "llegar"],
        ["… ______ .", "下午"],
        ["______ me esperó en la oficina.", "老板"],
        ["Yo ______ el correo", "revisar"],
        ["y ______ una reunión con él.", "tener"],
        ["Después yo ______ el recibo", "buscar"],
        ["… ______ .", "在仓库"],
        ["Mañana yo ______ al cliente.", "llamar"],
    ],
}

# 听写是整句：泄题检查只查听写里要考的动词，小词和 ② 的名词本来就在短文里
CLAVE = ["pagué", "saqué", "trabajé", "mandé", "vino", "salió", "hiciste", "trabajaré", "puse"]
texto = set(M.fichas(" ".join(C["TEXTO"])))
fugas = [w for w in CLAVE if w in texto]
assert not fugas, f"短文泄听写答案: {fugas}"
TEX = C["TEXTO"]; C["TEXTO"] = ["-"]
M.construir(C, "d1224")
p = M.SP / "d1224_data.json"
D = json.loads(p.read_text())
D["texto"] = [{"i": i, "es": s} for i, s in enumerate(TEX)]
p.write_text(json.dumps(D, ensure_ascii=False))
print("ok d1224 data")
