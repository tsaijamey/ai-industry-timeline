# Webmaster Verification Files

Drop search-engine ownership verification files here, then commit and push to `main`.

- Supported file types: `.html` and `.txt` (for example `google1234567890abcdef.html` from Google Search Console, or a text verification token issued by Bing Webmaster Tools).
- `scripts/build_site.py` copies every `.html` and `.txt` file in this directory to the root of the generated site (`site/`), so each file is served at `https://tsaijamey.github.io/ai-industry-timeline/<filename>`.
- This `README.md` is not copied to the site root.
- Verification files are inert static tokens; never place secrets or personal data here.
