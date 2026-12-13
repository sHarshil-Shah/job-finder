# Google Alerts for Harshil Shah

Google Alerts must be created while signed into **harshil.cse@gmail.com** (or the Google account you want). The agent only ingests **RSS feed** URLs (`https://www.google.com/alerts/feeds/...`).

## One-time setup per alert

If **RSS feed** is missing: you are in the **gear** dialog (Delivery time / Digest / email). That is email-only. Uncheck **Delivery time** and **Digest**, click **SAVE**, then use **Show options** or the **pencil** on a single alert.

1. Open [Google Alerts](https://www.google.com/alerts).
2. Click the **gear** next to My alerts. Uncheck **Delivery time** and **Digest** → **SAVE**.
3. Paste a query from the table below.
4. Click **Show options**.
5. **How often:** As-it-happens.
6. **Sources:** Automatic.
7. **Language:** English.
8. **Region:** Canada.
9. **How many:** All results.
10. **Deliver to:** **RSS feed** (not email).
11. **Create Alert**.
12. Click the **RSS** icon next to the alert → copy the feed URL.
13. Paste each URL into `profile.json` → `alert_feeds` (max 10).

Or run from the repo root (opens each pre-filled query in your browser):

```powershell
.\scripts\open-google-alerts.ps1
```

Sign in once, then for each tab: **Show options** → Region **Canada** → **Deliver to: RSS feed** → **Create Alert** → copy RSS URL into `profile.json`.

## Recommended queries (8 alerts)

| # | Query |
|---|--------|
| 1 | `site:linkedin.com/jobs "full stack" developer Canada` |
| 2 | `site:linkedin.com/posts hiring "software engineer" Toronto OR Waterloo` |
| 3 | `site:linkedin.com/jobs React TypeScript Canada` |
| 4 | `".NET" "full stack" developer Toronto OR remote Canada` |
| 5 | `site:linkedin.com/posts #hiring React OR C# Canada` |
| 6 | `"LangChain" OR "generative AI" engineer Canada hiring` |
| 7 | `site:linkedin.com/jobs senior software engineer Azure Canada` |
| 8 | `#hiring "full stack" remote Canada` |

## Example `alert_feeds` in profile.json

After you create alerts, `alert_feeds` should look like:

```json
"alert_feeds": [
  "https://www.google.com/alerts/feeds/12345678901234567890/12345678901234567890",
  "https://www.google.com/alerts/feeds/..."
]
```

Commit only real feed URLs you own—do not commit placeholder IDs.