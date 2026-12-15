# -*- coding: utf-8 -*-
"""Schedule I Türkçe yama oluşturucu (Xbox / Game Pass).

Oyunun GÜNCEL dosyalarından okur, Türkçe metinleri (ceviri.tsv) sadece
tablo+id mevcutsa VE İngilizce metin değişmediyse uygular. Yeni/değişen satırlar
İngilizce kalır. Sonuç ../Schedule I_Data altına yazılır; --kur ile oyuna kopyalanır.

Kullanım:
    pip install UnityPy
    python yama_olustur.py            # sadece oluştur
    python yama_olustur.py --kur      # oluştur ve oyuna kopyala
    python yama_olustur.py --oyun "D:\\XboxGames\\Schedule I\\Content"
"""
import argparse, base64, json, os, re, shutil, sys
import UnityPy

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_ROOT = os.path.join(os.path.dirname(HERE), "Schedule I_Data", "StreamingAssets", "aa")
B = "StandaloneWindows64"
EN_BUNDLES = ["localization-string-tables-english(en)_assets_all.bundle",
              "localization-string-tables-english_assets_all.bundle"]
IT_BUNDLES = ["localization-string-tables-italian(it)_assets_all.bundle",
              "localization-string-tables-italiano_assets_all.bundle"]
LOCALES = "localization-locales_assets_all.bundle"


def unesc(s):
    return re.sub(r"\\(\\|n|t)", lambda m: {"\\": "\\", "n": "\n", "t": "\t"}[m.group(1)], s)


def load_tsv():
    tr = {}
    with open(os.path.join(HERE, "ceviri.tsv"), encoding="utf-8") as f:
        next(f)
        for ln in f:
            ln = ln.rstrip("\n")
            if not ln:
                continue
            tb, k, en, t = ln.split("\t")
            tr[(tb, k)] = (unesc(en), unesc(t))
    return tr


def tables(env):
    for o in env.objects:
        if o.type.name == "MonoBehaviour":
            try:
                t = o.read_typetree()
            except Exception:
                continue
            yield o, t


def english_map(aa):
    m = {}
    for b in EN_BUNDLES:
        env = UnityPy.load(os.path.join(aa, B, b))
        for _, t in tables(env):
            if "m_TableData" in t:
                m[t["m_Name"].rsplit("_", 1)[0]] = {str(e["m_Id"]): e["m_Localized"] for e in t["m_TableData"]}
    return m


def build_bundle(src, dst, en, tr, stats):
    env = UnityPy.load(src)
    for o, t in tables(env):
        if "m_TableData" in t:
            tb = t["m_Name"].rsplit("_", 1)[0]
            for e in t["m_TableData"]:
                k = str(e["m_Id"])
                eng = en.get(tb, {}).get(k)
                if eng is None:
                    stats["yeni_anahtar"] += 1          # İngilizce tabloda yok: dokunma
                    continue
                hit = tr.get((tb, k))
                if hit and hit[0] == eng:
                    e["m_Localized"] = hit[1]; stats["turkce"] += 1
                else:
                    e["m_Localized"] = eng              # çevirisi yok/değişmiş: İngilizce
                    stats["ingilizce"] += 1
            o.save_typetree(t)
        elif "m_LocaleName" in t and t["m_Identifier"]["m_Code"] == "it":
            t["m_LocaleName"] = "Türkçe"
            o.save_typetree(t)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "wb") as f:
        f.write(env.file.save(packer="lz4"))


def zero_crc(extra):
    extra = bytearray(extra); n = 0
    for enc, ch in (("utf-16-le", 2), ("utf-8", 1)):
        key = '"m_Crc":'.encode(enc); pos = 0
        while True:
            i = extra.find(key, pos)
            if i < 0:
                break
            j = i + len(key); k = j; digs = ""
            while True:
                c = extra[k:k + ch].decode(enc, errors="ignore")
                if c.isdigit():
                    digs += c; k += ch
                else:
                    break
            if digs and digs != "0":
                extra[j:k] = ("0" + " " * (len(digs) - 1)).encode(enc); n += 1
            pos = k
    return bytes(extra), n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--oyun", default=r"C:\XboxGames\Schedule I\Content")
    ap.add_argument("--kur", action="store_true")
    a = ap.parse_args()
    aa = os.path.join(a.oyun, "Schedule I_Data", "StreamingAssets", "aa")
    cfg = open(os.path.join(a.oyun, "MicrosoftGame.config"), encoding="utf-8").read()
    print("Oyun sürümü:", re.search(r'<Identity[^>]*?Version="([^"]+)"', cfg, re.S).group(1))
    tr = load_tsv(); en = english_map(aa)
    stats = {"turkce": 0, "ingilizce": 0, "yeni_anahtar": 0}
    for b in IT_BUNDLES + [LOCALES]:
        build_bundle(os.path.join(aa, B, b), os.path.join(OUT_ROOT, B, b), en, tr, stats)
    cat = json.load(open(os.path.join(aa, "catalog.json"), encoding="utf-8"))
    extra, n = zero_crc(base64.b64decode(cat["m_ExtraDataString"]))
    cat["m_ExtraDataString"] = base64.b64encode(extra).decode()
    with open(os.path.join(OUT_ROOT, "catalog.json"), "w", encoding="utf-8") as f:
        f.write(json.dumps(cat, ensure_ascii=False, separators=(",", ":")))
    print("Türkçe:", stats["turkce"], "| İngilizce kalan:", stats["ingilizce"], "| CRC sıfırlanan:", n)
    if a.kur:
        data_dir = os.path.dirname(os.path.dirname(OUT_ROOT))   # ...\Schedule I_Data
        shutil.copytree(data_dir, os.path.join(a.oyun, "Schedule I_Data"), dirs_exist_ok=True)
        print("Oyuna kopyalandı.")


if __name__ == "__main__":
    main()
