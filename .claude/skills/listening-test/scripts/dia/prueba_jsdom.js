const fs = require("fs"); const { JSDOM, VirtualConsole } = require("jsdom");
const N = process.argv[2], conDalia = process.argv[3] === "dalia";
const html = fs.readFileSync(`/home/user/dia120/${N}.html`, "utf8");
const D = JSON.parse(fs.readFileSync(`/home/user/dia120/${N}_data.json`, "utf8"));
const errs = []; const vc = new VirtualConsole(); vc.on("jsdomError", e => errs.push(String(e.message || e)));
const dichos = [];
const dom = new JSDOM(html, { runScripts: "dangerously", pretendToBeVisual: true, virtualConsole: vc, url: "https://example.org/",
  beforeParse(w) {
    w.SpeechSynthesisUtterance = function (t) { this.text = t; };
    w.speechSynthesis = { getVoices: () => conDalia ? [{ name: "Microsoft Dalia Online (Natural) - Spanish (Mexico)", lang: "es-MX" }] : [],
      speak: u => dichos.push(u.text), cancel: () => {} };
    w.HTMLElement.prototype.scrollIntoView = function () {}; w.scrollTo = () => {};
    w.Audio = function () { throw new Error("Audio() llamado: no debería haber clips"); };
  } });
const w = dom.window, d = w.document;
setTimeout(() => {
  const q = s => d.querySelector(s), qa = s => [...d.querySelectorAll(s)];
  console.log("h2:", qa("h2").map(h => h.textContent).join(" | "));
  console.log("voz:", q("#voz-estado").textContent, "| kokoro hidden:", q('#voces [data-voz="kokoro"]').hidden);
  const b0 = qa("button.play")[0]; b0.click();
  console.log("primer play:", b0.dataset.key, "→ dicho:", dichos.slice(-1)[0] || "(nada)", "| estado:", q("#voz-estado").textContent.slice(0, 40));
  const tp = qa("#test button.play")[0]; if (tp) { tp.click(); console.log("听写 play:", tp.dataset.key, "→", dichos.slice(-1)[0]); }
  console.log("grupos:", qa("#tres .card").length, "| ciegas:", qa("#ciegas .card").length, "| rapido:", qa("#rapido .card").length, "| viejas:", qa("#viejas .card").length, "| previo:", qa("#previo .card").length);
  const set = (el, v) => { el.value = v; el.dispatchEvent(new w.Event("input", { bubbles: true })); };
  D.viejas.forEach((v, i) => { const c = qa("#viejas .card")[i]; set(c.querySelector("input"), v.es); c.querySelector('[data-a="chk"]').click();
    const ok = c.querySelector(".fb").textContent; const sin = v.es.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    set(c.querySelector("input"), sin); c.querySelector('[data-a="chk"]').click();
    console.log("  自写", v.es, ok.slice(0, 2), "| 去重音", sin, "→", c.querySelector(".fb").textContent.slice(0, 30)); });
  const llenar = ok => {
    D.dictado.forEach((x, n) => set(qa("#test .q")[n].querySelector("input"), ok ? x.resp : "zzz"));
    D.palabras.forEach((x, n) => set(qa("#palabras .q")[n].querySelector("input"), ok ? x.resp : "zzz"));
    D.lectura.forEach((x, n) => { const bs = qa("#lectura .q")[n].querySelectorAll(".opts button"); const v = ok ? x.resp : (x.resp + 1) % x.ops.length;
      [...bs].find(b => Number(b.dataset.v) === v).click(); });
    q("#entregar").click(); return q("#marcador h3") && q("#marcador h3").textContent; };
  console.log("lectura botones:", qa("#lectura .q")[0].querySelectorAll(".opts button").length, qa("#lectura .q")[0].textContent.slice(0, 80));
  console.log("交卷前 ④⑤ 答案泄漏:", ["tuve","llamará","dije a Max","dije a Luis que faltaba","llegará a las diez"].filter(x => q("#prueba").textContent.includes(x)));
  console.log("全对 →", llenar(true)); console.log("全错 →", llenar(false));
  console.log("④:", qa("#habla li").map(l => l.textContent).join(" / "));
  console.log("⑤:", qa("#es-lineas > *").length, "行 |", q("#es-titulo").textContent);
  console.log("答案泄漏检查 ④⑤:", ["tuve","llamará","revisará","salió"].filter(x => q("#prueba").textContent.includes(x)));
  console.log("JS 报错:", errs.length ? errs : "无"); process.exit(0);
}, 500);
