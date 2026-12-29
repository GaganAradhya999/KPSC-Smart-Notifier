# 📢 KPSC Smart Notifier


**Never miss a KPSC recruitment notification again.**

KPSC Smart Notifier watches the official
[KPSC notifications page](https://kpsc.kar.nic.in/notification.html), detects
new recruitment PDFs, downloads them, extracts the key details, and alerts you
instantly on **email and WhatsApp**. A local SQLite database makes sure every
notification is alerted exactly once.

Built because checking a government website every day — and still missing a
deadline — is a problem software should solve.

## ✨ Features

- 🔎 **Automatic monitoring** — checks the KPSC notifications page every 5 minutes
- 📄 **PDF download** — every new notification PDF is saved locally
- 🧠 **AI extraction** — a local LLM (Ollama, Llama 3.2) pulls post name,
  department, vacancies, qualification, age limit, salary, dates, fee and
  selection process into structured JSON; a regex parser is included as a
  no-LLM fallback
- 🗄️ **Deduplication** — SQLite stores every seen notification, so you are
  never alerted twice for the same post
- 📧 **Email alerts** — formatted HTML email via Gmail SMTP
- 💬 **WhatsApp alerts** — instant message via the WhatsApp Cloud API
- 🔁 **Retry-safe** — a notification is only marked as seen after at least one
  alert succeeds, so a failed send is retried on the next check
- 🌱 **Seed mode** — mark all existing notifications as seen on first run,
  without alerting yourself about old posts

## 🏗️ How it works

```mermaid
flowchart LR
    A[monitor.py<br/>every 5 min] --> B[scraper.py<br/>fetch notifications page]
    B --> C{New PDF?}
    C -- already in SQLite --> B
    C -- new --> D[pdf_downloader.py]
    D --> E[pdf_reader.py + ai_extractor.py<br/>structured details]
    C -- new --> F[mailer.py<br/>email alert]
    C -- new --> G[whatsapp.py<br/>WhatsApp alert]
    F --> H[(SQLite<br/>notifications.db)]
    G --> H
```

## 🚀 Getting started

### 1. Clone and install

```bash
git clone https://github.com/GaganAradhya999/KPSC-Smart-Notifier.git
cd KPSC-Smart-Notifier
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure secrets

Copy `.env.example` to `.env` and fill in your own values. **Never commit
`.env`** — it is already in `.gitignore`.

| Variable | What it is |
|---|---|
| `EMAIL` | Gmail address that sends (and receives) the alerts |
| `EMAIL_PASSWORD` | Gmail **App Password** (not your account password) |
| `WHATSAPP_ACCESS_TOKEN` | WhatsApp Cloud API access token |
| `PHONE_NUMBER_ID` | WhatsApp Cloud API phone number ID |
| `RECIPIENT` | Your WhatsApp number in international format, digits only |

### 3. Seed existing notifications (first run only)

```bash
python scraper.py --seed
```

This records everything currently on the page without sending alerts, so you
only hear about genuinely new posts.

### 4. Run

```bash
python app.py          # monitor continuously, checking every 5 minutes
python scraper.py      # or run a single check
```

### Optional: AI extraction

Install [Ollama](https://ollama.com), pull the model, and the extractor will
turn notification PDFs into structured JSON:

```bash
ollama pull llama3.2:3b
python test_ai.py      # try extraction on a downloaded PDF
python test_parser.py  # regex-parser fallback, no LLM needed
```

## 📁 Project structure

```text
app.py               # entry point — starts the monitor
monitor.py           # 5-minute check loop
scraper.py           # fetch page, find new PDFs, alert (--seed supported)
config.py            # environment / .env configuration
database.py          # SQLite storage + deduplication
pdf_downloader.py    # download notification PDFs
pdf_reader.py        # extract text from PDFs (PyMuPDF)
ai_extractor.py      # local-LLM structured extraction (Ollama)
ai_parser.py         # PDF detail extraction helpers
parser.py            # regex-based KPSCParser fallback
mailer.py            # email alerts (Gmail SMTP)
whatsapp.py          # WhatsApp alerts (Cloud API)
tests/               # unit tests (parser + database)
page.html            # saved sample of the notifications page, for offline testing
```

## 🧪 Tests

```bash
python -m unittest discover -s tests -v
```

## 🗺️ Roadmap

- [ ] 24×7 cloud deployment (Railway / VPS) with health checks
- [ ] Include extracted details (vacancies, last date, fee) inside the alert itself
- [ ] Deadline reminders a few days before applications close
- [ ] Support more sources — KEA, SSC, UPSC, Karnataka job boards
- [ ] Per-user subscriptions so friends can get alerts for their categories

## ⚠️ Disclaimer

Unofficial personal project. Not affiliated with the Karnataka Public Service
Commission. Always verify details on the
[official KPSC website](https://kpsc.kar.nic.in) before applying.

## 👤 Author

**Gagan Aradhya** — [GitHub](https://github.com/GaganAradhya999) ·
[LinkedIn](https://www.linkedin.com/in/gaganaradhya9009)
