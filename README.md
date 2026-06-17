# ylilauta-spammer

Automaattinen Ylilauta-postausbotti, joka julkaisee satunnaisen tekstin ja kuvan määritellylle laudalle käyttäen Playwrightia ja Chromiumia

## Ominaisuudet

* Valitsee satunnaisen tekstin `kopiopastat/`-kansiosta
* Valitsee satunnaisen kuvan `kuvat/`-kansiosta
* Käyttää selaimesta Netscape-formaatissa tallennettuja evästeitä (`cookies.txt`)
* Luo uuden langan automaattisesti
* Tallentaa virhetilanteissa kuvakaappauksen

## Vaatimukset

* Python 3.10+
* Playwright
* Ylilauta-käyttäjä postaamista varten
* Evästeet Ylilaudalta

Asenna nämä käyttääksesi skriptiä:

```bash
pip install playwright
playwright install chromium
```

## Projektirakenne

```text
ylilauta-spammer/
├── ylis.py
├── cookies.txt
├── kopiopastat/
│   ├── esimerkki1.txt
│   ├── esimerkki2.txt
└── kuvat/
    ├── kuva1.jpg
    ├── kuva2.png
```

## Asetukset

Tarvittaessa muokkaa skriptin alussa olevia asetuksia:

```python
TEXT_FOLDER = "kopiopastat"
IMAGE_DIR = "kuvat"
BOARD = "satunnainen"
POST_EVERY_HOURS = 1
```
 `TEXT_FOLDER`       Kansio, josta tekstit valitaan       
 `IMAGE_DIR`         Kansio, josta kuvat valitaan         
 `BOARD`             Kohdelauta (laudan id, ei nimi. Satunnainen > Sekasauna jne.                           
 `POST_EVERY_HOURS`  Keskimääräinen postausväli tunneissa 

## Evästeiden hankinta

Skripti käyttää Netscape-formaatin `cookies.txt`-tiedostoa.

Helpoin ja varmin tapa luoda tiedosto:

1. Kirjaudu millä tahansa selaimella Ylilaudalle
2. Käytä selainlaajennusta nimeltään "Get cookies.txt LOCALLY"
3. Tallenna evästeet projektin juureen nimellä:

```text
cookies.txt
```

## Käyttö

Käynnistä ohjelma:

```bash
python ylis.py
```
tai
```bash
python3 ylis.py
```

Ohjelma:
1. Valitsee satunnaisen tekstin
2. Valitsee satunnaisen kuvan
3. Avaa Chromium-selaimen
4. Luo uuden langan
5. Julkaisee sisällön
6. Odottaa seuraavaan julkaisuun

## Virheenkäsittely

Jos postaus epäonnistuu:

* Virhe printataan konsoliin.
* Screenshot tallennetaan tiedostoon:

```text
virhe_<timestamp>.png
```

## Huomioitavaa

* Sivuston käyttöliittymän muutokset voivat rikkoa automaation
* Evästeiden vanhentuessa ne täytyy päivittää samalla tavalla kuin alunperin ladattaessa
* Varmista, että käyttö on kohdesivuston sääntöjen mukaista

## Lisenssi

Käytä omalla vastuulla ja sivuston sääntöjen mukaisesti
