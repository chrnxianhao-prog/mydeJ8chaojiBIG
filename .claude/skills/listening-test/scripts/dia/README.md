# 每日页出题脚本（2026-10-29 起，容器重置后脚本全丢过一次，所以存进仓库）

**用法：整个文件夹拷进 scratchpad 再跑**（脚本按自身所在目录找 whisper 模型、写输出）。

```bash
cp .claude/skills/listening-test/scripts/dia/*.py <scratchpad>/
python3 -m pip install -q "sherpa-onnx<2" numpy lameenc playwright   # 2.0.1 的 Kokoro 坏了
# whisper-small（判官）下到 <scratchpad>/tts/sherpa-onnx-whisper-small/
#   https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2
#   只解出 small-encoder.int8.onnx / small-decoder.int8.onnx / small-tokens.txt
```

| 文件 | 干什么 |
|------|--------|
| `motor_dia.py` | `construir(C, "dMMDD")`：逐条合成、whisper 验过才收，写 `_audio.json` / `_data.json`，带短文泄题检查 |
| `ejemplo_d1103.py` | 当天内容 `C` 的写法范例（TRES 每行第 4 项是 whisper 要听出来的关键词；RAPIDO = 口语快答（中文, 西语, 关键词）） |
| `pagina.py` | `armar(...)`：拿 `assets/daily-page-dalia.template.html` 换当天文字、嵌音频和 Dalia 原文，出 `dMMDD.html` |
| `ejemplo_d1103_page.py` | `armar` 的调用范例 |
| `ejemplo_d1218.py` / `_page.py` | 12-18 的范例：③ 阅读改成 a/b/c 三选一（LECTURA 每行 4 项：题、选项、正确下标、依据），模板已支持 |
| `prueba_pagina.py dMMDD` | 发布前真点一遍：盲听/认词/自写卡/选中可见/全对 20/全错 0 + 听写 MP3 浏览器解码回测 |
| `retoma.py dMMDD g0_0="新句子"` | 只重做个别练习句（句末 cajas 被念糊时用） |
| `refija.py dMMDD llamé` | 听写词 MP3 解码后回测不过时，重挑一条解码后也对的，再跑 `_page.py` |

发完把当天的 `dMMDD.template.html` 覆盖回 `assets/daily-page-dalia.template.html`，下次在它上面改。

## 踩过的坑（2026-11-02）

- **Kokoro 每次合成略有不同**：同一句同一速度，这次 anaquel、下次 anaquil。`toma()` 默认每个速度试两轮。
- **whisper 会拆词也会连词**：pedía → pedí a；me trajo → metrajo。`toma()` 认「连续几个词拼起来正好等于目标」，
  比子串匹配严，不会把 pedía 当成 pedí。
- **ll / y 同音**（拉美）：llamé 偶尔写成 yamé，比较时 ll 当 y。
- **句末名词容易糊**：caja → queja、playo → playa。后面再跟一两个词（…cajas aquí / …playo, por favor）。
- **数字连读**：pedí cien → pedici en。换个不以元音/c 开头粘连的数（treinta）。
- **¿Qué…? 的重音 whisper 不写**（问句也写成 que）：练习句的关键词别放 qué，放后面的词。
- **whisper 把 conté 写成字母 con T**：`fichas()` 把 `con t` 换回 conté。anoté 解码后总被拆成 a noté / anote，换词（revisé）。
- 换了听写词以后**再查一遍短文有没有泄题**（11-10 换成 revisé，短文里正好有 revisé）。
- **句末的 -é 重音 whisper 常丢**（revisé. / terminé. → revise / termine）：句末再跟一个词（…revisé toda. / …terminé, jefe.）。
- **单独念的 -é 词有几个解码后总丢重音**：revisé、firmé、llamé、anoté（refija 全失败）。听写要考 -é 时优先用 conté / terminé / encontré（这几个稳）。
- **whisper 不认识 checar**（墨西哥口语）：chequé / checaré 永远写成 cheque / checare。练习句的关键词去掉重音写，听写别考 checar。haré 永远写成 are（11-26 十二次全错），听写别考 haré。

## 2026-12-18 补记

- `toma()` 加了磁盘缓存（`_toma_cache.pkl`，按 句子+关键词+是否严判）：改一句重跑只合成改动的那句。
- 「看中文自己写」里 `ESTRICTO` 的卡（变位），录音也按严判挑（llamé / llamó 不严判时会挑到 llame / llamo 的录音）。
- 句首动词容易糊（Hice la entrega → y se la entrega）：句首加 Ayer / Hoy / Ya。
- 这天的容器没有 /opt/pw-browsers，playwright 也下不了浏览器：改用 node + jsdom 跑了数量、全对 20 / 全错 0、选中、自写卡严判，没做听写 MP3 浏览器解码回测。

## 2026-12-19 补记

- `ejemplo_d1219.py` / `_page.py`：练不规则词干不带重音。③ 短文本身有 vine/vino/dijo/pude，听写换成短文里没有的（puse/puso/tuve/tuvo/dije/estuve），不然泄题检查过不去。
- 模板开头加了 `<!DOCTYPE html>` 和 `claude:search` meta（发布要求）。
- 发布用 publish_files 时页面文件要放在 /home/user 下，放 /home/claude 会被拒。发完再 declare_capabilities `{"db": {}}`。

## 2026-12-20 补记（Día 119）

- 学生选了**「只用 Dalia 不装」**：这天没装 sherpa-onnx / numpy / lameenc，页面里**没有 Kokoro 录音**，声音全靠电脑上 Edge 的 Dalia。
- `motor_sin_audio.py`：跟 `motor_dia.construir` 一样的 C 和泄题检查，只出 `_data.json`，`_audio.json` 是空的 `{}`。
- `ejemplo_d1220_page.py` 在 `armar` 之后打补丁：藏掉 Kokoro 按钮、没 Dalia 时点 ▶ 提示「用电脑上的 Edge 打开」、④ 改成「在聊天里写给我」。打完补丁的模板存在 `assets/daily-page-dalia-solo.d1220.template.html`，**没有覆盖** `daily-page-dalia.template.html`（下次要是装了库、有录音，还用原模板）。
- `prueba_jsdom.js d1220 [dalia]`：node + jsdom 点一遍（有 / 没有 Dalia 两种）：全对 20 / 全错 0、自写卡严判、④⑤ 答案不在页面上。jsdom 装在 scratchpad：`npm install jsdom@24`，脚本里的路径按 /home/user/dia119 写的。
- 练习区别用 ② 单词的答案（这天把 puerta / llave / pedido 换成 caja / bodega）。

## 2026-12-21 补记（Día 120）

- `ejemplo_d1221.py` / `_page.py`：在 `daily-page-dalia-solo.d1220.template.html` 上换文字（只用 Dalia，没录音）。打完补丁的模板存成 `assets/daily-page-dalia-solo.d1221.template.html`。
- **听写改成 10 个短句、整句写**：`_page.py` 把 TEXTOS 里 `t{i}` 换成句子本身（不套 Digo ___），输入框拉宽。按单词的短文泄题检查不适用，改成只查要考的关键动词。
- 说明文字里别点名 ④⑤ 的答案（这天差点在 ⑤ 说明和听写说明里写出 tuve / llamará）；`prueba_jsdom.js` 加了「交卷前 ④⑤ 答案泄漏」一行，路径改成 /home/user/dia120。

## 2026-12-27 补记（Día 122）

- `ejemplo_d1227.py` / `_page.py`：在 `daily-page-dalia-solo.d1224.template.html` 上换文字（只用 Dalia），存成 `assets/daily-page-dalia-solo.d1227.template.html`。练时间词 por la / de la、按 ayer / todos los días / mañana 选时态。
- 基于 d1224 模板时 `secciones` 的键要按 d1224 的标题前缀写（如「② 小词别漏」），不是 d1221 的「② 先看是谁」。
- `python3 -I` 会把脚本目录踢出 sys.path，`import motor_sin_audio` 失败：这些是自己写的脚本，直接 `python3` 跑。
- `prueba_jsdom.js` 路径改成 /home/user/dia122，④⑤ 泄漏检查改成当天的 busqué el recibo en / revisaré el correo。

## 2026-12-28 补记（Día 123）

- `ejemplo_d1228.py` / `_page.py`：在 `daily-page-dalia-solo.d1227.template.html` 上换文字（只用 Dalia），存成 `assets/daily-page-dalia-solo.d1228.template.html`。练时间小词整块记（de la / por la）、gu、estar ocupado、nadie。
- 基于 d1227 模板时 `secciones` 的键按 d1227 的标题前缀写（「② 先看时间词」）。TRES 一组可以放 4 句，模板照样渲染。
- ③ 短文（聊天里先发的）本身有 llegué / pagué / nadie / ocupado，听写又要考这些整块：泄题检查只查短文里没有的关键词（CLAVE）。
- `prueba_jsdom.js` 路径改成 /home/user/dia123 再跑。

## 2026-12-29 补记（Día 124 中午）

- 从这天起**一天两份**：中午 `dMMDDa`（db `resultados/dia-MMDDa`），晚上 `dMMDDb`（`dia-MMDDb`）。`pagina.armar(mmdd="1229a")` 的正则本来就收字母，直接用。
- `ejemplo_d1229a.py` / `_page.py`：在 `daily-page-dalia-solo.d1228.template.html` 上换文字（只用 Dalia），存成 `assets/daily-page-dalia-solo.d1229a.template.html`。练 estar 一整套（estoy / está / estuve / estaré）、带钟点 de la、nadie、personas。
- 基于 d1228 模板时 `secciones` 的键按 d1228 的标题前缀写（「② 时间小词」）。
- 这个容器里仓库 clone 是 depth 1 的 study 分支，旧的 commit 看不到，不影响推送。
