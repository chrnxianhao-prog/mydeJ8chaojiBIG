"""2027-01-01 Día 127 晚上（b）：WhatsApp 跟客户谈单，卖裤子和夹克，讲价加付款。
重点：数字用西语写（ciento cincuenta / ciento treinta / doscientos / diez / doce）、cuesta / cuestan、对客户说 tú（¿cómo quieres pagar? / si compras）、te doy un descuento、la tarjeta / la transferencia / en efectivo。
生词复习 ②③④⑤ 按聊天里已发的题。听写 5 句（整句写），只用 Dalia。
③ 短文是聊天里已发的那段，跟听写有同样的复习词（doscientos、efectivo、descuento…）：有意复现，泄题检查不查。"""
import json
import motor_sin_audio as M

C = {}
C["TRES"] = [
    ("数字：一百多、两百", [
        ("Cuesta ciento cincuenta pesos.", "一百五十比索", "150 = ciento + cincuenta（一百多用 ciento）", ""),
        ("Cuesta ciento treinta pesos.", "一百三十比索", "130 = ciento treinta", ""),
        ("Cuestan doscientos pesos.", "两百比索", "200 = doscientos（一个词）", ""),
        ("Necesito diez chaquetas.", "我要十件夹克", "10 = diez（d-i-e-z，不是 dize）", ""),
        ("Un paquete tiene doce pares.", "一包十二双", "12 = doce", ""),
        ("Cuesta cien pesos.", "一百比索", "正好 100 = cien；多一点就变 ciento", ""),
    ]),
    ("cuesta 还是 cuestan：看东西几个", [
        ("La chaqueta cuesta trescientos.", "夹克三百", "一件 → cuesta", ""),
        ("Las chaquetas cuestan trescientos.", "夹克（几件）都三百", "几件 → cuestan", ""),
        ("Los pantalones cuestan doscientos.", "裤子两百", "los pantalones 复数 → cuestan", ""),
        ("Cada par cuesta ochenta.", "每双八十", "cada par 是单数 → cuesta", ""),
        ("Cada uno cuesta cien.", "每个一百", "cada uno（不是 cada una）", ""),
    ]),
    ("讲价和付款", [
        ("Si compras diez, te doy un descuento.", "你买十个，我给你打折", "si compras（不是 comparas，comparar 是比较）", ""),
        ("Te doy un descuento.", "我给你打折", "我给你 = te doy（不是 tengo descuento）", ""),
        ("¿Cómo quieres pagar?", "你想怎么付？", "cómo = 怎么；quieres = 你想", ""),
        ("Con tarjeta o transferencia.", "刷卡或者转账", "la tarjeta（t-a-r-j-e-t-a）", ""),
        ("¿Pagas en efectivo?", "你付现金吗？", "en efectivo = 付现金", ""),
    ]),
]
C["CIEGAS"] = [
    ("¿Tienes chaquetas negras?", "你有黑夹克吗？", ""),
    ("Cada chaqueta cuesta ciento cincuenta.", "每件夹克一百五。", ""),
    ("Los pantalones cuestan doscientos pesos.", "裤子两百比索。", ""),
    ("Si compras doce, te doy un descuento.", "你买十二件，我给你打折。", ""),
    ("¿Cómo quieres pagar?", "你想怎么付？", ""),
    ("Sí, puedes pagar con tarjeta.", "可以，你能刷卡付。", ""),
]
C["BLOQUES"] = [
    ("Hola, ¿tienes chaquetas?", "你好，你有夹克吗？", ""),
    ("Sí, cada una cuesta ciento cincuenta.", "有，每件一百五。", ""),
    ("Es caro. Necesito diez.", "有点贵。我要十件。", ""),
    ("Si compras diez, te doy un descuento.", "你买十件，我给你打折。", ""),
    ("¿Cómo quieres pagar?", "你想怎么付？", ""),
]
C["RAPIDO"] = [
    ("每件一百五十。", "Cada una cuesta ciento cincuenta.", ""),
    ("裤子两百。", "Los pantalones cuestan doscientos.", ""),
    ("我给你打折。", "Te doy un descuento.", ""),
    ("你想怎么付？", "¿Cómo quieres pagar?", ""),
    ("我要十二件。", "Necesito doce.", ""),
    ("是的，可以转账。", "Sí, con transferencia.", ""),
]
C["ESTRICTO"] = set()
C["VIEJAS"] = [
    ("la transferencia", "转账（带 la，trans-fe-ren-cia）", "Pago con transferencia.", "我转账付。"),
    ("cincuenta", "五十（c-i-n-c-u-e-n-t-a）", "Necesito cincuenta.", "我要五十个。"),
    ("el martillo", "锤子（带 el）", "El martillo cuesta ochenta.", "锤子八十。"),
    ("los pantalones", "裤子（复数，带 los）", "Los pantalones son negros.", "裤子是黑色的。"),
    ("el descuento", "折扣（带 el）", "Te doy un descuento.", "我给你打折。"),
    ("la tarjeta", "银行卡（带 la，t-a-r-j-e-t-a）", "Pago con tarjeta.", "我刷卡付。"),
    ("doce", "十二", "Un paquete tiene doce.", "一包十二个。"),
    ("diez", "十（d-i-e-z）", "Necesito diez.", "我要十个。"),
]
C["PREVIO"] = [
    ("de mezclilla", "牛仔布的", "pantalones de mezclilla = 牛仔裤"),
    ("es caro", "有点贵", "caro = 贵；barato = 便宜"),
    ("te dejo", "我给你（价格）算", "te dejo cada uno en ciento ochenta = 每条给你算一百八"),
    ("ciento ochenta", "一百八十", "180 = ciento + ochenta"),
    ("en efectivo no", "不收现金", "con tarjeta o transferencia. En efectivo no."),
    ("el jueves", "星期四", "¿Cuándo llegan? Llegan el jueves."),
]
C["DICTADO"] = [
    "La chaqueta negra cuesta ciento cincuenta pesos.",
    "Los pantalones cuestan ciento treinta pesos.",
    "Si compras diez, te doy un descuento.",
    "¿Cómo quieres pagar, con tarjeta o en efectivo?",
    "Tengo doce chaquetas y doscientos pantalones.",
]
C["PALABRAS"] = [
    ("现金（名词，带 el）", "el efectivo", "¿Pagas en efectivo?"),
    ("夹克（名词，带 la）", "la chaqueta", "La chaqueta es negra."),
    ("总价（名词，带 el）", "el total", "El total es mil pesos."),
    ("发票（名词，带 la）", "la factura", "¿Necesitas factura?"),
    ("便宜的", "barato", "Es muy barato."),
    ("贵的", "caro", "Es caro."),
]
C["PALABRAS_EN_TEXTO_OK"] = True
C["TEXTO"] = [
    "Cliente: Hola, ¿tienes pantalones de mezclilla?",
    "Yo: Sí, tenemos pantalones en azul y negro. Cada uno cuesta doscientos pesos.",
    "Cliente: Es caro. Necesito treinta. ¿Puedes darme un descuento?",
    "Yo: Creo que sí. Si compras treinta, te dejo cada uno en ciento ochenta.",
    "Cliente: Bien. ¿Puedo pagar con tarjeta?",
    "Yo: Sí, con tarjeta o transferencia. En efectivo no.",
    "Cliente: Pago con transferencia. ¿Cuándo llegan?",
    "Yo: Llegan el jueves.",
]
C["LECTURA"] = [
    ("¿Cuánto cuesta un pantalón sin descuento?", ["doscientos pesos", "ciento ochenta pesos"], 0, "Cada uno cuesta doscientos pesos"),
    ("¿Cuántos pantalones necesita el cliente?", ["trece", "treinta"], 1, "Necesito treinta"),
    ("¿Cómo no puede pagar el cliente?", ["en efectivo", "con tarjeta"], 0, "En efectivo no"),
    ("¿Cuándo llegan los pantalones?", ["el martes", "el jueves"], 1, "Llegan el jueves"),
]
C["HABLA"] = [
    "¿Cómo ______ pagar?（querer，你现在）",
    "Si ______ veinte, te doy un descuento.（comprar，你现在）",
    "La chaqueta ______ trescientos pesos.（costar，单数）",
    "Los pantalones ______ doscientos pesos.（costar，复数）",
    "Te ______ un descuento.（dar，我现在）",
    "Necesito ______ camisas.（12，用西语写）",
]
C["ESCRITO"] = {
    "titulo": "Responder al cliente en WhatsApp",
    "pide": "回客户的消息。数字<b>用西语写出来</b>，一件用 <b>cuesta</b>，对客户说「你」用 <b>tú</b> 的形式。<b>重音算分</b>（sí）。",
    "lineas": [
        ["Hola, ______ , tenemos chaquetas negras.", "是的，带重音"],
        ["Cada una ______", "costar"],
        ["______ pesos.", "150，用西语写"],
        ["Si ______", "comprar，你"],
        ["______ , te", "10，用西语写"],
        ["______ un descuento.", "dar，我"],
        ["¿Cómo ______ pagar,", "querer，你"],
        ["con ______ o con tarjeta?", "转账"],
    ],
}

TEX = C["TEXTO"]; C["TEXTO"] = ["-"]
M.construir(C, "d0101b")
p = M.SP / "d0101b_data.json"
D = json.loads(p.read_text())
D["texto"] = [{"i": i, "es": s} for i, s in enumerate(TEX)]
D["bloques"][0]["verbo"] = "跟读 3 遍 · 今天在 WhatsApp 上用一句"
for f in D["bloques"][0]["filas"]:
    f["regla"] = "跟客户谈单用"
p.write_text(json.dumps(D, ensure_ascii=False))
print("ok d0101b data")
