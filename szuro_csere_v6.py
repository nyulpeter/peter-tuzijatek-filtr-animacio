import re

SRC = "tuzijatek_a_ton_v5.svg"
NEW = "kreta_por_szuro_v17.svg"
OUT = "tuzijatek_a_ton_v6.svg"

def main():
    src = open(SRC, encoding="utf-8").read()
    new = open(NEW, encoding="utf-8").read()

    print("v5 hossz:", len(src), "filter zarok:", src.count("</filter>"))
    print("v17 hossz:", len(new), "filter zarok:", new.count("</filter>"))
    print("v5 url(# hivatkozasok:", src.count("url(#"))

    m_old = re.search(r'<filter\b[^>]*id="kretapor_finem7"[^>]*>.*?</filter>', src, re.S)
    if m_old is None:
        print("HIBA: a regi kretapor_finem7 filter blokk nem talalhato")
        return
    if src.count("</filter>") != 1:
        print("FIGYELEM: a v5-ben nem egy filter van, a csere bizonytalan")
        return

    m_new = re.search(r'<filter\b[^>]*>.*?</filter>', new, re.S)
    if m_new is None:
        print("HIBA: a v17-ben nincs filter blokk")
        return
    if new.count("</filter>") != 1:
        print("FIGYELEM: a v17-ben nem egy filter van")
        return

    blokk = m_new.group(0)
    print("v17 filter id reszlet:", blokk[:120])
    blokk = blokk.replace('id="kretapor_finem8"', 'id="kretapor_finem7"')
    if 'kretapor_finem7' not in blokk:
        print("HIBA: az id atallitas nem sikerult")
        return

    print("regi blokk hossz:", len(m_old.group(0)), "uj blokk hossz:", len(blokk))
    print("regi blokk eleje:", m_old.group(0)[:160])

    out = src[:m_old.start()] + blokk + src[m_old.end():]
    print("uj hossz:", len(out), "filter zarok:", out.count("</filter>"), "finem7 darab:", out.count("kretapor_finem7"))
    open(OUT, "w", encoding="utf-8").write(out)
    print("Mentve:", OUT)

main()
