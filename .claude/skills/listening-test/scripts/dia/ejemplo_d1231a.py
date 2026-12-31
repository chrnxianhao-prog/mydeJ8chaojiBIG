"""2026-12-31 Día 126 中午（a）：WhatsApp 跟客户谈单，卖锤子、鞋子、衣服。
重点：creo que、数字（cincuenta / ochenta / cien / mil）、阴阳性和单复数（muchos zapatos / muchas gorras / el precio）、对 tú 说话（¿tienes? ¿puedes? ¿vienes?）。
生词复习 ②③④⑤ 按聊天里已发的题。听写 5 句（整句写），只用 Dalia。
③ 短文是聊天里已发的那段，跟听写有同样的复习词（martillo、cincuenta、envío…）：这是有意的复现，泄题检查不查。"""
import json
import motor_sin_audio as M

C = {}
C["TRES"] = [
    ("数字：价格和数量", [
        ("Cuesta cincuenta pesos.", "五十比索", "cincuenta：c-i-n-c-u-e-n-t-a（不是 ciencuanta）", ""),
        ("Cada uno cuesta setenta.", "每个七十", "setenta", ""),
        ("Cuestan ochenta pesos.", "八十比索", "ochenta：o-ch-e-n-t-a（不是 ochienta）", ""),
        ("El envío cuesta cien pesos.", "运费一百比索", "cien：正好一百", ""),
        ("Ciento veinte por paquete.", "一包一百二十", "一百多：ciento + 数", ""),
        ("Tengo mil pantalones.", "我有一千条裤子", "mil：m-i-l（不是 mili）", ""),
    ]),
    ("阴阳性和单复数：先看名词", [
        ("Tenemos muchos martillos.", "我们有很多锤子", "el martillo → muchos martillos", ""),
        ("Tengo muchas gorras.", "我有很多帽子", "la gorra → muchas gorras（不是 mucho gorras）", ""),
        ("Los pantalones son negros.", "裤子是黑色的", "los pantalones 一直用复数", ""),
        ("Las camisas blancas llegan hoy.", "白衬衫今天到", "las camisas → blancas、llegan", ""),
        ("El precio es bueno.", "价格不错", "el precio（不是 la precio）", ""),
    ]),
    ("对客户说「你」· creo que", [
        ("¿Tienes zapatos negros?", "你有黑鞋吗？", "tú：tienes（我：tengo）", ""),
        ("¿Puedes pagar hoy?", "你今天能付吗？", "tú：puedes", ""),
        ("¿Vienes a mi tienda?", "你来我店里吗？", "tú：vienes，后面带 a", ""),
        ("¿Necesitas envío?", "你要发货吗？", "tú：necesitas；envío 是名词", ""),
        ("Creo que sí.", "我觉得可以", "creo：c-r-e-o（不是 cero）", ""),
    ]),
]
C["CIEGAS"] = [
    ("¿Tienes martillos grandes?", "你有大锤子吗？", ""),
    ("Creo que el paquete llega mañana.", "我觉得包裹明天到。", ""),
    ("Tenemos muchas camisas blancas.", "我们有很多白衬衫。", ""),
    ("Cada par cuesta ochenta pesos.", "每双八十比索。", ""),
    ("¿Puedes pagar con transferencia?", "你能转账付吗？", ""),
    ("Si compras cien, te doy un descuento.", "你买一百个，我给你打折。", ""),
]
C["BLOQUES"] = [
    ("Hola, ¿tienes zapatos negros?", "你好，你有黑鞋吗？", ""),
    ("Sí, tenemos muchos zapatos.", "有，我们有很多鞋。", ""),
    ("¿Cuánto cuesta cada par?", "每双多少钱？", ""),
    ("Cada par cuesta ochenta pesos.", "每双八十比索。", ""),
    ("Creo que es buen precio.", "我觉得价格不错。", ""),
]
C["RAPIDO"] = [
    ("你有锤子吗？", "¿Tienes martillos?", ""),
    ("我有很多帽子。", "Tengo muchas gorras.", ""),
    ("运费一百比索。", "El envío cuesta cien pesos.", ""),
    ("我觉得是。", "Creo que sí.", ""),
    ("你能今天付吗？", "¿Puedes pagar hoy?", ""),
    ("每个五十。", "Cada uno cuesta cincuenta.", ""),
]
# 生词复习的词：错过的要连对两次才拿掉
C["ESTRICTO"] = {"el envío"}
C["VIEJAS"] = [
    ("el envío", "发货、运费（名词，带 el，í 带重音）", "El envío cuesta cien pesos.", "运费一百比索。"),
    ("la transferencia", "转账（带 la）", "Pago con transferencia.", "我转账付。"),
    ("el paquete", "一包、一箱（带 el，p 开头）", "El paquete tiene doce.", "一包十二个。"),
    ("cincuenta", "五十（c-i-n-c-u-e-n-t-a）", "Necesito cincuenta.", "我要五十个。"),
    ("el cliente", "客户（带 el）", "El cliente tiene prisa.", "客户很急。"),
    ("la gorra", "帽子（带 la）", "La gorra es negra.", "帽子是黑色的。"),
    ("creo que", "我觉得（c-r-e-o，别写成 cero）", "Creo que llega hoy.", "我觉得今天到。"),
    ("necesito", "我需要（n-e-c-e-s-i-t-o）", "Necesito tres paquetes.", "我要三包。"),
]
C["PREVIO"] = [
    ("cada uno", "每一个", "¿Cuánto cuesta cada uno? = 每个多少钱？"),
    ("si compras", "如果你买", "si 不带重音＝如果"),
    ("te dejo", "我给你（价格）算", "te dejo cada uno en setenta = 每个给你算七十"),
    ("perfecto", "好的、没问题", "Perfecto. = 好的。"),
    ("hoy", "今天", "pago hoy = 我今天付"),
    ("en efectivo", "付现金", "con transferencia o en efectivo"),
]
# ① 听写：5 句 WhatsApp 谈单消息，整句写。数字、阴阳性、tú、creo que（重音算分）
C["DICTADO"] = [
    "Creo que el martillo cuesta ochenta pesos.",
    "Tenemos mil pantalones en talla grande.",
    "Si compras cincuenta, te doy un descuento.",
    "El envío cuesta cien pesos.",
    "¿Puedes pagar por transferencia hoy?",
]
C["PALABRAS"] = [
    ("锤子（名词，带 el）", "el martillo", "¿Tienes el martillo grande?"),
    ("裤子（名词，复数，带 los）", "los pantalones", "Los pantalones son negros."),
    ("折扣（名词，带 el）", "el descuento", "Te doy un descuento."),
    ("100", "cien", "El envío cuesta cien pesos."),
    ("1000", "mil", "Tengo mil camisas."),
    ("鞋子（名词，复数，带 los）", "los zapatos", "Los zapatos son de talla 27."),
]
C["PALABRAS_EN_TEXTO_OK"] = True
C["TEXTO"] = [
    "Cliente: Hola, ¿tienes martillos?",
    "Yo: Sí, tenemos muchos martillos. Cuestan ochenta pesos cada uno.",
    "Cliente: ¿Puedes darme un descuento? Necesito cincuenta.",
    "Yo: Creo que sí. Si compras cincuenta, te dejo cada uno en setenta.",
    "Cliente: Perfecto. ¿Cuánto cuesta el envío?",
    "Yo: El envío cuesta cien pesos. ¿Puedes pagar con transferencia?",
    "Cliente: Sí, pago con transferencia hoy.",
]
C["LECTURA"] = [
    ("¿Cuánto cuesta un martillo sin descuento?", ["setenta pesos", "ochenta pesos"], 1, "Cuestan ochenta pesos cada uno"),
    ("¿Cuántos martillos necesita el cliente?", ["cincuenta", "quince"], 0, "Necesito cincuenta"),
    ("¿Cuánto cuesta el envío?", ["cien pesos", "mil pesos"], 0, "El envío cuesta cien pesos"),
    ("¿Cómo paga el cliente?", ["con transferencia", "en efectivo"], 0, "pago con transferencia hoy"),
]
C["HABLA"] = [
    "______ que el paquete llega el martes.（我觉得）",
    "Tenemos ______ pantalones en talla grande.（很多，注意阴阳性）",
    "Las camisas ______ el viernes.（llegar，现在时，复数）",
    "¿______ tiempo para hablar hoy?（tener，你现在）",
    "El martillo cuesta ______ pesos.（50）",
    "¿______ pagar con transferencia?（poder，你现在）",
]
C["ESCRITO"] = {
    "titulo": "Responder al cliente en WhatsApp",
    "pide": "回客户的消息。先看名词是阳性还是阴性、单数还是复数，再写 <b>muchos / muchas、blancos / blancas</b>；对客户说「你」用 <b>tú</b> 的形式。<b>重音算分</b>（sí、envío）。",
    "lineas": [
        ["Hola, ______ , tenemos zapatos.", "是的，带重音"],
        ["______ que la talla 27 es buena para ti.", "我觉得"],
        ["Tenemos ______ zapatos negros", "很多，注意阴阳性"],
        ["y pocas gorras ______ .", "白色的，复数"],
        ["Cada par cuesta ______ pesos.", "80"],
        ["El ______", "运费"],
        ["cuesta ______ pesos.", "100"],
        ["¿______ pagar hoy?", "poder，你现在"],
    ],
}

TEX = C["TEXTO"]; C["TEXTO"] = ["-"]
M.construir(C, "d1231a")
p = M.SP / "d1231a_data.json"
D = json.loads(p.read_text())
D["texto"] = [{"i": i, "es": s} for i, s in enumerate(TEX)]
D["bloques"][0]["verbo"] = "跟读 3 遍 · 今天在 WhatsApp 上用一句"
for f in D["bloques"][0]["filas"]:
    f["regla"] = "跟客户谈单用"
p.write_text(json.dumps(D, ensure_ascii=False))
print("ok d1231a data")
