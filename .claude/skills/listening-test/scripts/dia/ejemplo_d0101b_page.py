"""Día 127 晚上（01-01b）页面：在 daily-page-dalia-solo.d1231a 模板上换文字（只用 Dalia，听写整句，测试页最前面有生词复习 8 题、单独交）。
db：resultados/dia-0101b（①②③），resultados/dia-0101b-repaso（生词复习）。"""
import json
from pathlib import Path
import pagina
REPO = Path("/home/user/mydeJ8chaojiBIG/.claude/skills/listening-test/assets")
pagina.BASE = REPO / "daily-page-dalia-solo.d1231a.template.html"

pagina.armar("d0101b",
  titulo="每日练习 · WhatsApp 谈单 · 讲价和付款", eyebrow="Día 127 · 1 ene 2027 · 晚上", h1="¿Cómo quieres pagar? Te doy un descuento.",
  lede='''<b>¡Feliz año, Haoge!</b> 上次中午 <b>16/29</b>、生词复习 <b>6/7</b>：<b>creo que</b> 全对、<b>el envío / el paquete / el cliente / la gorra</b> 都记住了，阴阳性单复数（muchos zapatos）也对了 👍<br>
      对话里还冒出来的：数字写成 150 / 130 → 要写 <b>ciento cincuenta / ciento treinta</b>；dize → <b>diez</b>；si comparas → <b>si compras</b>；tengo descuento → <b>te doy un descuento</b>；trajeta → <b>tarjeta</b>；si → <b>sí</b>；qué quieres pagar → <b>¿cómo quieres pagar?</b><br>
      今晚还是在 <b>WhatsApp 上跟客户谈单</b>，卖裤子和夹克，讲价加付款。练 <b>数字用西语写、cuesta / cuestan、对客户说 tú、te doy un descuento</b>。''',
  regla='''<p style="margin:0;font-size:15px;line-height:1.9">
          数字：<b>diez</b> 10 · <b>doce</b> 12 · <b>cien</b> 100 · <b>ciento</b> treinta 130 · <b>ciento cincuenta</b> 150 · <b>ciento ochenta</b> 180 · <b>doscientos</b> 200 · <b>trescientos</b> 300<br>
          几件：一件 → <b>cuesta</b> · 几件 → <b>cuestan</b> · <b>cada</b> par / <b>cada</b> uno → <b>cuesta</b><br>
          讲价：<b>si compras</b> diez, <b>te doy</b> un descuento · 付款：¿<b>cómo quieres</b> pagar? con <b>tarjeta</b> / con <b>transferencia</b> / <b>en efectivo</b><br>
          cada uno（el pantalón）· cada una（la chaqueta）：跟着名词走
        </p>
        <p style="margin:0;font-size:13.5px;color:var(--ink-soft)">
          拼写：<b>diez</b>（不是 dize）· <b>tarjeta</b>（不是 trajeta）· <b>compras</b>＝你买（comparas 是「比较」）· <b>sí</b> 带重音＝是的，si＝如果。救命句：<b>¿Cómo se dice esto en español?</b>
        </p>''',
  secciones={
    "① 看着字学": ("① 看着字学：6 个", '<b>字和中文都摆出来了。</b>都是③阅读里会碰到的。每个听 2 遍、跟着念出声。'),
    "② 数字": ("② 数字、cuesta / cuestan、讲价付款", None),
    "③ 盲听": ("③ 盲听 6 句（上面过完再来）", None),
    "今日句块": ("今日句块：客户买夹克", '五句连起来：你有夹克吗 → 有，每件一百五 → 有点贵，我要十件 → 你买十件我给你打折 → 你想怎么付。每句跟读 3 遍，然后<b>五句连着说一遍</b>。'),
    "看中文自己写": ("看中文自己写（生词复习）", '8 张，都是最近忘过的词。名词<b>带 el / la / los</b>，数字<b>写成字</b>。别写成 <b>tranferticia、cincuanta、dize、trajeta</b>。<b>写完用语音念一遍。</b>'),
    "生词复习": ("生词复习（8 题）", '凭记忆写西语，名词<b>带 el / la / los</b>，数字<b>写成字</b>。这一节<b>单独交</b>：写完点下面「交生词复习」，跟①②③分开存。'),
    "① 听写": ("① 听写（5 句）", '点 ▶ 听，每题是<b>一句 WhatsApp 消息</b>，<b>整句写下来</b>，数字<b>用西语写</b>（ciento cincuenta，不写 150）。大小写和标点不算分，<b>重音和 ñ 算分</b>。听不清就点「念两遍」。'),
    "② 单词": ("② 单词（6 题）", '中文 → 西语，名词<b>带冠词 el / la</b>。跟聊天里发的是同一组。'),
    "③ 阅读理解": ("③ 阅读理解（4 题）", '一段 WhatsApp 聊天：客户买牛仔裤、讲价、问付款。de mezclilla、es caro、te dejo、en efectivo 上面学过。<b>先点 ▶ 听一遍再读</b>，每题选 a / b。'),
    "④ 填空": ("④ 填空（6 题）", None),
  },
  mmdd="0101b", fecha="2027-01-01",
  tema="WhatsApp con clientes: números en letras (ciento cincuenta / doscientos / diez / doce), cuesta / cuestan, te doy un descuento, ¿cómo quieres pagar?")

SP = pagina.SP
T = json.loads((SP / "d0101b_textos.json").read_text())
D = json.loads((SP / "d0101b_data.json").read_text())
for q in D["dictado"]:
    T[f"t{q['i']}"] = q["resp"]
REPASO = [("转账（名词，带 la）","la transferencia"),("50（写成字）","cincuenta"),("锤子（名词，带 el）","el martillo"),
          ("裤子（名词，复数，带 los）","los pantalones"),("折扣（名词，带 el）","el descuento"),("银行卡（名词，带 la）","la tarjeta"),
          ("12（写成字）","doce"),("10（写成字）","diez")]
D["repaso"] = [{"i":i,"zh":z,"resp":r} for i,(z,r) in enumerate(REPASO)]
(SP / "d0101b_data.json").write_text(json.dumps(D, ensure_ascii=False))
(SP / "d0101b_textos.json").write_text(json.dumps(T, ensure_ascii=False))
t = (SP / "d0101b.template.html").read_text()
PARCHES = [
    ('content="每日西班牙语练习页（WhatsApp 跟客户谈单，数字 cincuenta / ochenta / cien / mil，阴阳性 muchos / muchas，对客户说 tú，creo que）：', 'content="每日西班牙语练习页（WhatsApp 跟客户谈单卖裤子夹克，数字用西语写 ciento cincuenta / doscientos / diez / doce，cuesta / cuestan，te doy un descuento，¿cómo quieres pagar?）：'),
    ('<p class="sub">每组都点，<b>先看名词是阳性还是阴性、是不是复数，再听数字和词尾</b>，听完再翻中文。</p>', '<p class="sub">每组都点，<b>先听数字怎么说，再看东西是一件还是几件（cuesta / cuestan）</b>，听完再翻中文。</p>'),
    ('db.doc("resultados/dia-1231a-repaso").set({ fecha: "2026-12-31",', 'db.doc("resultados/dia-0101b-repaso").set({ fecha: "2027-01-01",'),
]
for a, b in PARCHES:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
assert "1231a" not in t and "2026-12-31" not in t, [l for l in t.splitlines() if "1231a" in l or "2026-12-31" in l]
(SP / "d0101b.template.html").write_text(t)
html = t.replace("__AUDIO__", "{}").replace("__DATA__", json.dumps(D, ensure_ascii=False)).replace("__TEXTOS__", json.dumps(T, ensure_ascii=False))
(SP / "d0101b.html").write_text(html)
print("ok d0101b.html", len(html))
