# NeurixOne Developers

Source for the **[NeurixOne developer site](https://neurixone.github.io/developers/)**, the home for NeurixOne guides, templates and developer tools.

## Run it locally

```bash
pip install markdown
python3 build.py
python3 -m http.server -d _site 8000
```

Open http://localhost:8000.

## How it works

- Pages are Markdown files in [`content/`](content), with a short front matter block for the title, description and navigation order.
- `build.py` turns them into a static site in `_site/`.
- Every push to `main` builds and publishes the site with GitHub Pages.

## Contributing

Spotted a mistake or want to improve a guide? Use **Edit this page on GitHub** at the bottom of any page, or open an issue. Please read the [contributing guide](https://github.com/neurixone/.github/blob/main/CONTRIBUTING.md) first.

## License

Code samples and site code: [MIT](LICENSE). Guide text: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). NeurixOne logos and icons: see [neurixone/brand](https://github.com/neurixone/brand).
