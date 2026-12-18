"""2026-12-18 Día 117：yo -é vs él -ó（先看主语）+ 不规则 yo/él 成对：hice/hizo traje/trajo vine/vino tuve/tuvo puse/puso。
②③ 按聊天里已发的题。③ 改成 a/b/c 三选一（模板打了补丁）。"""
from motor_dia import construir
C = {}
C["TRES"] = [
    ("规则 -ar：yo → -é · él → -ó（先看主语）", [
        ("Yo revisé las cajas ayer.", "昨天我检查了箱子", "yo → revis-é", "revisé las cajas"),
        ("Luis revisó las cajas ayer.", "昨天 Luis 检查了箱子", "Luis = él → revis-ó", "revisó las cajas"),
        ("Yo llamé al cliente temprano.", "我一早给客户打了电话", "yo → llam-é", "llamé al cliente"),
    ]),
    ("不规则：yo -e · él -o（都不带重音）", [
        ("Ayer traje el pedido.", "昨天我把订的货带来了", "traer：yo traje", "traje el pedido"),
        ("El chofer trajo las cajas grandes.", "司机把大箱子带来了", "traer：él trajo", "trajo las cajas"),
        ("Ayer hice la entrega a las diez.", "我十点送的货", "hacer：yo hice（e 前写 c）", "hice la entrega"),
    ]),
    ("tener · poner · venir：yo tuve / puse / vine · él tuvo / puso / vino", [
        ("Ayer tuve que contar todo otra vez.", "我得把所有东西再数一遍", "tener：yo tuve", "tuve que contar"),
        ("Luis puso las cajas en el anaquel.", "Luis 把箱子放到货架上了", "poner：él puso", "puso las cajas"),
        ("El chofer vino a las once.", "司机十一点来的", "venir：él vino（中间是 i）", "vino a las once"),
    ]),
]
C["CIEGAS"] = [
    ("Ayer revisé todas las entregas.", "昨天我检查了所有送货。", "revisé"),
    ("El cliente hizo una devolución grande.", "客户退了一大批货。", "hizo"),
    ("Hoy puse el pedido en la rampa.", "我把订的货放在坡道上了。", "puse"),
    ("Don Ramiro vino tarde otra vez.", "Ramiro 又来晚了。", "vino"),
    ("Luis tuvo que trabajar el domingo.", "Luis 周日得上班。", "tuvo"),
    ("Ayer terminé el inventario a las seis.", "六点我做完了盘点。", "terminé"),
]
C["BLOQUES"] = [
    ("Ya revisé el pedido.", "订的货我已经检查过了。", "revisé el pedido"),
    ("El chofer ya llegó.", "司机已经到了。", "chofer ya llegó"),
    ("Llamé al cliente, pero no contestó.", "我给客户打了电话，但他没接。", "no contestó"),
    ("Ya dejé las cajas en la rampa.", "箱子我放在坡道上了。", "dejé las cajas"),
    ("¿Quién hizo la devolución?", "退货是谁办的？", "hizo la devolución"),
]
C["RAPIDO"] = [
    ("我今天检查了箱子。", "Revisé las cajas hoy.", "revisé las cajas"),
    ("他今天检查了箱子。", "Él revisó las cajas hoy.", "revisó las cajas"),
    ("客户十点打来的电话。", "El cliente llamó a las diez.", "llamó a las diez"),
    ("司机把订的货带来了。", "El chofer trajo el pedido.", "trajo el pedido"),
    ("我昨天来晚了。", "Ayer vine tarde.", "vine tarde"),
    ("这个用西语怎么说？", "¿Cómo se dice esto en español?", "cómo se dice esto"),
]
C["VIEJAS"] = [
    ("revisé", "「我检查了」（revisar · yo · 那一次）", "Ayer revisé el pedido.", "昨天我检查了订的货。"),
    ("revisó", "「他检查了」（revisar · él · 那一次）", "Luis revisó el pedido.", "Luis 检查了订的货。"),
    ("llamé", "「我打了电话」（llamar · yo）", "Llamé al chofer temprano.", "我一早给司机打了电话。"),
    ("llamó", "「他打了电话」（llamar · él）", "El cliente llamó a las diez.", "客户十点打来的电话。"),
    ("traje", "「我带来了」（traer · yo · 不规则，不带重音）", "Hoy traje mi tarjeta.", "今天我把卡带来了。"),
    ("trajo", "「他带来了」（traer · él · 不规则，不带重音）", "El chofer trajo el pedido.", "司机把订的货带来了。"),
    ("puse", "「我放了」（poner · yo · 不规则）", "Puse la etiqueta en la caja.", "我把标签贴在箱子上了。"),
    ("vino", "「他来了」（venir · él · vin-，不是 veno）", "Don Ramiro vino a las diez.", "Ramiro 十点来的。"),
]
C["ESTRICTO"] = {"revisé", "revisó", "llamé", "llamó", "traje", "trajo", "puse", "vino"}
C["PREVIO"] = [
    ("llegué", "我到了", "llegar · yo：lleg-u-é，g 后面加 u，不然念成 he"),
    ("faltaban", "（当时）少了", "昨天学过：Faltaban dos cajas"),
    ("se equivocó", "弄错了", "昨天学过：el chofer se equivocó"),
    ("llevó", "（他）带去了、送去了", "llevar · él：llevó las cajas a otra tienda"),
    ("la tienda", "店", "otra tienda = 另一家店"),
    ("por la tarde", "下午", "por la mañana 上午 · por la tarde 下午"),
    ("regresó", "回来了", "regresar · él：el chofer regresó"),
]
C["DICTADO"] = ["terminé", "terminó", "encontré", "encontró", "traje", "trajo", "tuve", "tuvo", "vine", "vino"]
C["PALABRAS"] = [
    ("退货（名词，带 la，ó 带重音）", "la devolución", "Vamos a hacer una devolución."),
    ("订单、订的货（名词，带 el）", "el pedido", "El chofer trajo el pedido."),
    ("送货（名词，带 la）", "la entrega", "¿Cuándo es la próxima entrega?"),
    ("仓库（名词，带 el，é 带重音）", "el almacén", "Las cajas están en el almacén."),
    ("司机（名词，带 el）", "el chofer", "El chofer vino a las once."),
    ("箱子（名词，带 la）", "la caja", "Falta una caja grande."),
]
C["TEXTO"] = [
    "El lunes yo llegué temprano al almacén.",
    "Revisé el pedido y faltaban dos cajas.",
    "Llamé al cliente por teléfono.",
    "El chofer se equivocó y llevó las cajas a otra tienda.",
    "Por la tarde el chofer regresó con las dos cajas.",
    "Yo puse las cajas en el almacén.",
]
# ③ 三选一：(题, 选项, 正确下标, 依据)
C["LECTURA"] = [
    ("¿Quién llegó temprano?", ["el chofer", "yo", "el cliente"], 1, "yo llegué temprano —— llegué 是 yo"),
    ("¿Cuántas cajas faltaban?", ["una", "dos", "tres"], 1, "faltaban dos cajas"),
    ("¿Adónde llevó el chofer las cajas?", ["a otra tienda", "al almacén", "a la casa del cliente"], 0, "llevó las cajas a otra tienda"),
    ("¿Quién puso las cajas en el almacén?", ["el chofer", "el cliente", "yo"], 2, "Yo puse —— puse 是 yo（él 是 puso）"),
]
C["HABLA"] = [
    "「我昨天给仓库打了电话。」→ Ayer ______ al almacén.（llamar · yo · 那一次）",
    "「他把退货带回来了。」→ Él ______ la devolución.（traer · él · 不规则）",
    "「我把箱子放在那儿了。」→ ______ las cajas allí.（poner · yo · 不规则）",
]
C["ESCRITO"] = {
    "titulo": "La devolución",
    "pide": "今天专练<b>人称</b>：每行<b>先看主语是 yo 还是 él</b>，再定结尾。规则的 yo → <b>-é</b>、él → <b>-ó</b>；不规则的（hizo、tuve）<b>不带重音</b>。每个空填一个词。",
    "lineas": [
        ["El martes yo ______ las cajas.", "revisar · yo"],
        ["Luis ______ al cliente.", "llamar · él"],
        ["El cliente ______ la devolución el miércoles.", "hacer · él · 不规则"],
        ["Yo ______ el pedido otra vez.", "mandar · yo"],
        ["El chofer ______ tarde.", "llegar · él"],
        ["Yo ______ que esperar una hora.", "tener · yo · 不规则"],
    ],
}
C["PALABRAS_EN_TEXTO_OK"] = True   # ②③ 按聊天里已发的题，阅读里本来就有 pedido / almacén / chofer
construir(C, "d1218")
