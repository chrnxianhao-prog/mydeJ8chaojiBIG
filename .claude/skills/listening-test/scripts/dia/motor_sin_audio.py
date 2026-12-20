"""Día 119（12-20）起：学生选了「只用 Dalia 不装」—— 不合成 Kokoro 录音，只出 data json，声音全靠 Edge 的 Dalia。
和 motor_dia.construir 同样的 C、同样的泄题检查、同样的 data 结构，_audio.json 是空的 {}。"""
import json, re
from pathlib import Path
SP = Path(__file__).parent

def fichas(s):
    return re.findall(r"[a-záéíóúñü]+", s.lower())

def pista(w):
    return " ".join(x if len(x) <= 2 else x[0] + "_" * (len(x) - 1) for x in w.split())

def construir(C, nombre):
    palabras_texto = set(fichas(" ".join(C["TEXTO"])))
    sueltas = [x for w in C["DICTADO"] for x in fichas(w) if x not in ("la", "el", "que", "los", "las")]
    fugas = [w for w in sueltas + ([] if C.get("PALABRAS_EN_TEXTO_OK") else [p[1].split()[-1] for p in C["PALABRAS"]]) if w in palabras_texto]
    assert not fugas, f"短文泄答案: {fugas}"
    data = {
        "tres": [{"g": g, "verbo": v, "filas": [{"k": k, "es": es, "zh": zh, "regla": r} for k, (es, zh, r, _) in enumerate(f)]}
                 for g, (v, f) in enumerate(C["TRES"])],
        "ciegas": [{"k": k, "es": es, "zh": zh} for k, (es, zh, _) in enumerate(C["CIEGAS"])],
        "bloques": [{"g": "b0", "verbo": "跟读 3 遍 · 今天对同事说一句", "filas": [{"k": k, "es": es, "zh": zh, "regla": "仓库里用"} for k, (es, zh, _) in enumerate(C["BLOQUES"])]}],
        "rapido": [{"k": k, "zh": zh, "es": es} for k, (zh, es, _) in enumerate(C.get("RAPIDO", []))],
        "viejas": [{"i": i, "es": e, "zh": z, "pista": pista(e), "ej": j, "ejzh": jz, "estricto": e in C["ESTRICTO"]} for i, (e, z, j, jz) in enumerate(C["VIEJAS"])],
        "previo": [{"i": i, "es": e, "zh": z, "gancho": g} for i, (e, z, g) in enumerate(C["PREVIO"])],
        "dictado": [{"i": i, "resp": w, "tilde": True} for i, w in enumerate(C["DICTADO"])],
        "palabras": [{"i": i, "zh": z + "　提示 " + pista(e), "resp": e, "ej": j} for i, (z, e, j) in enumerate(C["PALABRAS"])],
        "texto": [{"i": i, "es": s} for i, s in enumerate(C["TEXTO"])],
        "lectura": [({"i": i, "t": x[0], "ops": x[1], "resp": x[2], "por": x[3]} if len(x) == 4 else {"i": i, "t": x[0], "v": x[1], "por": x[2]}) for i, x in enumerate(C["LECTURA"])],
        "habla": C["HABLA"], "escrito": C["ESCRITO"],
    }
    (SP / f"{nombre}_audio.json").write_text("{}")
    (SP / f"{nombre}_data.json").write_text(json.dumps(data, ensure_ascii=False))
    print("ok data", nombre, "（无录音，只用 Dalia）　短文无泄答案")
