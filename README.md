# CineBook website

Static, dependency-free, multi-page site (HTML + one CSS file + two small JS files).

## 1. Set your details and build
Edit nothing by hand in the `.html` files; they are generated. Run:

    SITE_URL=https://www.yourdomain.com \
    EMAIL=hello@yourdomain.com PHONE="+91 98xxxxxxxx" WHATSAPP=9198xxxxxxxx \
    ADDRESS="Your street address, Panipat, Haryana" \
    FORM_ENDPOINT=https://formspree.io/f/xxxx \
    FACEBOOK_URL=... INSTAGRAM_URL=... X_URL=... YOUTUBE_URL=... \
    python3 tools/build.py

Everything but `SITE_URL` is optional. Empty values are simply left out (no WhatsApp button, no phone, no social icons).
`SITE_URL` drives canonical URLs, Open Graph URLs, schema, `sitemap.xml` and `robots.txt`.
Without `FORM_ENDPOINT` the contact and newsletter forms open the visitor's email app (mailto). For real submissions use any form backend (Formspree, Netlify Forms, Getform, your own API).
Content (movies, cinemas, offers, blog posts) lives in `tools/content.py`. Images are made by `tools/make_images.py` (needs Pillow).

## 2. Deploy
Upload the folder contents to any static host over HTTPS (Netlify, Cloudflare Pages, Vercel, GitHub Pages, Apache/Nginx).
`.htaccess` (Apache) and `_headers` (Netlify/Cloudflare) add HTTPS redirect, caching and security headers. Pick ONE canonical host (www or non-www) and match it to `SITE_URL`.

## 3. Google Search Console
1. Add a property for your domain and verify it (DNS record, or HTML tag in `<head>`).
2. Sitemaps > submit `https://yourdomain/sitemap.xml`.
3. URL Inspection > request indexing for `/`, `/movies/` and `/blog/`.
4. Check Enhancements (Breadcrumbs, FAQ, Movie) and Core Web Vitals after a few weeks of traffic.
`/book/` and `/404.html` are `noindex` on purpose and are not in the sitemap.

## 4. Before launch checklist
- Verify cinema names, addresses, prices, offer terms and the refund wording in the Terms with your business and, ideally, a lawyer.
- Replace the placeholder-style demo checkout with a real payment and ticketing backend before taking money. `/book/` is a front-end demo: bookings stay in the visitor's browser.
- Add real social profile URLs, phone and WhatsApp number via the build variables.
