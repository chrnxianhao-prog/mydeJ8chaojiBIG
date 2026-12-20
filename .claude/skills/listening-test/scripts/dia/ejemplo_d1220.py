"""2026-12-20 Día 119：看时间词选时态（cada día 现在 · ayer 过去 · mañana 将来），
él 过去 -ar → -ó、-er/-ir → -ió，venir/decir/estar 不规则不带重音，poder（没 n）vs poner（有 n）三个时态。
②③④⑤ 按聊天里已发的题。"""
from motor_sin_audio import construir   # 12-20 学生选了只用 Dalia，不装合成库
C = {}
C["TRES"] = [
    ("先看时间词：cada día → 现在 · ayer → 过去 · mañana → 将来", [
        ("Cada día reviso las cajas.", "我每天检查箱子", "cada día → 现在：reviso", "reviso las cajas"),
        ("Ayer revisé las cajas.", "昨天我检查了箱子", "ayer → 过去：revisé（规则，带重音）", "revisé las cajas"),
        ("Mañana revisaré las cajas.", "明天我检查箱子", "mañana → 将来：原形 + é", "revisaré las cajas"),
    ]),
    ("él 过去：-ar → -ó · -er / -ir → -ió", [
        ("Ayer Luis revisó la factura.", "昨天 Luis 检查了发票", "revisar（-ar）：revisó", "revisó la factura"),
        ("Ayer Luis comió en el almacén.", "昨天 Luis 在仓库吃的饭", "comer（-er）：comió（不是 comó）", "comió en el almacén"),
        ("Luis salió tarde del trabajo.", "Luis 下班走得晚", "salir（-ir）：salió", "salió tarde"),
    ]),
    ("poder 没 n · poner 有 n（过去 + 将来）", [
        ("Ayer no pude abrir la bodega.", "昨天我开不了库房", "poder · 过去：pude", "no pude abrir"),
        ("Ya puse la caja en el camión.", "我已经把箱子放卡车上了", "poner · 过去：puse", "puse la caja"),
        ("Mañana no podré trabajar.", "明天我不能上班", "poder · 将来：podré（没 n）", "podré trabajar"),
        ("Mañana pondré la caja en la mesa.", "明天我把箱子放桌上", "poner · 将来：pondré（有 n）", "pondré la caja"),
    ]),
    ("venir · decir · estar：不规则，不带重音", [
        ("El chofer vino tarde ayer.", "司机昨天来晚了", "venir · él：vino", "vino tarde"),
        ("Luis me dijo el precio.", "Luis 跟我说了价格", "decir · él：dijo", "dijo el precio"),
        ("Ayer estuve en la oficina.", "昨天我在办公室", "estar · yo：estuve", "estuve en la oficina"),
    ]),
]
C["CIEGAS"] = [
    ("Cada día Luis revisa las cajas.", "Luis 每天检查箱子。", "revisa"),
    ("Ayer el cliente no pudo venir.", "昨天客户没能来。", "pudo"),
    ("Mañana pondré las cajas en el camión.", "明天我把箱子放卡车上。", "pondré"),
    ("Hoy Luis comió muy rápido.", "Luis 今天吃得很快。", "comió"),
    ("El jefe estuvo en la oficina toda la tarde.", "老板一下午都在办公室。", "estuvo"),
    ("Ayer el chofer dijo que no.", "昨天司机说不行。", "dijo"),
]
C["BLOQUES"] = [
    ("Hoy no puedo, lo siento.", "今天我不行，抱歉。", "no puedo"),
    ("Ayer tampoco pude.", "昨天我也没能。", "tampoco pude"),
    ("Mañana sí podré.", "明天我可以。", "sí podré"),
    ("¿Dónde pusiste las cajas?", "你把箱子放哪儿了？", "pusiste las cajas"),
    ("Las puse en el camión.", "我放卡车上了。", "puse en el camión"),
]
C["RAPIDO"] = [
    ("我每天检查箱子。", "Cada día reviso las cajas.", "reviso las cajas"),
    ("他昨天吃了。", "Ayer él comió.", "él comió"),
    ("我昨天很晚才走。", "Ayer salí tarde.", "salí tarde"),
    ("明天我能来。", "Mañana podré venir.", "podré venir"),
    ("明天他把箱子放卡车上。", "Mañana él pondrá la caja en el camión.", "pondrá la caja"),
    ("这个用西语怎么说？", "¿Cómo se dice esto en español?", "cómo se dice esto"),
]
C["VIEJAS"] = [
    ("dije", "「我说了」（decir · yo · 不规则，不带重音）", "Ya le dije que sí.", "我已经跟他说行了。"),
    ("dijo", "「他说了」（decir · él · 不规则，不带重音）", "El chofer dijo que no.", "司机说不行。"),
    ("pudo", "「他（没）能」（poder · él · 过去，没 n）", "Luis no pudo venir.", "Luis 没能来。"),
    ("estuvo", "「他在」（estar · él · 过去，不带重音）", "El jefe estuvo aquí.", "老板来过这儿。"),
    ("comió", "「他吃了」（comer · él · -er 用 -ió）", "Luis comió temprano.", "Luis 吃得早。"),
    ("abrió", "「他打开了」（abrir · él · -ir 用 -ió）", "Luis abrió la bodega.", "Luis 开了库房。"),
    ("podré", "「我将能」（poder · yo · 将来，没 n，é 带重音）", "Mañana podré trabajar.", "明天我能上班。"),
    ("pondré", "「我将放」（poner · yo · 将来，有 n，é 带重音）", "Mañana pondré la caja aquí.", "明天我把箱子放这儿。"),
]
C["ESTRICTO"] = {"dije", "dijo", "pudo", "estuvo", "comió", "abrió", "podré", "pondré"}
C["PREVIO"] = [
    ("a las ocho", "八点", "a las ocho · a las diez = 八点 · 十点"),
    ("la bodega", "库房", "abrir la bodega = 开库房"),
    ("faltaba", "（当时）少了", "faltaba una caja = 少了一箱"),
    ("encontrarla", "找到它", "encontrar + la（la caja）连在一起写"),
    ("llamará", "（他）将打电话", "llamar · él · 将来：原形 + á"),
    ("el proveedor", "供应商", "llamar al proveedor = 给供应商打电话"),
]
# 听写：短文里有 llegó / revisó / vino / dijo / pudo，不能考；revisé 单念解码后常丢重音，换 terminé
C["DICTADO"] = ["terminé", "terminó", "comí", "comió", "salí", "salió", "dije", "estuvo", "pude", "pondré"]
C["PALABRAS"] = [
    ("钥匙（名词，带 la）", "la llave", "¿Dónde está la llave?"),
    ("会议（名词，带 la，ó 带重音）", "la reunión", "La reunión es a las diez."),
    ("收据（名词，带 el）", "el recibo", "Necesito el recibo, por favor."),
    ("门（名词，带 la）", "la puerta", "La puerta está abierta."),
    ("订单（名词，带 el）", "el pedido", "El pedido llegó tarde."),
    ("邮件（名词，带 el）", "el correo", "Te mandé un correo."),
]
C["TEXTO"] = [
    "Ayer Luis llegó al almacén a las ocho.",
    "Abrió la bodega y revisó los pedidos.",
    "A las diez vino un cliente y le dijo que faltaba una caja.",
    "Luis no pudo encontrarla.",
    "Mañana Luis llamará al proveedor.",
]
C["LECTURA"] = [
    ("¿A qué hora llegó Luis?", ["a las diez", "a las ocho"], 1, "Luis llegó al almacén a las ocho"),
    ("¿Qué dijo el cliente?", ["que faltaba una caja", "que quería una factura"], 0, "le dijo que faltaba una caja"),
    ("¿Encontró Luis la caja?", ["no", "sí"], 0, "Luis no pudo encontrarla"),
    ("¿Qué hará Luis mañana?", ["llamará al proveedor", "abrirá la bodega"], 0, "Mañana Luis llamará al proveedor"),
]
C["HABLA"] = [
    "Ayer yo ______ a las nueve.（venir）",
    "Mañana Luis no ______ venir.（poder）",
    "Ayer él ______ la llave en la mesa.（poner）",
    "Cada día yo ______ la bodega.（abrir）",
]
C["ESCRITO"] = {
    "titulo": "Faltaba una caja",
    "pide": "每个空先看<b>时间词</b>：ayer → 过去，mañana → 将来。再看是<b>谁</b>（yo / un cliente）。poder 没 n，poner 有 n。每个空填一个词。",
    "lineas": [
        ["Ayer yo ______ al almacén a las nueve.", "llegar"],
        ["______ la bodega", "abrir"],
        ["y ______ allí toda la mañana.", "estar"],
        ["Un cliente ______", "venir"],
        ["y me ______ que faltaba una caja.", "decir"],
        ["Yo ______ otra caja en el camión.", "poner"],
        ["Mañana yo ______ al cliente.", "llamar"],
    ],
}
construir(C, "d1220")
