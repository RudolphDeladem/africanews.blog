# africanews.blog

Plain static site (no build step). Live at https://africanews.blog, hosted on Netlify
(site name `africanews-blog`); the domain's DNS is at Hostinger and points to Netlify.

## Daily article workflow

The owner gives a topic; write the article and publish it without asking again.

1. Research the topic. Use only facts you can source; say in the article what is not
   known. End with a note naming the sources and the date.
2. Create `<slug>/index.html` by copying the structure of an existing article (meta tags,
   JSON-LD, masthead, facts box, footer). Add a 1200x630 image in `assets/images/`.
3. Home page (`index.html`): make the new article the lead story and move the previous
   lead to the top of "More stories" (`.story` blocks).
4. Add the URL to `sitemap.xml`.
5. Check both pages in a browser at desktop and phone widths.
6. Commit and push, then deploy: zip the site files (`git archive` of `index.html`,
   `robots.txt`, `sitemap.xml`, `assets` and every article folder) and POST the zip to
   the Netlify API `sites/<site id>/deploys`. Verify the new URL on the live domain.

Style: plain English, short sentences, British spelling, no hype. Byline is
"the africanews.blog tech desk".

Simscuit: never describe it as "Ghanaian-built", "made by Ghanaians", "built by Ghanaian
founders" or similar, and do not name where its team is from (owner's instruction).
Prices in Ghana cedis and mobile money are product facts and may be stated.
Keep `/simscuit/`, `/simscuit.md`, `/simscuit/faq/`, `/simscuit-faq.md` and `/llms.txt` in step when
Simscuit facts change. The FAQ page (`simscuit/faq/index.html`) is built from
`simscuit-faq.md`: each `## ` line is a section and each `### ` line a question, followed by its
answer. Edit the Markdown, then regenerate the page and its FAQPage JSON-LD to match.
Topic pages (`/simscuit/pricing/`, `circuit-studio/`, `pcb-design-studio/`, `3d-design-studio/`,
`robotics-studio/`, `bee-ai/`, `for-schools/`) are built from `simscuit/<slug>.md` by
`python3 tools/build_simscuit_pages.py` (needs `pip install markdown`). Edit the Markdown, rerun.

## Images (owner's standing instruction)

Pictures must make people want to click and read. Use bright, photo-style images of
people, ideally young Africans, building, learning or using the technology: students at
a workbench, makers soldering, a team with a robot, a learner on a laptop or phone.

- Do not use product UI screenshots, logos or flat promo graphics as article images.
  (The owner called these "bogus".) A real screenshot is fine only inside a
  how-to step where the reader needs to see the screen.
- First choice for stories about a product: the product's own marketing art (illustrated
  scenes, 3D renders) from its website, not its UI screenshots. Simscuit's are in
  `assets/images/simscuit/` (bee workshop scenes, robot and project renders).
- Otherwise, in order: AI generation with the Higgsfield tools (check `balance` first;
  each image costs credits), then openly licensed photos from Openverse
  (`api.openverse.org`, licence `commercial,modification`; anonymous use is
  rate-limited, so space requests). Unsplash and Pexels block automated access.
- What worked (Dec 2026): Wikimedia Commons API `action=query&titles=File:...&prop=imageinfo`
  with `extmetadata` for licence and author, then download the `thumburl` it returns
  (thumb.wikimedia.org). Commons search, Openverse and Higgsfield (0 credits) were blocked or
  empty. Openly licensed photos are saved in `assets/images/photos/`.
- Credit every stock photo in the caption: photographer, licence, source link.
  Mark AI-generated people as illustrative, never as real users or customers.
- Save as WebP or JPEG, max 1200px wide, under about 150 KB, with descriptive alt text.

## Deploying

The direct Netlify API upload in step 6 currently returns 401 (the saved token lacks
access). Deploy with the Netlify connector instead: `deploy-site` with site id
`3c096bdb-948a-4659-a53a-2d69119bcc67`, then run the `npx @netlify/mcp` command it
returns from the repo root.
