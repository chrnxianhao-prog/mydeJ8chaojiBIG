"""Día 121（12-24）页面：在 daily-page-dalia-solo.d1221 模板上换文字（只用 Dalia，没录音，听写整句）。"""
import json
from pathlib import Path
import pagina
REPO = Path("/home/claude/mydej8chaojibig/.claude/skills/listening-test/assets")
pagina.BASE = REPO / "daily-page-dalia-solo.d1221.template.html"

pagina.armar("d1224",
  titulo="每日练习 · 小词别漏", eyebrow="Día 121 · 24 dic 2026", h1="El jefe, en la bodega, por la tarde",
  lede='''<b>¡Hola, Haoge!</b> 上次的小作文 <b>7/7 全对</b>，阅读 4/4，<b>yo 和 él 的过去分清了</b> 👍 角色对话里 estuvo、me dijo、no sé、busqué、llegará 都对，correo 和 recibo 也写对了。<br>
      还在丢分的是<b>小词</b>：jefe → <b>el jefe</b>，bodega → <b>en la bodega / a la bodega</b>，por tarde → <b>por la tarde</b>。另外 yo llegé → <b>llegué</b>、yo no revisó → <b>yo no revisé</b>，单词 reunión / recibo / correo，还有 <b>sí / qué</b> 的重音。<br>
      今天就练：<b>名词前带 el / la，说地点带 en la / a la，说时间带 por la</b>；yo 的过去写 <b>-é</b>。''',
  regla='''<p style="margin:0;font-size:15px;line-height:1.9">
          名词前带 <b>el / la</b>：<b>el</b> jefe · <b>el</b> correo · <b>el</b> recibo · <b>la</b> bodega · <b>la</b> reunión · <b>la</b> tarde<br>
          在哪儿 → <b>en la</b> bodega · 到哪儿 → <b>a la</b> bodega · <b>al</b> almacén（a + el = al）<br>
          时间：<b>por la</b> tarde · <b>por la</b> mañana · <b>por la</b> noche（别漏 la）<br>
          yo 的过去 <b>-é</b>：revis<b>é</b> · lleg<b>ué</b>（g → gu）· bus<b>qué</b>（c → qu）<br>
          <b>sí</b>（是的）· <b>¿qué?</b>（问句）带重音；si（如果）· que（连接词）不带
        </p>
        <p style="margin:0;font-size:13.5px;color:var(--ink-soft)">
          不加 u 的 llegé 念成 llejé，不加 qu 的 buscé 念成 busé。救命句：<b>¿Cómo se dice esto en español?</b>
        </p>''',
  secciones={
    "① 看着字学": ("① 看着字学：6 个", '<b>字和中文都摆出来了。</b>都是③阅读和⑤小作文里会碰到的。每个听 2 遍、跟着念出声。'),
    "② 先看是谁": ("② 小词别漏：el / la · en la / a la · por la", None),
    "③ 盲听": ("③ 盲听 6 句（上面过完再来）", None),
    "今日句块": ("今日句块：下午到仓库，找收据", '五句连起来：我下午到的仓库 → 老板在办公室 → 发生什么了 → 我找了收据 → 对，找到了。每句跟读 3 遍，然后<b>五句连着说一遍</b>。'),
    "看中文自己写": ("看中文自己写", '8 张，<b>重音算分</b>：llegué 要 <b>gu + é</b>，busqué 要 <b>qu + é</b>，revisé 的 é、reunión 的 ó、sí 的 í 都要带。名词<b>带 el / la</b>。<b>写完用语音念一遍。</b>'),
    "① 听写": ("① 听写（10 句）", '点 ▶ 听，每题是<b>一个短句</b>，<b>整句写下来，小词别漏</b>（el / la、en la、a la、por la）。大小写和标点不算分，<b>重音算分</b>：yo 的 -é、sí、qué 都要带。听不清就点「念两遍」。'),
    "② 单词": ("② 单词（6 题）", '中文 → 西语，名词<b>带冠词 el / la</b>。跟聊天里发的是同一组。'),
    "③ 阅读理解": ("③ 阅读理解（4 题）", '我在仓库的一个下午。toda la tarde、encontré、me preguntó、pasó 上面学过。<b>先点 ▶ 听一遍再读</b>，每题选 a / b。'),
    "④ 填空": ("④ 填空（6 题，别漏小词）", None),
  },
  mmdd="1224", fecha="2026-12-24",
  tema="palabras pequeñas (el/la, en la, a la/al, por la tarde), yo -é en pasado (llegué, busqué, revisé), palabras reunión/recibo/correo, sí/qué")

SP = pagina.SP
T = json.loads((SP / "d1224_textos.json").read_text())
D = json.loads((SP / "d1224_data.json").read_text())
for q in D["dictado"]:
    T[f"t{q['i']}"] = q["resp"]
(SP / "d1224_textos.json").write_text(json.dumps(T, ensure_ascii=False))
t = (SP / "d1224.template.html").read_text()
PARCHES = [
    ('content="每日西班牙语练习页（我还是他：yo / él 的过去式）：', 'content="每日西班牙语练习页（小词别漏：el / la、en la、por la tarde，yo 的过去 -é）：'),
]
for a, b in PARCHES:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(SP / "d1224.template.html").write_text(t)
html = t.replace("__AUDIO__", "{}").replace("__DATA__", json.dumps(D, ensure_ascii=False)).replace("__TEXTOS__", json.dumps(T, ensure_ascii=False))
(SP / "d1224.html").write_text(html)
print("ok d1224.html", len(html))
