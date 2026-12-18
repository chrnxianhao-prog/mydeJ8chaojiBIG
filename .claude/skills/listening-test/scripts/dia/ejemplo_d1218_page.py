import pagina
from pathlib import Path
pagina.armar("d1218",
  titulo="每日练习 · yo -é / él -ó", eyebrow="Día 117 · 18 dic 2026", h1="Yo revisé, él revisó",
  lede='''<b>¡Hola, Haoge!</b> 昨天 ellos 的过去<b>全对了</b>（llegaron、trajeron、regresaron）👍 la devolución 也写对了。<br>
      剩下一个坑：<b>主语是 yo，你写了 él 的结尾</b> —— revisó（应为 revisé）、llamó（应为 llamé）；还有 un camión 是一辆，要用 trajo。<br>
      今天就练这一件事：<b>先看主语，再写结尾</b>。yo → <b>-é</b>，él → <b>-ó</b>；不规则的 yo / él 成对记：hice / hizo、traje / trajo、tuve / tuvo、puse / puso、vine / vino。''',
  regla='''<p style="margin:0;font-size:15px;line-height:1.9">
          <b>先看主语</b>：yo → revis<b>é</b> · llam<b>é</b> · mand<b>é</b>　|　él / Luis / el chofer / un camión → revis<b>ó</b> · llam<b>ó</b> · lleg<b>ó</b><br>
          <b>不规则成对</b>（都<b>不带重音</b>）：hice / hizo · traje / trajo · tuve / tuvo · puse / puso · vine / vino<br>
          重音换位置 = 换了人：llam<b>é</b>（我）≠ llam<b>ó</b>（他）
        </p>
        <p style="margin:0;font-size:13.5px;color:var(--ink-soft)">
          un camión、el cliente、Luis 都是<b>一个人 / 一样东西 = él</b>，别看成 ellos。救命句：<b>¿Cómo se dice esto en español?</b>
        </p>''',
  secciones={
    "① 看着字学": ("① 看着字学：7 个", '<b>字和中文都摆出来了。</b>都是③阅读里会碰到的，有几个昨天学过。每个听 2 遍、跟着念出声。'),
    "② él": ("② 先看主语：yo -é · él -ó", None),
    "③ 盲听": ("③ 盲听 6 句（上面过完再来）", None),
    "今日句块": ("今日句块：查货、打电话、退货", '五句连起来：货查过了 → 司机到了 → 打电话没人接 → 箱子放坡道上了 → 退货谁办的。每句跟读 3 遍，然后<b>五句连着说一遍</b>。'),
    "看中文自己写": ("看中文自己写", '8 张都是过去式，<b>yo 和 él 成对出现</b>，<b>重音算分</b>。先看括号里是 yo 还是 él，再写。<b>写完用语音念一遍。</b>'),
    "① 听写": ("① 听写（10 题）", '点 ▶ 听，每个词都在 <b>Digo ___, otra vez.</b> 里，<b>只写中间那个词，重音要写上</b>。两个一对：先 yo 后 él。前 4 个是规则的（<b>-é / -ó</b>），后 6 个是不规则的（<b>不带重音</b>）。'),
    "② 单词": ("② 单词（6 题）", '中文 → 西语，名词<b>带冠词</b>。跟聊天里发的是同一组。'),
    "③ 阅读理解": ("③ 阅读理解（4 题）", 'Faltaban dos cajas。llegué、se equivocó、llevó、regresó 上面学过。<b>先点 ▶ 听一遍再读</b>，每题选 a / b / c。看清楚<b>是谁做的</b>：llegué / puse 是 yo，llevó / regresó 是 él。'),
  },
  mmdd="1218", fecha="2026-12-18", tema="pretérito yo -é vs él -ó + hice/hizo traje/trajo tuve/tuvo puse/puso vine/vino")
