# Tűzijáték filtr-animáció

Szilveszter a Kilátódombról: tűzijáték SVG kréta-por szűrővel és animációval.

## Fájlok

- `index.html` – a jelenet oldala, beágyazott SVG-vel
- `tuzijatek_a_ton_v6.svg` – a tűzijáték SVG, benne a `kretapor_finem7` szűrővel
- `kreta_por_szuro_v17.svg` – a kréta-por szűrő forrása, `kretapor_finem8` azonosítóval
- `szuro_index.json` – szűrőindex: fájlok, szűrőnevek, animációs paraméterek

## Szűrőindex

A `szuro_index.json` a tűzijáték szűrőjének adatait gyűjti egy helyre:

- forrás SVG: `tuzijatek_a_ton_v6.svg`, szűrő: `kretapor_finem7`
- a szűrő forrásfájlja: `kreta_por_szuro_v17.svg`, szűrő: `kretapor_finem8`
- animációk: `baseFrequency` 4.5s (0.62;0.92;0.62), `baseFrequency` 6.2s (0.40;0.66;0.40), `scale` 3.6s (2.4;4.6;2.4)

## Megjegyzés

A két szűrőazonosító eltér (`kretapor_finem7` a v5 SVG-ben, `kretapor_finem8` a szűrőfájlban). A `szuro_csere_v6.py` a v5 szűrőblokkját a v17 szűrőjére cseréli, és így készül a v6 SVG.
