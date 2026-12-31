"""加「生词复习（7 题）」到测试页最前面：单独一个交卷按钮，成绩存 resultados/dia-1231a-repaso，不动已交的 dia-1231a。"""
import json
from pathlib import Path
SP = Path(__file__).parent
REPASO = [("发货、运费（名词，带 el）","el envío"),("转账（名词，带 la）","la transferencia"),("一包、一箱（名词，带 el）","el paquete"),
          ("50","cincuenta"),("客户（名词，带 el）","el cliente"),("帽子（名词，带 la）","la gorra"),("我觉得（两个词）","creo que")]
D = json.loads((SP/"d1231a_data.json").read_text())
D["repaso"] = [{"i":i,"zh":z,"resp":r} for i,(z,r) in enumerate(REPASO)]
(SP/"d1231a_data.json").write_text(json.dumps(D, ensure_ascii=False))
t = (SP/"d1231a.template.html").read_text()
A = '''    <section>
      <h2>① 听写（5 句）</h2>'''
B = '''    <section>
      <h2>生词复习（7 题）</h2>
      <p class="sub">凭记忆写西语，名词<b>带 el / la</b>。这一节<b>单独交</b>：写完点下面「交生词复习」，不影响已经交过的①②③。</p>
      <div id="repaso"></div>
      <p><button type="button" class="primario" id="entregar-repaso">交生词复习</button> <span id="guardado-repaso" class="sub"></span></p>
      <p class="fb oculto" id="marcador-repaso"></p>
    </section>

''' + A
assert t.count(A)==1; t = t.replace(A,B)
A2 = '''  // ── ② 单词 ──'''
B2 = '''  // ── 生词复习（单独交卷）──
  const hostRe = document.getElementById("repaso");
  (D.repaso || []).forEach(function (q, n) {
    const el = document.createElement("div");
    el.className = "q";
    el.innerHTML =
      '<div class="fila"><span class="n">' + (n + 1) + '.</span>' +
        '<span class="cue"></span></div>' +
      '<div class="fila"><input type="text" autocomplete="off" autocapitalize="off" ' +
        'spellcheck="false" placeholder="带冠词"></div>' +
      '<p class="fb oculto"></p>';
    el.querySelector(".cue").textContent = q.zh;
    hostRe.appendChild(el);
  });
  document.getElementById("entregar-repaso").addEventListener("click", async function () {
    const det = []; let bien = 0;
    D.repaso.forEach(function (q, n) {
      const el = hostRe.children[n], fb = el.querySelector(".fb");
      const dado = limpiar(el.querySelector("input").value), esperado = limpiar(q.resp);
      const exacto = dado === esperado;
      const casi = !exacto && dado.length > 0 && sinTilde(dado) === sinTilde(esperado);
      const ok = exacto || casi;
      if (ok) bien++;
      el.dataset.mark = ok ? "ok" : "mal"; fb.dataset.mark = ok ? "ok" : "mal";
      fb.classList.remove("oculto");
      fb.textContent = exacto ? "✓ " + q.resp : casi ? "✓ 只差重音 → " + q.resp : "✗ " + q.resp + (dado ? "　（你写的：" + dado + "）" : "");
      det.push({ n: n + 1, resp: q.resp, dado: dado, exacto: exacto, casi: casi });
    });
    const m = document.getElementById("marcador-repaso");
    m.classList.remove("oculto"); m.textContent = "生词复习 " + bien + " / " + D.repaso.length;
    const g = document.getElementById("guardado-repaso");
    if (!db) { g.textContent = "成绩存不了，截图发我"; return; }
    try {
      await db.doc("resultados/dia-1231a-repaso").set({ fecha: "2026-12-31", repaso: bien, repasoTotal: D.repaso.length, detalle: det, updatedAt: new Date().toISOString() });
      g.textContent = "成绩已回传";
    } catch (e) { g.textContent = "成绩没存上，截图发我"; }
  });

''' + A2
assert t.count(A2)==1; t = t.replace(A2,B2)
# db 变量在下面才声明（let db）——生词复习的按钮在点击时才读 db，那时已赋值；但 let 的暂时性死区只在声明前「执行」时出错，点击时没问题
(SP/"d1231a.template.html").write_text(t)
T = json.loads((SP/"d1231a_textos.json").read_text())
html = t.replace("__AUDIO__","{}").replace("__DATA__",json.dumps(D,ensure_ascii=False)).replace("__TEXTOS__",json.dumps(T,ensure_ascii=False))
(SP/"d1231a.html").write_text(html); print("ok", len(html))
