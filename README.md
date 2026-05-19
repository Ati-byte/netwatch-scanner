# NetWatch Scanner

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![CI](https://img.shields.io/badge/CI-GitHub%20Actions-black)

Modern gorunumlu, multi-threaded TCP network scanner. IP/CIDR/aralik hedeflerini tarar, belirlenen port araligindaki acik portlari listeler ve istege bagli banner grabbing yapar.

> Yalnizca sahip oldugunuz veya tarama izniniz olan aglarda kullanin.

## Ozellikler

- Tek IP, CIDR ve IP araligi destegi
- Tek port, port listesi ve port araligi tarama
- Multi-threading ile hizli TCP connect scan
- Acik port, servis adi ve banner bilgisi listeleme
- Renkli ve tablo tabanli terminal ciktisi
- JSON ve CSV sonuc disari aktarma
- Argparse tabanli CLI
- Windows ve Linux uyumlu
- Moduler, okunabilir Python kod yapisi
- Hata yonetimi
- GitHub Actions CI ve test kapsami

## Kurulum

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Paket olarak kurmak isterseniz:

```bash
pip install .
network-scanner --version
```

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Kullanim

```bash
python -m network_scanner --targets 192.168.1.10 --ports 22,80,443
```

Paket kurulumundan sonra ayni komut su sekilde de calisir:

```bash
network-scanner --targets 192.168.1.10 --ports 22,80,443
```

Alternatif komut adi:

```bash
netwatch-scanner --targets 192.168.1.10 --ports 22,80,443
```

CIDR tarama:

```bash
python -m network_scanner -t 192.168.1.0/24 -p 1-1024 -w 200
```

IP araligi ve banner grabbing:

```bash
python -m network_scanner -t 10.0.0.1-10.0.0.50 -p 20-1000 --banner --timeout 0.7
```

Birden fazla hedef ve port ifadesi:

```bash
python -m network_scanner -t 192.168.1.5,192.168.1.10 -p 22,80,443,8000-8100
```

JSON veya CSV rapor almak:

```bash
network-scanner -t 127.0.0.1 -p 22,80,443 --format json --output results.json
network-scanner -t 127.0.0.1 -p 22,80,443 --format csv --output results.csv
```

## CLI Parametreleri

| Parametre | Aciklama |
| --- | --- |
| `-t`, `--targets` | Zorunlu. IP, CIDR, IP araligi veya virgulle ayrilmis hedefler |
| `-p`, `--ports` | Port, port listesi veya port araligi. Varsayilan: `1-1024` |
| `-w`, `--workers` | Thread sayisi. Varsayilan: `100` |
| `--timeout` | Socket timeout suresi. Varsayilan: `1.0` saniye |
| `-b`, `--banner` | Banner grabbing'i etkinlestirir |
| `-f`, `--format` | Cikti formati: `table`, `json`, `csv`. Varsayilan: `table` |
| `-o`, `--output` | JSON/CSV sonuc dosyasi |
| `--no-color` | Renkli terminal ciktisini kapatir |
| `--version` | Surum bilgisini gosterir |

## Linux Optimizasyon Notlari

- Buyuk aglarda `--timeout` degerini dusurmek taramayi hizlandirabilir.
- Cok genis hedef/port kombinasyonlarinda `-w` degerini sistem kapasitesine gore artirin.
- Bu arac TCP connect scan kullandigi icin root yetkisi gerektirmez.
- Linux'ta cok yuksek eszamanli baglanti sayilari icin dosya tanitici limitini kontrol edebilirsiniz:

```bash
ulimit -n
```

## Test

Projede standart `unittest` testleri bulunur; ek test bagimliligi gerekmez.

```bash
python -m pip install -e ".[dev]"
python -m ruff check .
python -m unittest discover -v
python -m compileall network_scanner tests
```

## Proje Yapisi

```text
network_scanner/
  cli.py          # Argparse CLI
  scanner.py      # Threaded TCP scan ve banner grabbing
  targets.py      # IP/CIDR/aralik ayrisitirma
  ports.py        # Port/list/aralik ayrisitirma
  output.py       # Rich terminal ciktisi
  exporters.py    # JSON/CSV sonuc disari aktarma
  exceptions.py   # Ozel hata siniflari
```

## Yol Haritasi

- Servis bazli daha derin protokol problari
- Opsiyonel progress summary ve scan metrics
- Docker image ve release workflow

## Lisans

MIT License. Detaylar icin [LICENSE](LICENSE) dosyasina bakin.
