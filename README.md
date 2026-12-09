# Meme Generator

Spletna aplikacija za generiranje meme-ov: naložiš sliko, vpišeš zgornji in spodnji tekst, aplikacija pa sliko vrne s tekstom v meme formatu.

## Tehnologije

- **Python 3.12**
- **Flask**: spletni okvir (obrazec in obdelava virov)
- **Pillow**: obdelava slik (risanje teksta)
- **Docker**: zagon aplikacije v kontejnerju

## Potek obdelave

1. **Prejem:** uporabnik preko HTML obrazca pošlje sliko in tekst (`POST /generate`)
2. **Obdelava:** Pillow odpre sliko, prelomi text v vrstice in nariše z belo barvo in črno obrobo.
3. **Vrnitev:** slika se shrani v pomnilnik kot .png in pošlje nazaj brskalniku.

## Zagon z Dockerjem

```bash
git clone https://github.com/LukasZid/meme-generator-naloga.git
cd meme-generator-naloga
docker build -t meme-generator .
docker run -p 5000:5000 meme-generator
```

## Pisava

Anton (STL Open Font License), Google Fonts.
