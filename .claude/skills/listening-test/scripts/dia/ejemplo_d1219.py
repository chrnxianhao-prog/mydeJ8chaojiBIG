"""2026-12-19 Día 118：不规则过去式词干不带重音（traje/trajo vine/vino dije/dijo pude/pudo puse/puso tuve/tuvo estuve/estuvo hice/hizo）
对比规则 yo -é / él -ó（llamé llamó revisé）。②③④⑤ 按聊天里已发的题。"""
from motor_dia import construir
C = {}
C["TRES"] = [
    ("traer · venir：yo traje / vine · él trajo / vino（不带重音）", [
        ("Ayer traje la factura nueva.", "昨天我把新发票带来了", "traer：yo traje（不是 trajé）", "traje la factura"),
        ("El chofer trajo el recibo ayer.", "司机昨天把收据带来了", "traer：él trajo（不是 trajó）", "trajo el recibo"),
        ("Hoy vine temprano al almacén.", "今天我早早来了仓库", "venir：yo vine（不是 viné）", "vine temprano"),
    ]),
    ("decir · poder：yo dije / pude · él dijo / pudo（不带重音）", [
        ("Ya le dije al cliente que sí.", "我已经跟客户说行了", "decir：yo dije", "dije al cliente"),
        ("El jefe me dijo el precio.", "老板跟我说了价格", "decir：él dijo", "dijo el precio"),
        ("Ayer no pude abrir la puerta.", "昨天我开不了门", "poder：yo pude", "no pude abrir"),
    ]),
    ("不规则不带重音 · 规则才带：puse / estuvo / hice ↔ revisó", [
        ("Ya puse la llave en la mesa.", "我已经把钥匙放桌上了", "poner：yo puse", "puse la llave"),
        ("Luis estuvo en la reunión ayer.", "Luis 昨天在开会", "estar：él estuvo", "estuvo en la reunión"),
        ("Yo hice la factura y Luis la revisó.", "我开的发票，Luis 检查的", "hice 不带重音 · revisó 带重音（规则）", "hice la factura"),
    ]),
]
C["CIEGAS"] = [
    ("Ayer el chofer trajo una caja rota.", "昨天司机带来一个破箱子。", "trajo"),
    ("Don Ramiro no pudo venir a la reunión.", "Ramiro 没能来开会。", "pudo"),
    ("Hoy vine al almacén en camión.", "今天我坐卡车来的仓库。", "vine"),
    ("Luis me dijo que faltaba la llave.", "Luis 跟我说钥匙不见了。", "dijo"),
    ("El viernes tuve mucho trabajo.", "周五我活很多。", "tuve"),
    ("Ya llamé al proveedor otra vez.", "我又给供应商打了电话。", "llamé"),
]
C["BLOQUES"] = [
    ("Ya revisé la factura.", "发票我已经看过了。", "revisé la factura"),
    ("El precio está mal.", "价格不对。", "precio está mal"),
    ("Ya le dije al proveedor.", "我已经跟供应商说了。", "dije al proveedor"),
    ("Mañana viene el camión.", "明天卡车来。", "viene el camión"),
    ("¿Dónde puse la llave?", "我把钥匙放哪儿了？", "puse la llave"),
]
C["RAPIDO"] = [
    ("我昨天把收据带来了。", "Ayer traje el recibo.", "traje el recibo"),
    ("他昨天把收据带来了。", "Ayer él trajo el recibo.", "trajo el recibo"),
    ("我七点来的。", "Vine a las siete.", "vine a las siete"),
    ("他没能来。", "Él no pudo venir.", "no pudo venir"),
    ("我跟他说了。", "Se lo dije.", "lo dije"),
    ("这个用西语怎么说？", "¿Cómo se dice esto en español?", "cómo se dice esto"),
]
C["VIEJAS"] = [
    ("traje", "「我带来了」（traer · yo · 不规则，不带重音）", "Hoy traje la factura.", "今天我把发票带来了。"),
    ("trajo", "「他带来了」（traer · él · 不规则，不带重音）", "El chofer trajo el recibo.", "司机把收据带来了。"),
    ("vine", "「我来了」（venir · yo · 不规则，不带重音）", "Ayer vine temprano.", "昨天我来得早。"),
    ("vino", "「他来了」（venir · él · vin-，不带重音）", "El camión vino tarde.", "卡车来晚了。"),
    ("revisé", "「我检查了」（revisar · yo · 规则，带重音）", "Ya revisé el precio.", "价格我已经检查过了。"),
    ("llamé", "「我打了电话」（llamar · yo · 规则，带重音）", "Llamé al proveedor ayer.", "我昨天给供应商打了电话。"),
    ("el pedido", "订单、订的货（名词，带 el）", "El pedido llegó tarde.", "订的货到晚了。"),
    ("la devolución", "退货（名词，带 la，ó 带重音）", "Hicimos una devolución.", "我们办了一次退货。"),
]
C["ESTRICTO"] = {"traje", "trajo", "vine", "vino", "revisé", "llamé"}
C["PREVIO"] = [
    ("el jueves", "星期四", "el lunes 周一 · el jueves 周四"),
    ("estuvo enfermo", "（他）病了", "estar · él：estuvo，不规则，不带重音"),
    ("solo", "一个人、独自", "Yo hice todo solo = 我一个人全干了"),
    ("faltaba", "（当时）少了", "昨天学过 faltaban；少一样东西就是 faltaba"),
    ("busqué", "我找了", "buscar · yo：c 变 qu → busqu-é（规则，带重音）"),
    ("detrás de", "在……后面", "detrás de la puerta = 门后面"),
    ("temprano", "早", "salir temprano = 早走"),
]
# 听写：短文里有 vine / vino / dijo / pude，不能考，换成没出现的
C["DICTADO"] = ["terminé", "terminó", "traje", "trajo", "puse", "puso", "tuve", "tuvo", "dije", "estuve"]
C["PALABRAS"] = [
    ("发票（名词，带 la）", "la factura", "El chofer trajo la factura."),
    ("卡车（名词，带 el，ó 带重音）", "el camión", "El camión vino tarde."),
    ("钥匙（名词，带 la）", "la llave", "¿Dónde está la llave?"),
    ("会议（名词，带 la，ó 带重音）", "la reunión", "La reunión es a las diez."),
    ("价格（名词，带 el）", "el precio", "El precio está mal."),
    ("收据（名词，带 el）", "el recibo", "Necesito el recibo, por favor."),
]
C["TEXTO"] = [
    "El jueves vine al trabajo a las siete.",
    "Luis no vino porque estuvo enfermo.",
    "Yo hice todo solo.",
    "A las diez un cliente me dijo que faltaba algo.",
    "Busqué y encontré la caja detrás de la puerta.",
    "Por la tarde pude salir temprano.",
]
C["LECTURA"] = [
    ("¿A qué hora vine yo?", ["a las seis", "a las siete", "a las diez"], 1, "vine al trabajo a las siete"),
    ("¿Por qué no vino Luis?", ["estuvo enfermo", "tuvo mucho trabajo", "se equivocó"], 0, "no vino porque estuvo enfermo"),
    ("¿Dónde estaba la caja?", ["en el coche", "detrás de la puerta", "en la oficina"], 1, "encontré la caja detrás de la puerta"),
    ("¿Cómo terminó mi día?", ["salí tarde", "salí temprano", "no salí"], 1, "pude salir temprano"),
]
C["HABLA"] = [
    "「我昨天很早就来了。」→ Ayer ______ muy temprano.（venir · yo · 不规则，不带重音）",
    "「他没能来。」→ Él no ______ venir.（poder · él · 不规则）",
    "「我跟他说了。」→ Se lo ______.（decir · yo · 不规则）",
]
C["ESCRITO"] = {
    "titulo": "La factura",
    "pide": "每行先看<b>是不是不规则</b>：不规则的（traje、dijo、puse、vino……）<b>不带重音</b>；规则的 yo → <b>-é</b>、él → <b>-ó</b>。每个空填一个词。",
    "lineas": [
        ["El viernes Luis ______ la factura.", "traer · él · 不规则"],
        ["Yo la ______ con cuidado.", "revisar · yo"],
        ["El precio ______ mal.", "estar · él · 不规则"],
        ["Yo ______ al proveedor.", "llamar · yo"],
        ["El proveedor me ______ que sí.", "decir · él · 不规则"],
        ["Yo ______ la factura nueva en la mesa.", "poner · yo · 不规则"],
        ["El lunes Luis ______ al almacén otra vez.", "venir · él · 不规则"],
    ],
}
construir(C, "d1219")
