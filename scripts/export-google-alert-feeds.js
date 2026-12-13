// Run in Chrome DevTools Console on https://www.google.com/alerts (My alerts list, signed in).
(() => {
  const feeds = [
    ...new Set(
      [...document.querySelectorAll('a[href*="/alerts/feeds/"]')].map((a) =>
        a.href.split("#")[0]
      )
    ),
  ];
  console.log(feeds.length, "feed(s):\n", feeds.join("\n"));
  if (typeof copy === "function") copy(JSON.stringify(feeds, null, 2));
  return feeds;
})();