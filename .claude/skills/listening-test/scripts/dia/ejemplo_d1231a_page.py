"""Día 126 中午（12-31a）页面：在 daily-page-dalia-solo.d1230a 模板上换文字（只用 Dalia，没录音，听写整句）。db doc resultados/dia-1231a。"""
import json
from pathlib import Path
import pagina
REPO = Path("/home/user/mydeJ8chaojiBIG/.claude/skills/listening-test/assets")
pagina.BASE = REPO / "daily-page-dalia-solo.d1230a.template.html"

pagina.armar("d1231a",
  titulo="每日练习 · WhatsApp 谈单 · 数字和阴阳性", eyebrow="Día 126 · 31 dic 2026 · 中午", h1="¿Tienes martillos? Sí, tenemos muchos.",
  lede='''<b>¡Hola, Haoge!</b> 上次中午 <b>20/34</b>（第一天换新场景、新词多）：<b>tenemos / tuve</b> 写对了，<b>estoy / estuve + muy</b>、<b>sí</b> 的重音也对 👍<br>
      对话里还冒出来的：mucho gorras → <b>muchas gorras</b>；la precio → <b>el precio</b>；ochienta → <b>ochenta</b>；ciencuanta → <b>cincuenta</b>；nesiceto → <b>necesito</b>；对客户说「你来我店里」→ <b>¿vienes a mi tienda?</b><br>
      今天中午还是在 <b>WhatsApp 上跟客户谈单</b>，卖锤子、鞋子、衣服。练 <b>数字、阴阳性和单复数、对客户说 tú、creo que</b>。''',
  regla='''<p style="margin:0;font-size:15px;line-height:1.9">
          数字：<b>cincuenta</b> 50 · <b>setenta</b> 70 · <b>ochenta</b> 80 · <b>cien</b> 100 · <b>ciento</b> veinte 120 · <b>mil</b> 1000<br>
          阴阳性：<b>el</b> martillo → <b>muchos</b> martillos · <b>la</b> gorra → <b>muchas</b> gorras · <b>las</b> camisas <b>blancas</b> · <b>el</b> precio<br>
          对客户说「你」：¿<b>tienes</b>? · ¿<b>puedes</b>? · ¿<b>vienes</b> a mi tienda? · ¿<b>necesitas</b> envío?<br>
          「我觉得」：<b>creo que</b> + 句子
        </p>
        <p style="margin:0;font-size:13.5px;color:var(--ink-soft)">
          拼写：<b>creo</b>（c-r-e-o，cero 是「零」）· <b>sí</b> 带重音＝是的，si＝如果 · <b>el envío</b> 的 í 带重音。救命句：<b>¿Cómo se dice esto en español?</b>
        </p>''',
  secciones={
    "① 看着字学": ("① 看着字学：6 个", '<b>字和中文都摆出来了。</b>都是③阅读里会碰到的。每个听 2 遍、跟着念出声。'),
    "② tener 一整套": ("② 数字、阴阳性、对客户说 tú", None),
    "③ 盲听": ("③ 盲听 6 句（上面过完再来）", None),
    "今日句块": ("今日句块：客户问鞋子", '五句连起来：你有黑鞋吗 → 有，我们有很多鞋 → 每双多少钱 → 每双八十比索 → 我觉得价格不错。每句跟读 3 遍，然后<b>五句连着说一遍</b>。'),
    "看中文自己写": ("看中文自己写（生词复习）", '8 张，都是最近忘过的词。<b>el envío</b> 的重音算分，名词<b>带 el / la</b>。别写成 <b>cero、ciencuanta、nesiceto</b>。<b>写完用语音念一遍。</b>'),
    "① 听写": ("① 听写（5 句）", '点 ▶ 听，每题是<b>一句 WhatsApp 消息</b>，<b>整句写下来</b>。重点听<b>数字</b>（cincuenta / ochenta / cien / mil）和 <b>creo que</b>。大小写和标点不算分，<b>重音和 ñ 算分</b>。听不清就点「念两遍」。'),
    "② 单词": ("② 单词（6 题）", '中文 → 西语，名词<b>带冠词 el / la / los</b>。跟聊天里发的是同一组。'),
    "③ 阅读理解": ("③ 阅读理解（4 题）", '一段 WhatsApp 聊天：客户买锤子、讲价。cada uno、si compras、te dejo、perfecto 上面学过。<b>先点 ▶ 听一遍再读</b>，每题选 a / b。'),
    "④ 填空": ("④ 填空（6 题）", None),
  },
  mmdd="1231a", fecha="2026-12-31",
  tema="WhatsApp con clientes: creo que, números (cincuenta / ochenta / cien / mil), género y número (muchos / muchas), formas de tú")

SP = pagina.SP
T = json.loads((SP / "d1231a_textos.json").read_text())
D = json.loads((SP / "d1231a_data.json").read_text())
for q in D["dictado"]:
    T[f"t{q['i']}"] = q["resp"]
(SP / "d1231a_textos.json").write_text(json.dumps(T, ensure_ascii=False))
t = (SP / "d1231a.template.html").read_text()
PARCHES = [
    ('content="每日西班牙语练习页（WhatsApp 跟客户谈单，tener 一整套 tengo / tenemos / tuve / tendré，estar + 形容词，creo，sí）：', 'content="每日西班牙语练习页（WhatsApp 跟客户谈单，数字 cincuenta / ochenta / cien / mil，阴阳性 muchos / muchas，对客户说 tú，creo que）：'),
    ('<p class="sub">每组都点，<b>先看是谁、什么时候，再听 tener / estar 的词尾</b>，听完再翻中文。</p>', '<p class="sub">每组都点，<b>先看名词是阳性还是阴性、是不是复数，再听数字和词尾</b>，听完再翻中文。</p>'),
]
for a, b in PARCHES:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(SP / "d1231a.template.html").write_text(t)
html = t.replace("__AUDIO__", "{}").replace("__DATA__", json.dumps(D, ensure_ascii=False)).replace("__TEXTOS__", json.dumps(T, ensure_ascii=False))
(SP / "d1231a.html").write_text(html)
print("ok d1231a.html", len(html))
