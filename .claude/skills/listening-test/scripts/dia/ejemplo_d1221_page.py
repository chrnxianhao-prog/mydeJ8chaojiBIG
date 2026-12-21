"""Día 120（12-21）页面：在 daily-page-dalia-solo.d1220 模板上换文字（只用 Dalia，没录音）。
听写改成整句：Dalia 直接念句子（不套 Digo ___, otra vez），输入框拉宽。"""
import json
from pathlib import Path
import pagina
REPO = Path("/home/claude/mydej8chaojibig/.claude/skills/listening-test/assets")
pagina.BASE = REPO / "daily-page-dalia-solo.d1220.template.html"

pagina.armar("d1221",
  titulo="每日练习 · 我还是他", eyebrow="Día 120 · 21 dic 2026", h1="Yo vine, él vino",
  lede='''<b>¡Hola, Haoge!</b> 昨天 poder / poner <b>没再放反</b>，听写 10/10、阅读 4/4 👍 角色对话里 llegué、vino、podré（带重音）也说对了。<br>
      还在错的都是一件事：<b>分不清是「我」还是「他」</b>。yo 写成了 veno（应为 vine），他的事写成了 puse（应为 puso）；说别人昨天的事用了现在时（abre → <b>abrió</b>）；「我跟 Max 说了」说成 te dijo con Max（「我跟某人说了」要用 <b>le dije a …</b>）。还有 llegé → <b>llegué</b>、abré → <b>abrí</b>。<br>
      今天就练：<b>先看是谁，再定词尾</b>。yo → -é / -í，él → -ó / -ió，不规则的 vine / vino、puse / puso、dije / dijo 不带重音。''',
  regla='''<p style="margin:0;font-size:15px;line-height:1.9">
          <b>yo</b>（我）：lleg<b>ué</b> · revis<b>é</b> · abr<b>í</b> · <b>vine</b> · <b>puse</b> · <b>dije</b> · <b>tuve</b><br>
          <b>él / Luis</b>（他）：lleg<b>ó</b> · revis<b>ó</b> · abr<b>ió</b> · <b>vino</b> · <b>puso</b> · <b>dijo</b> · <b>tuvo</b><br>
          不规则的 <b>不带重音</b>，也没有 veno 这个词<br>
          跟某人说：<b>le dije a</b> Luis（我说的）· Luis <b>le dijo a</b> Max（他说的）· le dijo <b>al</b> jefe（a + el = al）<br>
          <b>mañana</b> + 他 → 原形 + <b>á</b>：llegar<b>á</b> · llamar<b>á</b> · revisar<b>á</b>
        </p>
        <p style="margin:0;font-size:13.5px;color:var(--ink-soft)">
          llegar 的 yo 要写 lleg<b>u</b>é（不加 u 就念成 llejé）。救命句：<b>¿Cómo se dice esto en español?</b>
        </p>''',
  secciones={
    "① 看着字学": ("① 看着字学：6 个", '<b>字和中文都摆出来了。</b>都是③阅读里会碰到的。每个听 2 遍、跟着念出声。'),
    "② 先看时间词": ("② 先看是谁：yo · él", None),
    "③ 盲听": ("③ 盲听 6 句（上面过完再来）", None),
    "今日句块": ("今日句块：我来晚了，钥匙在哪儿", '五句连起来：我昨天来晚了 → Luis 已经来了 → 我跟 Luis 说了 → 他把钥匙放哪儿了 → 放桌上了。每句跟读 3 遍，然后<b>五句连着说一遍</b>。'),
    "看中文自己写": ("看中文自己写", '8 张，<b>重音算分</b>：vine / vino / puso / dije / dijo 不规则（<b>不带重音</b>），llegué 要 <b>gu + é</b>，abrí 是 <b>-í</b>，llegará 是将来（<b>á 带重音</b>）。<b>写完用语音念一遍。</b>'),
    "① 听写": ("① 听写（10 句）", '点 ▶ 听，每题是<b>一个短句</b>，<b>整句写下来</b>。大小写和标点不算分，<b>重音算分</b>：不规则的过去不带重音，规则过去的 -é / -ó / -í / -ió 和将来的 -á 要带。听不清就点「念两遍」。'),
    "② 单词": ("② 单词（6 题）", '中文 → 西语，名词<b>带冠词</b>。跟聊天里发的是同一组。'),
    "③ 阅读理解": ("③ 阅读理解（4 题）", '我和 Luis 的一天。mi compañero、la bodega、los pedidos、faltaba、la mesa、nuevo 上面学过。<b>先点 ▶ 听一遍再读</b>，每题选 a / b。'),
    "④ 填空": ("④ 填空（5 题，先看是谁）", None),
  },
  mmdd="1221", fecha="2026-12-21",
  tema="yo vs él en pasado (vine/vino, puse/puso, dije/dijo, llegué/llegó, abrí/abrió), le dije a..., futuro él (llegará, llamará), palabras reunión/recibo/correo")

SP = pagina.SP
# 听写整句：Dalia 念句子本身
T = json.loads((SP / "d1221_textos.json").read_text())
D = json.loads((SP / "d1221_data.json").read_text())
for q in D["dictado"]:
    T[f"t{q['i']}"] = q["resp"]
(SP / "d1221_textos.json").write_text(json.dumps(T, ensure_ascii=False))
t = (SP / "d1221.template.html").read_text()
PARCHES = [
    ("""'spellcheck="false" placeholder="听到什么拼什么"></div>'""",
     """'spellcheck="false" placeholder="整句写下来" style="width:100%;text-align:left"></div>'"""),
    ('content="每日西班牙语练习页：', 'content="每日西班牙语练习页（我还是他：yo / él 的过去式）：'),
]
for a, b in PARCHES:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(SP / "d1221.template.html").write_text(t)
html = t.replace("__AUDIO__", "{}").replace("__DATA__", json.dumps(D, ensure_ascii=False)).replace("__TEXTOS__", json.dumps(T, ensure_ascii=False))
(SP / "d1221.html").write_text(html)
print("ok d1221.html", len(html))
