"""2026-12-30 Día 125 中午（a）：第一份 WhatsApp 跟客户谈单（工具 / 百货 / 服装）。
重点：tener 一整套（tengo / tenemos / tiene / tuve / tendré / ¿tienes?）、estar + 形容词（estoy seguro、estuve muy ocupado、está disponible）、creo、sí 带重音。
②③④⑤ 按聊天里已发的题。听写 10 个短句（整句写），只用 Dalia。
③ 短文（聊天里已发）本身有 tenemos / tengo / tendré / estuve / creo，泄题检查只查短文里没有的关键词。"""
import json
import motor_sin_audio as M

C = {}
C["TRES"] = [
    ("tener 一整套：先看是谁、什么时候", [
        ("¿Tienes martillos?", "你有锤子吗？", "tú · 现在：tienes", ""),
        ("Sí, tengo cincuenta.", "有，我有五十个", "yo · 现在：tengo", ""),
        ("Tenemos tres colores.", "我们有三种颜色", "nosotros · 现在：tenemos（不是 tienemos）", ""),
        ("El cliente tiene prisa.", "客户很急", "él · 现在：tiene", ""),
        ("Ayer tuve muchos pedidos.", "我昨天订单很多", "ayer · yo：tuve（不是 tenen）", ""),
        ("El lunes tendré más camisas.", "星期一我会有更多衬衫", "将来 · yo：tendré（é 带重音）", ""),
    ]),
    ("estar + 形容词：忙不忙、确不确定、有没有货", [
        ("Hoy estoy muy ocupado.", "我今天很忙", "现在 · yo：estoy + muy（不是 mucho）", ""),
        ("Ayer estuve muy ocupado.", "我昨天很忙", "ayer · yo：estuve，estar 别漏", ""),
        ("No estoy seguro.", "我不确定", "「确定」也用 estar：no estoy seguro", ""),
        ("La talla grande está disponible.", "大号有货", "东西有没有货：está disponible", ""),
    ]),
    ("creo que · sí 带重音", [
        ("Creo que sí.", "我觉得是 / 我想可以", "creo：c-r-e-o（不是 cero「零」）", ""),
        ("Creo que llega el lunes.", "我觉得星期一到", "creo que + 句子", ""),
        ("Sí, te lo mando hoy.", "好的，我今天发给你", "sí 带重音＝是的", ""),
        ("Si compras cien, te dejo mejor precio.", "你买一百个，我给你更好的价", "si 不带重音＝如果", ""),
    ]),
]
C["CIEGAS"] = [
    ("¿Tienes tiempo hoy?", "你今天有空吗？", ""),
    ("Tenemos camisas en talla mediana.", "我们有中号的衬衫。", ""),
    ("Ayer tuve muchos mensajes.", "我昨天消息很多。", ""),
    ("No estoy seguro, te confirmo mañana.", "我不确定，明天跟你确认。", ""),
    ("Creo que el precio está bien.", "我觉得价格可以。", ""),
    ("Sí, el taladro está disponible.", "是的，电钻有货。", ""),
]
C["BLOQUES"] = [
    ("Hola, ¿tienes camisas negras?", "你好，你有黑色衬衫吗？", ""),
    ("Sí, tenemos en tres tallas.", "有，我们有三个尺码。", ""),
    ("¿Cuánto cuesta cada una?", "每件多少钱？", ""),
    ("Cuestan ciento cincuenta pesos.", "一百五十比索。", ""),
    ("Creo que es buen precio.", "我觉得价格不错。", ""),
]
C["RAPIDO"] = [
    ("你有锤子吗？", "¿Tienes martillos?", ""),
    ("我们有三种颜色。", "Tenemos tres colores.", ""),
    ("我昨天很忙。", "Ayer estuve muy ocupado.", ""),
    ("我不确定。", "No estoy seguro.", ""),
    ("我觉得是。", "Creo que sí.", ""),
    ("星期五我会有更多。", "El viernes tendré más.", ""),
]
C["ESTRICTO"] = {"tenemos", "tuve", "tendré", "estoy", "estuve", "sí"}
C["VIEJAS"] = [
    ("tenemos", "「我们有」（现在 · tener · nosotros，不是 tienemos）", "Tenemos camisas en azul.", "我们有蓝色的衬衫。"),
    ("tuve", "「我（那时）有」（ayer · tener · yo，不是 tenen）", "Ayer tuve mucho trabajo.", "我昨天活很多。"),
    ("tendré", "「我会有」（将来 · tener · yo · é 带重音）", "El viernes tendré más.", "星期五我会有更多。"),
    ("estuve", "「我（那时）很…」（ayer · estar · yo）", "Ayer estuve muy ocupado.", "我昨天很忙。"),
    ("estoy", "「我（现在）很…」（现在 · estar · yo）", "No estoy seguro.", "我不确定。"),
    ("creo", "我觉得（c-r-e-o，别写成 cero）", "Creo que sí.", "我觉得是。"),
    ("sí", "是的（带重音；不带的 si 是「如果」）", "Sí, tenemos.", "是的，我们有。"),
    ("mil", "一千（m-i-l）", "Tengo mil camisas.", "我有一千件衬衫。"),
]
C["PREVIO"] = [
    ("de algodón", "棉的", "camisas de algodón = 棉衬衫"),
    ("cada una", "每一件", "¿Cuánto cuesta cada una? = 每件多少钱？"),
    ("te dejo", "我给你（价格）算", "te dejo cada una en 130 = 每件给你算 130"),
    ("no vi", "我没看到", "ver 的 yo 过去：vi"),
    ("talla grande", "大号", "talla：尺码"),
    ("solo", "只", "solo tengo 20 = 我只有 20 件"),
]
# ① 听写：10 个短 WhatsApp 谈单句，整句写。tener 一整套、estar + 形容词、creo、sí（重音算分）
C["DICTADO"] = [
    "Hola, ¿tienes martillos?",
    "Sí, tenemos cien martillos.",
    "Ayer tuve muchos clientes.",
    "Hoy estoy muy ocupado con los envíos.",
    "¿Estás seguro de la cantidad?",
    "La gorra negra está disponible.",
    "Creo que el envío llega el martes.",
    "Mañana tendré más gorras.",
    "Mi cliente tiene prisa.",
    "Sí, puedes pagar por transferencia.",
]
C["PALABRAS"] = [
    ("价格（名词，带 el）", "el precio", "¿Cuál es el precio?"),
    ("尺码（名词，带 la）", "la talla", "Tengo la talla grande."),
    ("颜色（名词，带 el）", "el color", "Tenemos el color azul."),
    ("订单（名词，带 el）", "el pedido", "El pedido está listo."),
    ("工具（名词，带 la）", "la herramienta", "La herramienta es nueva."),
    ("衬衫（名词，带 la）", "la camisa", "La camisa es de algodón."),
]
C["PALABRAS_EN_TEXTO_OK"] = True
C["TEXTO"] = [
    "Cliente: Hola, ¿tienes camisas de algodón?",
    "Yo: Sí, tenemos camisas en tres colores: blanco, azul y negro.",
    "Cliente: ¿Cuánto cuesta cada una?",
    "Yo: Cuestan 150 pesos. Si compras 50, te dejo cada una en 130.",
    "Cliente: Perdón, ayer estuve muy ocupado y no vi tu mensaje. Creo que necesito 50. ¿Tienes talla grande?",
    "Yo: Sí, pero solo tengo 20. El viernes tendré más.",
]
C["LECTURA"] = [
    ("¿Cuántos colores tenemos?", ["dos", "tres"], 1, "tenemos camisas en tres colores"),
    ("¿Cuánto cuesta una camisa si compras 50?", ["150 pesos", "130 pesos"], 1, "Si compras 50, te dejo cada una en 130"),
    ("¿Por qué el cliente no vio el mensaje?", ["porque estuvo muy ocupado", "porque no tiene teléfono"], 0, "ayer estuve muy ocupado y no vi tu mensaje"),
    ("¿Cuándo tendré más camisas?", ["el viernes", "hoy"], 0, "El viernes tendré más"),
]
C["HABLA"] = [
    "Sí, nosotros ______ camisas en azul.（tener，我们现在）",
    "Ayer yo no ______ tiempo para contestar.（tener，过去）",
    "El viernes yo ______ más herramientas.（tener，将来）",
    "Ayer estuve ______ ocupado.（很）",
    "No ______ seguro del precio, te confirmo hoy.（estar，我现在）",
    "______ que el pedido llega el lunes.（我觉得）",
]
C["ESCRITO"] = {
    "titulo": "Responder al cliente en WhatsApp",
    "pide": "先看是谁、什么时候，再选 <b>tener / estar</b> 的形式，<b>重音算分</b>（sí、tendré）。「很忙」用 <b>estar + muy</b>。",
    "lineas": [
        ["Hola, perdón por responder tarde. Ayer ______ muy ocupado", "estar"],
        ["y no ______ tiempo.", "tener"],
        ["______ ,", "是的，带重音"],
        ["______ la camisa en talla grande.", "tener，我们现在"],
        ["______ que 130 pesos es buen precio.", "我觉得"],
        ["No ______ seguro del envío,", "estar，我现在"],
        ["pero el viernes ______ más información.", "tener，我将来"],
        ["¿______ tiempo para hablar hoy?", "tener，你现在"],
    ],
}

CLAVE = ["martillos", "cien", "clientes", "envíos", "cantidad", "gorra", "gorras", "disponible", "envío", "martes", "prisa", "transferencia", "pagar", "puedes", "estás"]
texto = set(M.fichas(" ".join(C["TEXTO"])))
fugas = [w for w in CLAVE if w in texto]
assert not fugas, f"短文泄听写答案: {fugas}"
TEX = C["TEXTO"]; C["TEXTO"] = ["-"]
M.construir(C, "d1230a")
p = M.SP / "d1230a_data.json"
D = json.loads(p.read_text())
D["texto"] = [{"i": i, "es": s} for i, s in enumerate(TEX)]
D["bloques"][0]["verbo"] = "跟读 3 遍 · 今天在 WhatsApp 上用一句"
for f in D["bloques"][0]["filas"]:
    f["regla"] = "跟客户谈单用"
p.write_text(json.dumps(D, ensure_ascii=False))
print("ok d1230a data")
