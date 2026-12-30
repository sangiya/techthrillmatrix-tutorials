# Free SEO research workflow

Use only free features and permitted exports. Never scrape extension internals or bypass limits. Normalize manual observations or exports into CSV with header:

```csv
channel,keyword,source,observed_on,region,metric,value,url,track
```

Channel must be TechThrillMatrix or TootleBerry. Dates use YYYY-MM-DD. Keep separate files per channel. Use source names vidiq, tubebuddy, viewstats, social blade, glimpse, google trends, youtube studio, youtube autocomplete, seoquake, detailed seo, wappalyzer, search console. Leave unavailable metrics blank; never convert relative trend interest to volume. Keep original units in metric and value. Website technology observations are not keyword demand. Only include relevant keyword observations in this importer.

Run the free_keyword_research module with --channel, --output and one or more CSV paths. Use a fresh output filename each run. It rejects mixed channels, skips observations older than 30 days and deduplicates evidence. Source agreement is a review ordering, not independent corroboration or an SEO score. Review relevance to the actual lesson or song before using a keyword. Do not blindly add all keywords to tags.

Keep private exports outside Git. Compare public trends weekly and review YouTube Studio analytics after publishing. No paid requests, automated browser access, or live metadata writes are performed by this module.

For the existing docs website, use Search Console ownership verification, check canonical URLs and sitemap coverage, unique lesson titles and descriptions, accessible headings and code examples. Use SEOquake and Detailed SEO for manual audits, Wappalyzer for technology research. Do not publish private analytics. Website changes require a verified deployed URL; this guide does not modify site metadata.
