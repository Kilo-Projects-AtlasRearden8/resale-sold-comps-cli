Problem: eBay and Amazon resellers need to price inventory using recently sold comparable items, but guessing prices or searching sold listings manually each time is slow and error-prone; for example, a seller listing a used iPhone 13 has no quick local record of what similar units actually sold for last week.
Who: eBay and Amazon third-party resellers who flip used electronics, media, and collectibles.
Today: They open eBay/Amazon in a browser, filter to sold listings, copy prices into spreadsheets or notes by hand, repeat for every SKU, and often misprice because the data isn't saved or searchable.
Alternatives: Terapeak (eBay's paid research tool) requires a subscription and doesn't export a personal price history; Keepa (Amazon price tracker) tracks new-item price history but doesn't record a seller's own sold comps or export a simple local comps database.
Why this wins: A free local-first CLI stores recently sold comps in JSON, computes price statistics (median, mean, min, max, count), and exports CSV—no API keys, no accounts, data stays on the user's machine.
VERDICT: BUILD
