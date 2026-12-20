import pagina
pagina.armar("d1220",
  titulo="每日练习 · 看时间词选时态", eyebrow="Día 119 · 20 dic 2026", h1="Ayer, cada día, mañana",
  lede='''<b>¡Hola, Haoge!</b> 今天一步一步重新过了一遍：<b>现在时、过去时、将来时都做对了</b>，venir、decir、estar 也全对 👍<br>
      还容易忘的三处：<b>-er / -ir 动词的 él 过去要 -ió</b>（comió，不是 comó）；<b>poder 和 poner 的将来</b>容易放反（podré / pondré）；<b>将来时结尾的重音</b>（podré，不是 podre）。<br>
      今天就练这一件事：<b>先看时间词再选时态</b>。cada día → 现在，ayer → 过去，mañana → 将来。''',
  regla='''<p style="margin:0;font-size:15px;line-height:1.9">
          <b>cada día / hoy</b> → 现在：revis<b>o</b> · revis<b>a</b><br>
          <b>ayer / ya</b> → 过去：revis<b>é</b> · revis<b>ó</b>（-ar）· com<b>í</b> · com<b>ió</b> · sal<b>ió</b>（-er / -ir）<br>
          <b>mañana</b> → 将来：原形 + <b>é / á</b>：revisar<b>é</b> · revisar<b>á</b><br>
          不规则过去<b>不带重音</b>：vine / vino · dije / dijo · estuve / estuvo · pude / pudo · puse / puso<br>
          poder <b>没 n</b>：pude · podré　|　poner <b>有 n</b>：puse · pon<b>d</b>ré
        </p>
        <p style="margin:0;font-size:13.5px;color:var(--ink-soft)">
          看括号里的原形：poner 有 n，它的将来 po<b>n</b>dré 也有 n。救命句：<b>¿Cómo se dice esto en español?</b>
        </p>''',
  secciones={
    "① 看着字学": ("① 看着字学：6 个", '<b>字和中文都摆出来了。</b>都是③阅读里会碰到的。每个听 2 遍、跟着念出声。'),
    "② 不规则": ("② 先看时间词：现在 · 过去 · 将来", None),
    "③ 盲听": ("③ 盲听 6 句（上面过完再来）", None),
    "今日句块": ("今日句块：今天不行，明天可以", '五句连起来：今天我不行 → 昨天也没能 → 明天可以 → 你把箱子放哪儿了 → 放卡车上了。每句跟读 3 遍，然后<b>五句连着说一遍</b>。'),
    "看中文自己写": ("看中文自己写", '8 张，<b>重音算分</b>：dije / dijo / pudo / estuvo 是不规则的（<b>不带重音</b>），comió / abrió 要 <b>-ió</b>，podré / pondré 是将来（<b>é 带重音</b>，有没有 n 看原形）。<b>写完用语音念一遍。</b>'),
    "① 听写": ("① 听写（10 题）", '点 ▶ 听，每个词都在 <b>Digo ___, otra vez.</b> 里，<b>只写中间那个词</b>。前 6 个是规则过去（<b>要写重音</b>：-é / -ó / -í / -ió），dije、estuvo、pude 不规则（<b>不带重音</b>），最后一个是将来（<b>é 带重音</b>）。'),
    "② 单词": ("② 单词（6 题）", '中文 → 西语，名词<b>带冠词</b>。跟聊天里发的是同一组。'),
    "③ 阅读理解": ("③ 阅读理解（4 题）", 'Luis 的一天。a las ocho、la bodega、faltaba、encontrarla、llamará、el proveedor 上面学过。<b>先点 ▶ 听一遍再读</b>，每题选 a / b。'),
    "④ 口语表述": ("④ 填空（4 题，先看时间词）", None),
  },
  mmdd="1220", fecha="2026-12-20", tema="elegir tiempo por la palabra de tiempo (cada día/ayer/mañana), él -ó vs -ió, venir/decir/estar sin tilde, poder vs poner en pasado y futuro")

# 12-20 学生选了「只用 Dalia 不装」：页面里没有 Kokoro 录音，去掉 Kokoro 按钮，没 Dalia 时明说要用 Edge
NOTA = "请在电脑上用 Edge 打开这一页才有声音（今天只用 Dalia，没做录音，手机上没有声音）"
PARCHES = [
    ("Dalia 是 Edge 浏览器「大声朗读」的墨西哥女声，电脑上用 Edge 打开才有；没有时自动用 Kokoro。",
     "今天<b>只用 Dalia</b>（Edge 浏览器「大声朗读」的墨西哥女声）：请在<b>电脑上用 Edge</b> 打开这一页，手机上没有声音。"),
    ('<button type="button" data-voz="kokoro" aria-pressed="true">Kokoro（备用）</button>',
     '<button type="button" data-voz="kokoro" aria-pressed="false" hidden>Kokoro（备用）</button>'),
    ('"这台设备上没找到 Dalia，先用 Kokoro（电脑上用 Edge 打开这一页就有）"', '"这台设备上没找到 Dalia。" + "' + NOTA + '"'),
    ('if (pref !== "kokoro") modo = "dalia";', 'modo = "dalia";'),
    ("  function play(key, button) {\n",
     "  function play(key, button) {\n    if (!CLIPS[key] && !(dalia && sintesis)) {\n      vozEstado.textContent = \"没有声音：" + NOTA + "\";\n      vozEstado.scrollIntoView({ block: \"center\", behavior: \"smooth\" });\n      return;\n    }\n"),
    ('<span class="aqui">→ 在聊天里说给我听</span>', '<span class="aqui">→ 在聊天里写给我（按编号）</span>'),
]
for nombre in ("d1220.template.html", "d1220.html"):
    p = pagina.SP / nombre
    t = p.read_text()
    for a, b in PARCHES:
        assert t.count(a) == 1, (nombre, a)
        t = t.replace(a, b)
    p.write_text(t)
print("parches ok")
