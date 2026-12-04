# nalu-lab.com

The Nalu Lab landing page: one static file, `public/index.html`.

- **Hosting:** Cloudflare Worker `nalu-lab-site` (static assets only) on the Eddie Cloudflare account.
- **Domains:** `nalu-lab.com` and `www.nalu-lab.com` are attached in the dashboard (Workers & Pages → nalu-lab-site → Domains). `cf deploy` ignores the `routes` in `wrangler.jsonc`, so new domains go through the dashboard.
- **Repo:** github.com/Nalu-Lab/nalu-lab-site (public). Commits use the GitHub noreply email.
- **Edit:** change `tools/page.html`, then `python3 tools/build.py` (it writes `public/index.html` with the pixel wordmark in Nalu's pixel font).
- **Deploy:** `cf deploy` from this folder (needs `npm install` once for the local wrangler). If it writes `cloudflare.config.ts` / `wrangler.config.ts`, delete them; `wrangler.jsonc` is the config.
- **workers.dev address is off** (turned off 2026-11-29 in the dashboard: Domains tab → Worker URL, both Production and Preview switches). `cf deploy` ignores `workers_dev: false`, so after a deploy check that `nalu-lab-site.lingering-cake-2aa3.workers.dev` still returns 404.
- **If a deploy turns workers.dev back on** (it did on 2026-12-04): let `cf deploy` write `cloudflare.config.ts`, add `"workersDev": false, "previewUrls": false` under `worker`, run `cf deploy` again, check the 404, then delete the generated files.
- **Other pages:** `public/browser-bridge-privacy/index.html` is the Nalu Browser Bridge privacy policy, written by hand (not built by `tools/build.py`).
- **Preview locally:** `python3 -m http.server 62510 --directory public`.
- Email on the same domain (Cloudflare Email Routing + Resend) is separate and unaffected by deploys.
