import os
import shutil
import sqlite3

hist = os.path.join(
    os.environ["LOCALAPPDATA"], "Google", "Chrome", "User Data", "Default", "History"
)
tmp = os.path.join(os.environ["TEMP"], "chrome-hist-copy.db")
if not os.path.exists(hist):
    print("NO_HISTORY")
    raise SystemExit(1)

shutil.copy2(hist, tmp)
con = sqlite3.connect(f"file:{tmp}?mode=ro", uri=True)
cur = con.execute(
    """
    SELECT url FROM urls
    WHERE url LIKE '%google.com/alerts%'
    ORDER BY last_visit_time DESC
    LIMIT 50
    """
)
urls = [r[0] for r in cur.fetchall()]
con.close()

# Also scan open-tab URLs from Session (if present)
session_dir = os.path.join(
    os.environ["LOCALAPPDATA"], "Google", "Chrome", "User Data", "Default", "Sessions"
)

print("HISTORY_COUNT", len(urls))
for u in urls:
    print(u)

if os.path.isdir(session_dir):
    print("SESSION_DIR", session_dir)
    for name in sorted(os.listdir(session_dir))[-3:]:
        print("SESSION_FILE", name)