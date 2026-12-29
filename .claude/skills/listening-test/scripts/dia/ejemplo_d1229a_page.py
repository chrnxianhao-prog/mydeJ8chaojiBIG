"""Día 124 中午（12-29a）页面：在 daily-page-dalia-solo.d1228 模板上换文字（只用 Dalia，没录音，听写整句）。db doc resultados/dia-1229a。"""
import json
from pathlib import Path
import pagina
REPO = Path("/home/claude/mydej8chaojibig/.claude/skills/listening-test/assets")
pagina.BASE = REPO / "daily-page-dalia-solo.d1228.template.html"

pagina.armar("d1229a",
  titulo="每日练习 · estar 一整套", eyebrow="Día 124 · 29 dic 2026 · 中午", h1="¿Dónde estás? Estoy en la bodega.",
  lede='''<b>¡Hola, Haoge!</b> 上次 <b>23/34</b>（再上次 19）：单词 6/6，<b>de la / por la 写的时候基本都带上了</b>，no llegó nadie 也会用了 👍<br>
      还在丢分的是 <b>estar 这一套</b>：está 漏了重音写成 esta；「明天在 / 明天忙」用了 estoy → 该用 <b>estaré</b>；说话时还会冒出 a las nueve por mañana → <b>a las nueve de la mañana</b>。拼写：naidie → <b>nadie</b>，presonas → <b>personas</b>。<br>
      今天中午就练 <b>estar 一整套</b>：先看时间词，再选 estoy / está / estuve / estaré。''',
  regla='''<p style="margin:0;font-size:15px;line-height:1.9">
          hoy / ahora：yo <b>estoy</b> · él <b>está</b>（á 带重音，不带就成了「这个」esta）<br>
          ayer：yo <b>estuve</b> · él <b>estuvo</b><br>
          mañana：yo <b>estaré</b>（é 带重音）· 不忙：mañana <b>no estaré</b> ocupado<br>
          有钟点：a las nueve <b>de la</b> mañana · a las seis <b>de la</b> tarde<br>
          没钟点：<b>por la</b> mañana · <b>por la</b> tarde · <b>por la</b> noche
        </p>
        <p style="margin:0;font-size:13.5px;color:var(--ink-soft)">
          拼写：<b>nadie</b>（n-a-d-i-e）· <b>personas</b>（per 在前）。el recibo · en la oficina · a la bodega 小词别漏。救命句：<b>¿Cómo se dice esto en español?</b>
        </p>''',
  secciones={
    "① 看着字学": ("① 看着字学：6 个", '<b>字和中文都摆出来了。</b>都是③阅读里会碰到的。每个听 2 遍、跟着念出声。'),
    "② 时间小词": ("② estar 一整套、de la / por la、nadie", None),
    "③ 盲听": ("③ 盲听 6 句（上面过完再来）", None),
    "今日句块": ("今日句块：你在哪儿？", '五句连起来：你在哪儿 → 我在仓库 → 那 Luis 呢 → Luis 在办公室 → 我明天早上七点在这儿。每句跟读 3 遍，然后<b>五句连着说一遍</b>。'),
    "看中文自己写": ("看中文自己写", '8 张，<b>重音算分</b>：<b>está、estaré</b> 的重音要带。拼写看好 <b>nadie、personas</b>。小词整块写：<b>de la tarde、por la tarde</b>。<b>写完用语音念一遍。</b>'),
    "① 听写": ("① 听写（10 句）", '点 ▶ 听，每题是<b>一个短句</b>，<b>整句写下来</b>。重点听 <b>estar 的词尾</b>和<b>小词</b>：de la / por la、el、en la、a la。大小写和标点不算分，<b>重音和 ñ 算分</b>。听不清就点「念两遍」。'),
    "② 单词": ("② 单词（6 题）", '中文 → 西语，名词<b>带冠词 el / la</b>。跟聊天里发的是同一组。'),
    "③ 阅读理解": ("③ 阅读理解（4 题）", '今天、昨天、明天都在哪儿。desde las ocho、aquí、toda la tarde、salgo 上面学过。<b>先点 ▶ 听一遍再读</b>，每题选 a / b。'),
    "④ 填空": ("④ 填空（6 题）", None),
  },
  mmdd="1229a", fecha="2026-12-29",
  tema="estar completo (estoy / está / estuve / estaré), de la con hora, por la sin hora, nadie, personas")

SP = pagina.SP
T = json.loads((SP / "d1229a_textos.json").read_text())
D = json.loads((SP / "d1229a_data.json").read_text())
for q in D["dictado"]:
    T[f"t{q['i']}"] = q["resp"]
(SP / "d1229a_textos.json").write_text(json.dumps(T, ensure_ascii=False))
t = (SP / "d1229a.template.html").read_text()
PARCHES = [
    ('content="每日西班牙语练习页（时间小词 de la / por la 整块记，gu，estar ocupado，nadie）：', 'content="每日西班牙语练习页（estar 一整套 estoy / está / estuve / estaré，带钟点的 de la，nadie）：'),
    ('<p class="sub">每组都点，<b>注意小词和词尾</b>，听完再翻中文。</p>', '<p class="sub">每组都点，<b>先看时间词，再听 estar 的词尾</b>，听完再翻中文。</p>'),
]
for a, b in PARCHES:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(SP / "d1229a.template.html").write_text(t)
html = t.replace("__AUDIO__", "{}").replace("__DATA__", json.dumps(D, ensure_ascii=False)).replace("__TEXTOS__", json.dumps(T, ensure_ascii=False))
(SP / "d1229a.html").write_text(html)
print("ok d1229a.html", len(html))
