# Opens Google Alerts with pre-filled queries for Harshil Shah's job search (Canada).
# Sign in to Google, then for each tab: Show options -> Region Canada -> Deliver to RSS feed -> Create Alert.

$queries = @(
  'site:linkedin.com/jobs "full stack" developer Canada',
  'site:linkedin.com/posts hiring "software engineer" Toronto OR Waterloo',
  'site:linkedin.com/jobs React TypeScript Canada',
  '".NET" "full stack" developer Toronto OR remote Canada',
  'site:linkedin.com/posts #hiring React OR C# Canada',
  '"LangChain" OR "generative AI" engineer Canada hiring',
  'site:linkedin.com/jobs senior software engineer Azure Canada',
  '#hiring "full stack" remote Canada'
)

foreach ($q in $queries) {
  $encoded = [uri]::EscapeDataString($q)
  Start-Process "https://www.google.com/alerts?q=$encoded&hl=en"
  Start-Sleep -Milliseconds 800
}

Write-Host "Opened $($queries.Count) Google Alerts tabs. Use RSS delivery and paste feed URLs into profile.json -> alert_feeds."