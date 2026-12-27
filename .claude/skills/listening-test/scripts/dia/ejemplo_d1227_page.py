"""Día 122（12-27）页面：在 daily-page-dalia-solo.d1224 模板上换文字（只用 Dalia，没录音，听写整句）。"""
import json
from pathlib import Path
import pagina
REPO = Path("/home/claude/mydej8chaojibig/.claude/skills/listening-test/assets")
pagina.BASE = REPO / "daily-page-dalia-solo.d1224.template.html"

pagina.armar("d1227",
  titulo="每日练习 · 时间词和时态", eyebrow="Día 122 · 27 dic 2026", h1="Ayer, todos los días, mañana",
  lede='''<b>¡Hola, Haoge!</b> 上次角色对话里 <b>llegué a la bodega</b>、<b>estuve en la oficina</b>、<b>recibo</b> 都写对了，小作文 7/8，阅读 4/4 👍<br>
      还在丢分的是<b>时间小词</b>：a la mañana / por tarde → <b>por la mañana / por la tarde</b>，有钟点时 → <b>a las nueve de la mañana</b>。还有：说昨天的事用了将来（checaré → <b>revisé</b>），每天的事用了将来（→ <b>llego</b>），llegare 丢了重音，manana 丢了 ñ。<br>
      今天就练：<b>先看时间词再选时态</b>，说时间<b>没钟点 por la、有钟点 de la</b>。''',
  regla='''<p style="margin:0;font-size:15px;line-height:1.9">
          <b>todos los días</b> → 现在：yo lleg<b>o</b><br>
          <b>ayer</b> → 过去：yo lleg<b>ué</b>（g → gu）· pa<b>gué</b> · bus<b>qué</b>（c → qu）· revis<b>é</b><br>
          <b>mañana</b> → 将来：llegar<b>é</b> · revisar<b>é</b> · Luis abrir<b>á</b>（原形 + é / á，都带重音）<br>
          没钟点：<b>por la</b> mañana · <b>por la</b> tarde · <b>por la</b> noche<br>
          有钟点：a las tres <b>de la</b> tarde · a las ocho <b>de la</b> mañana
        </p>
        <p style="margin:0;font-size:13.5px;color:var(--ink-soft)">
          mañana 的 <b>ñ</b> 别丢（manana 念成「马那那」）；recibo 用 <b>c</b>。救命句：<b>¿Cómo se dice esto en español?</b>
        </p>''',
  secciones={
    "① 看着字学": ("① 看着字学：6 个", '<b>字和中文都摆出来了。</b>都是③阅读里会碰到的。每个听 2 遍、跟着念出声。'),
    "② 小词别漏": ("② 先看时间词，再选时态", None),
    "③ 盲听": ("③ 盲听 6 句（上面过完再来）", None),
    "今日句块": ("今日句块：每天、昨天、明天几点到", '五句连起来：我每天上午到 → 昨天下午三点到的 → 明天早点到 → 你几点来 → 我下午来。每句跟读 3 遍，然后<b>五句连着说一遍</b>。'),
    "看中文自己写": ("看中文自己写", '8 张，<b>重音算分</b>：llegué 要 <b>gu + é</b>，pagué 要 <b>gu + é</b>，llegaré、revisé 的 é 都要带，mañana 的 <b>ñ</b> 要写。名词<b>带 el / la</b>。<b>写完用语音念一遍。</b>'),
    "① 听写": ("① 听写（10 句）", '点 ▶ 听，每题是<b>一个短句</b>，<b>整句写下来</b>。先听时间词（ayer / todos los días / mañana）再听动词。大小写和标点不算分，<b>重音和 ñ 算分</b>。听不清就点「念两遍」。'),
    "② 单词": ("② 单词（6 题）", '中文 → 西语，名词<b>带冠词 el / la</b>。跟聊天里发的是同一组。'),
    "③ 阅读理解": ("③ 阅读理解（4 题）", '我的每天、昨天和明天。porque、tuve una reunión、abrió、vendrá 上面学过。<b>先点 ▶ 听一遍再读</b>，每题选 a / b。'),
    "④ 填空": ("④ 填空（6 题，先看时间词）", None),
  },
  mmdd="1227", fecha="2026-12-27",
  tema="tiempo con por la / de la, presente / pasado / futuro según todos los días / ayer / mañana, acentos -é y futuro, gu/qu, ñ, recibo")

SP = pagina.SP
T = json.loads((SP / "d1227_textos.json").read_text())
D = json.loads((SP / "d1227_data.json").read_text())
for q in D["dictado"]:
    T[f"t{q['i']}"] = q["resp"]
(SP / "d1227_textos.json").write_text(json.dumps(T, ensure_ascii=False))
t = (SP / "d1227.template.html").read_text()
PARCHES = [
    ('content="每日西班牙语练习页（小词别漏：el / la、en la、por la tarde，yo 的过去 -é）：', 'content="每日西班牙语练习页（时间词 por la / de la，按 ayer、todos los días、mañana 选时态）：'),
]
for a, b in PARCHES:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(SP / "d1227.template.html").write_text(t)
html = t.replace("__AUDIO__", "{}").replace("__DATA__", json.dumps(D, ensure_ascii=False)).replace("__TEXTOS__", json.dumps(T, ensure_ascii=False))
(SP / "d1227.html").write_text(html)
print("ok d1227.html", len(html))
