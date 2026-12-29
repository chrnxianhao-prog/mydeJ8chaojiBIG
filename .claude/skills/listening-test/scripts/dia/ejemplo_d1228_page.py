"""Día 123（12-28）页面：在 daily-page-dalia-solo.d1227 模板上换文字（只用 Dalia，没录音，听写整句）。"""
import json
from pathlib import Path
import pagina
REPO = Path("/home/claude/mydej8chaojibig/.claude/skills/listening-test/assets")
pagina.BASE = REPO / "daily-page-dalia-solo.d1227.template.html"

pagina.armar("d1228",
  titulo="每日练习 · 时间小词整块记", eyebrow="Día 123 · 28 dic 2026", h1="¿Estás ocupado? No llegó nadie.",
  lede='''<b>¡Hola, Haoge!</b> 上次<b>时态按时间词全选对了</b>：llego、llegué、chequé、llegaré、tendré，重音也都带上了，单词 6/6、阅读 4/4 👍<br>
      还在丢分的是<b>小词</b>：a las nueve por mañana → <b>a las nueve de la mañana</b>，por tarde → <b>por la tarde</b>；pagé / llegé 丢了 <b>u</b>。还有「明天很忙」说成 mañana es ocupado → <b>estaré ocupado</b>，「没人来」说成 no persona llegamos → <b>no llegó nadie</b>。<br>
      今天把时间小词<b>当一整块</b>记，再练 <b>estar ocupado</b> 和 <b>nadie</b>。''',
  regla='''<p style="margin:0;font-size:15px;line-height:1.9">
          有钟点：a las ocho <b>de la</b> mañana · a las tres <b>de la</b> tarde（整块记，la 别漏）<br>
          没钟点：<b>por la</b> mañana · <b>por la</b> tarde · <b>por la</b> noche<br>
          ayer 的 yo：lle<b>gué</b> · pa<b>gué</b> · entre<b>gué</b>（g 后面加 <b>u</b>，不然念成「赫」）<br>
          忙：<b>estoy</b> ocupado · Luis <b>estuvo</b> ocupado · mañana <b>estaré</b> ocupado（不用 es）<br>
          没人：<b>no</b> llegó <b>nadie</b> · <b>no</b> hay <b>nadie</b>（nadie 放前面就不要 no：Nadie vino.）
        </p>
        <p style="margin:0;font-size:13.5px;color:var(--ink-soft)">
          el recibo · en la oficina · a la bodega：<b>冠词和 en / a 都算句子的一部分</b>。救命句：<b>¿Cómo se dice esto en español?</b>
        </p>''',
  secciones={
    "① 看着字学": ("① 看着字学：6 个", '<b>字和中文都摆出来了。</b>都是③阅读里会碰到的。每个听 2 遍、跟着念出声。'),
    "② 先看时间词": ("② 时间小词、gu、estar ocupado、nadie", None),
    "③ 盲听": ("③ 盲听 6 句（上面过完再来）", None),
    "今日句块": ("今日句块：忙不忙、有没有人来", '五句连起来：你忙吗 → 我上午忙 → 下午三点有空 → 有人来了吗 → 一个人都没来。每句跟读 3 遍，然后<b>五句连着说一遍</b>。'),
    "看中文自己写": ("看中文自己写", '8 张，<b>重音算分</b>：llegué、pagué 要 <b>gu + é</b>，estaré 的 é 要带。小词整块写：<b>el recibo、en la oficina、por la tarde、de la mañana</b>。<b>写完用语音念一遍。</b>'),
    "① 听写": ("① 听写（10 句）", '点 ▶ 听，每题是<b>一个短句</b>，<b>整句写下来</b>。重点听<b>小词</b>：de la / por la、el、en la、a la。大小写和标点不算分，<b>重音和 ñ 算分</b>。听不清就点「念两遍」。'),
    "② 单词": ("② 单词（6 题）", '中文 → 西语，名词<b>带冠词 el / la</b>。跟聊天里发的是同一组。'),
    "③ 阅读理解": ("③ 阅读理解（4 题）", '仓库里的昨天和明天。nadie、hasta las diez、estuvo ocupado、toda la tarde、pero 上面学过。<b>先点 ▶ 听一遍再读</b>，每题选 a / b。'),
    "④ 填空": ("④ 填空（6 题）", None),
  },
  mmdd="1228", fecha="2026-12-28",
  tema="de la / por la como bloque, gu en llegué / pagué, estar ocupado, no llegó nadie, el recibo / en la oficina")

SP = pagina.SP
T = json.loads((SP / "d1228_textos.json").read_text())
D = json.loads((SP / "d1228_data.json").read_text())
for q in D["dictado"]:
    T[f"t{q['i']}"] = q["resp"]
(SP / "d1228_textos.json").write_text(json.dumps(T, ensure_ascii=False))
t = (SP / "d1228.template.html").read_text()
PARCHES = [
    ('content="每日西班牙语练习页（时间词 por la / de la，按 ayer、todos los días、mañana 选时态）：', 'content="每日西班牙语练习页（时间小词 de la / por la 整块记，gu，estar ocupado，nadie）：'),
    ('<p class="sub">每组三句都点，<b>注意词尾</b>，听完再翻中文。</p>', '<p class="sub">每组都点，<b>注意小词和词尾</b>，听完再翻中文。</p>'),
]
for a, b in PARCHES:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(SP / "d1228.template.html").write_text(t)
html = t.replace("__AUDIO__", "{}").replace("__DATA__", json.dumps(D, ensure_ascii=False)).replace("__TEXTOS__", json.dumps(T, ensure_ascii=False))
(SP / "d1228.html").write_text(html)
print("ok d1228.html", len(html))
