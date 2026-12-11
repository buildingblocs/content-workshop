# BuildingBloCS Workshop Library

This Hugo site brings together BuildingBloCS workshop materials, past events, recordings and student projects. It serves [content.buildingblocs.sg](https://content.buildingblocs.sg/).

## Run locally

Install Hugo Extended and Dart Sass. The versions in [.github/workflows/hugo.yaml](.github/workflows/hugo.yaml) match the deployed build.

```sh
git submodule update --init --recursive
hugo server
```

## Add material

- Add a year in [content/docs/archive/years](content/docs/archive/years), using a year folder with an `_index.md`. Give it a short description, a year-only `linkTitle` and the lowest `weight` so it appears first. Include dates, venue and links to the original programme and related resources. Add each event to `milestones` with a date label, title and the heading anchor on that year’s page.
- Give each event its own folder under its year. Add a Markdown page for each workshop with an `archivePath` of `<year>/<event>/<workshop>`. The `workshop-downloads` shortcode reads the published file inventories and the page’s optional `code`, `slides`, `handouts` and `video` links.
- Keep the raw Drive archive outside the checkout. Store only reviewed participant downloads in `static/workshop-downloads/<year>/<event>/<workshop>/`. List slides in `data/workshop_slides.json` and December notebooks and datasets in `data/workshop_exercises.json`. Give each file a `title`, `filename` and `format`, and explicitly stage it with `git add -f <path>`. Check slides, annotations and metadata for personal contact details before staging.
- Export only the visible slides from each source deck. Exclude skipped slides in Google Slides and hidden slides in PowerPoint, then compare the PDF’s page order and count with the visible slides. A PDF-only copy cannot show which slides were skipped in its source.
- Add local Markdown and files under `content/docs/` when they belong in this repo. Existing June Jam URLs are used by past event pages, so keep those paths when editing the material.
- Use `https://www.youtube.com/watch?v=VIDEO_ID` for inline playback. Each video keeps its original watch link.
- Check linked workshop files in a signed-out browser. Use participant-facing copies of Drive materials and link to public YouTube videos and original published showcases.
- Run `hugo build --gc --minify` from a clean checkout, then `python3 scripts/check-workshop-build.py public`. The PR workflow runs both checks. Open the updated page and download the participant files before merging.

The landing mascots use artwork from the BuildingBloCS December 2026 slide template.
