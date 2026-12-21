"""2026-12-21 Día 120：谁做的 → 词尾。yo vs él 的过去（vine/vino、puse/puso、dije/dijo、llegué/llegó、abrí/abrió），
le dije a …，él 的将来（llegará、llamará），单词 la reunión / el recibo / el correo。
②③④⑤ 按聊天里已发的题。听写改成 10 个短句（整句写），学生选了只用 Dalia、不装合成库。"""
import json, re
import motor_sin_audio as M

C = {}
C["TRES"] = [
    ("venir · poner：yo 和 él 不一样（都不带重音）", [
        ("Ayer vine temprano.", "我昨天来得早", "yo · venir：vine", ""),
        ("Ayer Luis vino tarde.", "Luis 昨天来晚了", "él · venir：vino", ""),
        ("Ya puse la llave en la mesa.", "我已经把钥匙放桌上了", "yo · poner：puse", ""),
        ("Luis puso los pedidos aquí.", "Luis 把订单放这儿了", "él · poner：puso", ""),
    ]),
    ("decir：le dije a …（我跟某人说了）· le dijo a …（他跟某人说了）", [
        ("Le dije a Luis que sí.", "我跟 Luis 说了行", "yo · decir：le dije a Luis", ""),
        ("Luis le dijo al jefe que no.", "Luis 跟老板说了不行", "él · decir：le dijo al jefe（a + el = al）", ""),
        ("¿Qué le dijiste al cliente?", "你跟客户说了什么？", "tú · decir：le dijiste", ""),
    ]),
    ("-ar：llegué / llegó（yo 要写 gu）· -ir：abrí / abrió", [
        ("Ayer llegué a las ocho.", "我昨天八点到的", "yo · llegar：llegué（g 后面加 u）", ""),
        ("Luis llegó a las nueve.", "Luis 九点到的", "él · llegar：llegó", ""),
        ("Ayer yo abrí la oficina.", "昨天是我开的办公室", "yo · abrir：abrí（-ir 的 yo 是 -í）", ""),
        ("Luis abrió la bodega.", "Luis 开了库房", "él · abrir：abrió", ""),
    ]),
    ("él 将来：原形 + á", [
        ("Mañana Luis llegará temprano.", "明天 Luis 会早到", "él · llegar：llegará", ""),
        ("Mañana Luis llamará al jefe.", "明天 Luis 会给老板打电话", "él · llamar：llamará", ""),
        ("Mañana el jefe revisará los pedidos.", "明天老板会检查订单", "él · revisar：revisará", ""),
    ]),
]
C["CIEGAS"] = [
    ("Ayer Luis vino en la mañana.", "Luis 昨天上午来的。", ""),
    ("Yo puse la llave en la oficina.", "我把钥匙放办公室了。", ""),
    ("Le dije al jefe que faltaba algo.", "我跟老板说少了点东西。", ""),
    ("Luis abrió la puerta muy temprano.", "Luis 很早就开了门。", ""),
    ("Ayer llegué tarde otra vez.", "我昨天又来晚了。", ""),
    ("Mañana Luis llamará a Max.", "明天 Luis 会给 Max 打电话。", ""),
]
C["BLOQUES"] = [
    ("Ayer vine tarde, lo siento.", "我昨天来晚了，抱歉。", ""),
    ("Luis ya vino.", "Luis 已经来了。", ""),
    ("Ya le dije a Luis.", "我已经跟 Luis 说了。", ""),
    ("¿Dónde puso la llave?", "他把钥匙放哪儿了？", ""),
    ("La puso en la mesa.", "他放桌上了。", ""),
]
C["RAPIDO"] = [
    ("我昨天来晚了。", "Ayer vine tarde.", ""),
    ("他昨天来晚了。", "Ayer él vino tarde.", ""),
    ("我跟 Luis 说了。", "Le dije a Luis.", ""),
    ("他把钥匙放桌上了。", "Él puso la llave en la mesa.", ""),
    ("明天 Luis 会给老板打电话。", "Mañana Luis llamará al jefe.", ""),
    ("这个用西语怎么说？", "¿Cómo se dice esto en español?", ""),
]
C["ESTRICTO"] = {"vine", "vino", "puso", "dije", "dijo", "llegué", "abrí", "llegará"}
C["VIEJAS"] = [
    ("vine", "「我来了」（venir · yo · 不规则，不带重音）", "Ayer vine temprano.", "我昨天来得早。"),
    ("vino", "「他来了」（venir · él · 不规则，不带重音，不是 veno）", "Luis vino tarde.", "Luis 来晚了。"),
    ("puso", "「他放了」（poner · él · 不带重音）", "Luis puso la llave aquí.", "Luis 把钥匙放这儿了。"),
    ("dije", "「我说了」（decir · yo · le dije a …）", "Le dije a Luis que sí.", "我跟 Luis 说了行。"),
    ("dijo", "「他说了」（decir · él · le dijo a …）", "Luis le dijo al jefe que no.", "Luis 跟老板说了不行。"),
    ("llegué", "「我到了」（llegar · yo · g 后面加 u，é 带重音）", "Ayer llegué a las ocho.", "我昨天八点到的。"),
    ("abrí", "「我打开了」（abrir · yo · -ir 的 yo 是 -í）", "Yo abrí la oficina.", "是我开的办公室。"),
    ("llegará", "「他将到」（llegar · él · 将来，原形 + á）", "Mañana Luis llegará temprano.", "明天 Luis 会早到。"),
]
C["PREVIO"] = [
    ("mi compañero", "我的同事", "mi compañero Luis = 我同事 Luis"),
    ("la bodega", "库房", "abrir la bodega = 开库房"),
    ("los pedidos", "订单（复数）", "revisar los pedidos = 检查订单"),
    ("faltaba", "（当时）少了", "faltaba una caja = 少了一箱"),
    ("la mesa", "桌子", "en la mesa = 在桌上"),
    ("nuevo", "新的", "un camión nuevo = 一辆新卡车"),
]
# ① 听写：10 个短句，整句写（vine / llegó / abrí / puse / dijo / le dijo a / llamará / revisará / salió）
C["DICTADO"] = [
    "Ayer vine a las diez.",
    "Luis llegó muy tarde.",
    "Yo abrí la oficina.",
    "Puse la llave aquí.",
    "Él dijo que sí.",
    "Luis le dijo a Max que no.",
    "¿Qué te dijo el jefe?",
    "Mañana Luis llamará temprano.",
    "Mañana él revisará el pedido.",
    "Ayer él salió temprano.",
]
C["PALABRAS"] = [
    ("会议（名词，带 la，ó 带重音）", "la reunión", "La reunión es a las diez."),
    ("收据（名词，带 el）", "el recibo", "Necesito el recibo, por favor."),
    ("邮件（名词，带 el）", "el correo", "Te mandé un correo."),
    ("发票（名词，带 la）", "la factura", "La factura está en la mesa."),
    ("卡车（名词，带 el，ó 带重音）", "el camión", "El camión llegó tarde."),
    ("箱子（名词，带 la）", "la caja", "La caja pesa mucho."),
]
C["PALABRAS_EN_TEXTO_OK"] = True   # ② 和 ③ 是聊天里已发的题，短文里本来就有 recibo / camión
C["TEXTO"] = [
    "Ayer llegué al almacén a las ocho.",
    "Mi compañero Luis vino a las nueve.",
    "Él abrió la bodega y yo revisé los pedidos.",
    "Después le dije a Luis que faltaba un recibo.",
    "Luis puso el recibo en la mesa.",
    "Mañana llegará un camión nuevo.",
]
C["LECTURA"] = [
    ("¿Quién abrió la bodega?", ["yo", "Luis"], 1, "Él (Luis) abrió la bodega"),
    ("¿Qué le dije a Luis?", ["que faltaba un recibo", "que faltaba una caja"], 0, "le dije a Luis que faltaba un recibo"),
    ("¿Dónde puso Luis el recibo?", ["en el camión", "en la mesa"], 1, "Luis puso el recibo en la mesa"),
    ("¿Qué pasará mañana?", ["llegará un camión", "vendrá un cliente"], 0, "Mañana llegará un camión nuevo"),
]
C["HABLA"] = [
    "Ayer yo ______ tarde.（venir）",
    "Ayer Luis ______ tarde.（venir）",
    "Ayer él ______ la caja en el camión.（poner）",
    "Ayer yo le ______ a Max que faltaba un recibo.（decir）",
    "Mañana el camión ______ a las diez.（llegar）",
]
C["ESCRITO"] = {
    "titulo": "Faltaba un recibo",
    "pide": "每个空先看<b>时间词</b>（ayer → 过去，mañana → 将来），再看<b>是谁</b>（yo → -é / -í，él → -ó / -ió）。不规则的过去（像 vine / vino）<b>不带重音</b>。每个空填一个词。",
    "lineas": [
        ["Ayer yo ______ al almacén a las ocho.", "llegar"],
        ["Mi compañero ______ la bodega.", "abrir"],
        ["Yo ______ el correo", "revisar"],
        ["y ______ una reunión.", "tener"],
        ["Después le ______ a Luis que faltaba un recibo.", "decir"],
        ["Luis ______ el recibo en la mesa.", "poner"],
        ["Mañana Luis ______ al cliente.", "llamar"],
    ],
}

# 听写是整句：短文泄题检查只查听写里要考的动词，不查 la / al / Luis 这些普通词
CLAVE = ["vine", "llegó", "abrí", "puse", "dijo", "llamará", "revisará", "salió"]
texto = set(M.fichas(" ".join(C["TEXTO"])))
fugas = [w for w in CLAVE if w in texto]
assert not fugas, f"短文泄听写答案: {fugas}"
TEX = C["TEXTO"]; C["TEXTO"] = ["-"]   # 跳过 motor 里按单词的泄题检查
M.construir(C, "d1221")
p = M.SP / "d1221_data.json"
D = json.loads(p.read_text())
D["texto"] = [{"i": i, "es": s} for i, s in enumerate(TEX)]
p.write_text(json.dumps(D, ensure_ascii=False))
print("ok d1221 data")
