"""2026-12-29 Día 124 中午（a）：estar 一整套（hoy estoy / ahora está / ayer estuve / mañana estaré，está 带重音）、
带钟点用 de la（a las nueve de la mañana）、没钟点 por la、nadie、personas、小词 a la / en la / el recibo。
②③④⑤ 按聊天里已发的题。听写 10 个短句（整句写），只用 Dalia。
③ 短文（聊天里已发）本身有 estoy / está / estuve / estaré / nadie / de la mañana，泄题检查只查短文里没有的关键词。"""
import json
import motor_sin_audio as M

C = {}
C["TRES"] = [
    ("estar 一整套：先看时间词", [
        ("Hoy estoy en la oficina.", "我今天在办公室", "hoy · yo：estoy", ""),
        ("Ahora Luis está en la bodega.", "Luis 现在在仓库", "ahora · él：está（á 带重音）", ""),
        ("Ayer estuve ocupado.", "我昨天很忙", "ayer · yo：estuve", ""),
        ("Mañana estaré libre.", "我明天有空", "mañana · yo：estaré（é 带重音）", ""),
    ]),
    ("「在哪儿」用 está，á 带重音", [
        ("¿Dónde está el recibo?", "收据在哪儿？", "dónde + está", ""),
        ("El camión está en la calle.", "卡车在街上", "东西在哪：está + en la", ""),
        ("El jefe no está aquí.", "老板不在这儿", "不在：no está", ""),
    ]),
    ("有钟点 de la · 没钟点 por la", [
        ("Llego a las nueve de la mañana.", "我上午九点到", "有钟点：a las nueve de la mañana", ""),
        ("Salgo a las cinco de la tarde.", "我下午五点走", "有钟点：a las cinco de la tarde", ""),
        ("Trabajo por la tarde.", "我下午干活", "没钟点：por la tarde", ""),
        ("No trabajamos por la noche.", "我们晚上不干活", "没钟点：por la noche", ""),
    ]),
    ("没有人 nadie · 很多人 personas", [
        ("No vino nadie.", "一个人都没来", "no + 动词 + nadie", ""),
        ("Nadie está en la oficina.", "办公室里没人", "nadie 放前面就不用 no", ""),
        ("Hay muchas personas en la bodega.", "仓库里有很多人", "personas：per-so-nas（er 在前）", ""),
    ]),
]
C["CIEGAS"] = [
    ("Hoy estoy en la bodega por la mañana.", "我今天上午在仓库。", ""),
    ("Luis está en la oficina.", "Luis 在办公室。", ""),
    ("Ayer estuve en la bodega toda la tarde.", "我昨天整个下午都在仓库。", ""),
    ("Mañana estaré libre por la tarde.", "我明天下午有空。", ""),
    ("No llegó nadie a las siete de la mañana.", "早上七点一个人都没来。", ""),
    ("Hay muchas personas en la reunión.", "会上有很多人。", ""),
]
C["BLOQUES"] = [
    ("¿Dónde estás?", "你在哪儿？", ""),
    ("Estoy en la bodega.", "我在仓库。", ""),
    ("¿Y Luis?", "那 Luis 呢？", ""),
    ("Luis está en la oficina.", "Luis 在办公室。", ""),
    ("Mañana estaré aquí a las siete de la mañana.", "我明天早上七点在这儿。", ""),
]
C["RAPIDO"] = [
    ("你在哪儿？", "¿Dónde estás?", ""),
    ("我在仓库。", "Estoy en la bodega.", ""),
    ("老板不在这儿。", "El jefe no está aquí.", ""),
    ("我昨天很忙。", "Ayer estuve ocupado.", ""),
    ("我明天上午九点到。", "Mañana llego a las nueve de la mañana.", ""),
    ("一个人都没来。", "No vino nadie.", ""),
]
C["ESTRICTO"] = {"estoy", "está", "estuve", "estaré", "nadie"}
C["VIEJAS"] = [
    ("estoy", "「我在 / 我（现在）是」（hoy · estar · yo）", "Hoy estoy en la oficina.", "我今天在办公室。"),
    ("está", "「他在」（ahora · estar · él · á 带重音）", "Luis está en la bodega.", "Luis 在仓库。"),
    ("estuve", "「我（那时）在」（ayer · estar · yo）", "Ayer estuve ocupado.", "我昨天很忙。"),
    ("estaré", "「我会在」（mañana · estar · yo · é 带重音）", "Mañana estaré en la bodega.", "我明天在仓库。"),
    ("nadie", "没有人（n-a-d-i-e）", "No vino nadie.", "一个人都没来。"),
    ("personas", "人们（复数，per 在前）", "Hay diez personas aquí.", "这里有十个人。"),
    ("de la tarde", "下午（跟在钟点后面）", "Salgo a las seis de la tarde.", "我下午六点走。"),
    ("por la tarde", "在下午（没钟点）", "Trabajo por la tarde.", "我下午干活。"),
]
C["PREVIO"] = [
    ("desde las ocho", "从八点起", "estoy aquí desde las ocho = 我八点起就在这儿"),
    ("aquí", "这儿", "Luis no está aquí = Luis 不在这儿"),
    ("toda la tarde", "整个下午", "toda + la tarde（la 别漏）"),
    ("no llegó nadie", "一个人都没来", "llegar 的 él 过去：llegó"),
    ("salgo", "我出去 / 我下班", "salir 的 yo：salgo（不规则）"),
    ("ocupado", "忙", "忙用 estar：estuve ocupado"),
]
# ① 听写：10 个短句，整句写。estoy / está / estuve / estaré（重音算分）、有钟点 de la、没钟点 por la、nadie、personas、el recibo / en la / a la
C["DICTADO"] = [
    "Hoy estoy en la bodega por la mañana.",
    "El recibo está en la oficina.",
    "Ayer estuve en la reunión por la tarde.",
    "Mañana estaré aquí a las ocho de la mañana.",
    "Luis está ocupado por la noche.",
    "No vino nadie a la bodega.",
    "Hay diez personas en la oficina.",
    "El camión llega a las tres de la tarde.",
    "Ayer Luis estuvo en la bodega.",
    "Mañana no estaré ocupado.",
]
C["PALABRAS"] = [
    ("仓库（名词，带 la）", "la bodega", "Estoy en la bodega."),
    ("收据（名词，带 el）", "el recibo", "El recibo está en la oficina."),
    ("会议（名词，带 la，ó 带重音）", "la reunión", "La reunión es a las diez."),
    ("晚上（名词，带 la）", "la noche", "No trabajo por la noche."),
    ("卡车（名词，带 el，ó 带重音）", "el camión", "El camión llega a las tres."),
    ("客户（名词，带 el）", "el cliente", "El cliente está en la oficina."),
]
C["PALABRAS_EN_TEXTO_OK"] = True
C["TEXTO"] = [
    "Hoy estoy en la oficina desde las ocho de la mañana.",
    "Luis no está aquí, está en la bodega.",
    "Ayer estuve ocupado toda la tarde y no llegó nadie a la oficina.",
    "Mañana estaré en la bodega a las siete de la mañana.",
    "Hoy salgo a las seis de la tarde.",
]
C["LECTURA"] = [
    ("¿Dónde estoy hoy?", ["en la oficina", "en la bodega"], 0, "Hoy estoy en la oficina"),
    ("¿Dónde está Luis?", ["en la oficina", "en la bodega"], 1, "Luis no está aquí, está en la bodega"),
    ("¿Quién llegó ayer a la oficina?", ["Luis", "nadie"], 1, "no llegó nadie a la oficina"),
    ("¿A qué hora salgo hoy?", ["a las seis de la tarde", "a las seis de la mañana"], 0, "Hoy salgo a las seis de la tarde"),
]
C["HABLA"] = [
    "Hoy yo ______ en la oficina.（estar）",
    "Ahora Luis ______ en la bodega.（estar）",
    "Ayer yo ______ ocupado.（estar）",
    "Mañana yo no ______ ocupado.（estar）",
    "Salgo a las seis ______ tarde.（下午，有钟点）",
    "No vino ______ a la reunión.（没有人）",
]
C["ESCRITO"] = {
    "titulo": "Hoy en la bodega",
    "pide": "先看时间词再选 <b>estar</b> 的形式（hoy / ahora、ayer、mañana），<b>重音算分</b>。有钟点用 <b>de la</b>，没钟点用 <b>por la</b>。",
    "lineas": [
        ["Hoy yo ______ en la bodega desde las siete", "estar"],
        ["… ______ .", "上午，有钟点"],
        ["Luis no ______ aquí,", "estar"],
        ["______ en la oficina.", "estar"],
        ["Ayer yo ______ ocupado", "estar"],
        ["y no vino ______ .", "没有人"],
        ["Mañana yo ______ en la oficina", "estar"],
        ["… ______ .", "下午，没钟点"],
    ],
}

CLAVE = ["recibo", "reunión", "noche", "vino", "diez", "personas", "camión", "tres", "estuvo", "hay", "llega"]
texto = set(M.fichas(" ".join(C["TEXTO"])))
fugas = [w for w in CLAVE if w in texto]
assert not fugas, f"短文泄听写答案: {fugas}"
TEX = C["TEXTO"]; C["TEXTO"] = ["-"]
M.construir(C, "d1229a")
p = M.SP / "d1229a_data.json"
D = json.loads(p.read_text())
D["texto"] = [{"i": i, "es": s} for i, s in enumerate(TEX)]
p.write_text(json.dumps(D, ensure_ascii=False))
print("ok d1229a data")
