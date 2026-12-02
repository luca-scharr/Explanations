# Explanations

Long-form interactive explainers, one folder per topic. Each folder holds a standalone page (`index.html`) that opens directly in a browser and can be served as-is from a website.

| Folder | Page | Last updated |
|---|---|---|
| [`reasoning-models/`](reasoning-models/) | Anatomy of a Reasoner: how the open reasoning models of 2026 are built | 2 Dec 2026 |

## Using a page on a website

Copy or serve the folder unchanged, so that `reasoning-models/index.html` is reachable at a URL such as `/explanations/reasoning-models/`, and link to it. Station links like `#attention` work on that URL.

To show a page inside another page, embed it in an iframe:

```html
<iframe src="/explanations/reasoning-models/" title="Anatomy of a Reasoner"
        style="width: 100%; height: 100vh; border: 0"></iframe>
```

Don't paste the page's markup into another document. It sets global styles on `:root` and `body` and relies on its own element ids, so it would clash with the host page.

If the website lives in its own repository, this repo can be added as a submodule (`git submodule add https://github.com/luca-scharr/Explanations explanations`).

## Updating a page

The pages are written as claude.ai artifacts. To update one, download the new artifact HTML and wrap it:

```bash
python3 tools/wrap_artifact.py ~/Downloads/anatomy-of-a-reasoner.html reasoning-models/index.html \
  --description "An interactive guide to how the open reasoning models of 2026 are built: KV-cache budgets, sparse and linear attention, mixture-of-experts, Engram memory, reasoning RL and tool use."
```

The script accepts both the artifact download and the bare page fragment. It adds a proper `<head>`, keeps the small style reset the page expects, and drops the claude.ai-specific meta tag.

## Licence

The pages, including their text, figures and inline scripts, are licensed under [CC BY 4.0](LICENSE): you may share and adapt them with attribution, for example "Luca Scharr, *Anatomy of a Reasoner* (2026), github.com/luca-scharr/Explanations". The code in [`tools/`](tools/) is under the [MIT licence](tools/LICENSE).

The pages load fonts from Google Fonts (SIL Open Font License) and MathJax (Apache 2.0) from public CDNs; neither is redistributed here.
