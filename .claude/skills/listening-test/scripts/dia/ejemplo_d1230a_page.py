"""Día 125 中午（12-30a）页面：在 daily-page-dalia-solo.d1229a 模板上换文字（只用 Dalia，没录音，听写整句）。db doc resultados/dia-1230a。
第一份 WhatsApp 谈单场景（工具 / 百货 / 服装），不再用仓库 / Luis。"""
import json
from pathlib import Path
import pagina
REPO = Path("/home/claude/mydej8chaojibig/.claude/skills/listening-test/assets")
pagina.BASE = REPO / "daily-page-dalia-solo.d1229a.template.html"

pagina.armar("d1230a",
  titulo="每日练习 · WhatsApp 谈单 · tener", eyebrow="Día 125 · 30 dic 2026 · 中午", h1="Hola, ¿tienes camisas? Sí, tenemos.",
  lede='''<b>¡Hola, Haoge!</b> 上次中午 <b>32/34</b>（再上次 23）：estar 一整套全对、重音全带，<b>personas</b> 也终于拼对了 👍<br>
      对话里还冒出来的：ayer mucho ocupado → <b>ayer estuve muy ocupado</b>（estar 别漏，形容词前用 muy）；no seguro → <b>no estoy seguro</b>；tenen / tienemos → <b>tuve / tenemos</b>；cero → <b>creo</b>；si → <b>sí</b>；mili → <b>mil</b>。<br>
      从今天起换场景：<b>在 WhatsApp 上跟客户谈单</b>，卖工具、百货、衣服。今天中午练 <b>tener 一整套</b>和 <b>estar + 形容词</b>。''',
  regla='''<p style="margin:0;font-size:15px;line-height:1.9">
          tener 现在：yo <b>tengo</b> · tú <b>tienes</b> · él / el cliente <b>tiene</b> · nosotros <b>tenemos</b>（不是 tienemos）<br>
          tener 过去（ayer）：yo <b>tuve</b>（不是 tenen）· 将来：yo <b>tendré</b>（é 带重音）<br>
          estar + 形容词：hoy <b>estoy</b> muy ocupado · ayer <b>estuve</b> muy ocupado · no <b>estoy</b> seguro · <b>está</b> disponible<br>
          形容词前说「很」用 <b>muy</b>，不用 mucho
        </p>
        <p style="margin:0;font-size:13.5px;color:var(--ink-soft)">
          拼写：<b>creo</b>（c-r-e-o，cero 是「零」）· <b>sí</b> 带重音＝是的，si＝如果 · <b>mil</b> · <b>el cliente</b>。救命句：<b>¿Cómo se dice esto en español?</b>
        </p>''',
  secciones={
    "① 看着字学": ("① 看着字学：6 个", '<b>字和中文都摆出来了。</b>都是③阅读里会碰到的。每个听 2 遍、跟着念出声。'),
    "② estar 一整套": ("② tener 一整套、estar + 形容词、creo / sí", None),
    "③ 盲听": ("③ 盲听 6 句（上面过完再来）", None),
    "今日句块": ("今日句块：客户问衬衫", '五句连起来：你有黑衬衫吗 → 有，三个尺码 → 每件多少钱 → 一百五十比索 → 我觉得价格不错。每句跟读 3 遍，然后<b>五句连着说一遍</b>。'),
    "看中文自己写": ("看中文自己写", '8 张，<b>重音算分</b>：<b>tendré、sí</b> 的重音要带。别写成 <b>tienemos、tenen、cero</b>。<b>写完用语音念一遍。</b>'),
    "① 听写": ("① 听写（10 句）", '点 ▶ 听，每题是<b>一句 WhatsApp 消息</b>，<b>整句写下来</b>。重点听 <b>tener 的词尾</b>（tienes / tenemos / tuve / tendré / tiene）和 <b>estar + 形容词</b>。大小写和标点不算分，<b>重音和 ñ 算分</b>。听不清就点「念两遍」。'),
    "② 单词": ("② 单词（6 题）", '中文 → 西语，名词<b>带冠词 el / la</b>。跟聊天里发的是同一组。'),
    "③ 阅读理解": ("③ 阅读理解（4 题）", '一段 WhatsApp 聊天：客户问衬衫。de algodón、cada una、te dejo、no vi、solo 上面学过。<b>先点 ▶ 听一遍再读</b>，每题选 a / b。'),
    "④ 填空": ("④ 填空（6 题）", None),
  },
  mmdd="1230a", fecha="2026-12-30",
  tema="WhatsApp con clientes: tener completo (tengo / tienes / tiene / tenemos / tuve / tendré), estar + adjetivo, creo, sí")

SP = pagina.SP
T = json.loads((SP / "d1230a_textos.json").read_text())
D = json.loads((SP / "d1230a_data.json").read_text())
for q in D["dictado"]:
    T[f"t{q['i']}"] = q["resp"]
(SP / "d1230a_textos.json").write_text(json.dumps(T, ensure_ascii=False))
t = (SP / "d1230a.template.html").read_text()
PARCHES = [
    ('content="每日西班牙语练习页（estar 一整套 estoy / está / estuve / estaré，带钟点的 de la，nadie）：', 'content="每日西班牙语练习页（WhatsApp 跟客户谈单，tener 一整套 tengo / tenemos / tuve / tendré，estar + 形容词，creo，sí）：'),
    ('<p class="sub">每组都点，<b>先看时间词，再听 estar 的词尾</b>，听完再翻中文。</p>', '<p class="sub">每组都点，<b>先看是谁、什么时候，再听 tener / estar 的词尾</b>，听完再翻中文。</p>'),
]
for a, b in PARCHES:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(SP / "d1230a.template.html").write_text(t)
html = t.replace("__AUDIO__", "{}").replace("__DATA__", json.dumps(D, ensure_ascii=False)).replace("__TEXTOS__", json.dumps(T, ensure_ascii=False))
(SP / "d1230a.html").write_text(html)
print("ok d1230a.html", len(html))
