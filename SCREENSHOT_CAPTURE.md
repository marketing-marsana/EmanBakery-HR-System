# Screenshot Capture & Push Guide

This repo now includes a capture script that saves **real PNG files** into `screenshots/` and updates `SECTION*_SCREENSHOTS.md` files to point to local repo paths.

## 1) Install dependencies

```bash
python -m pip install playwright
python -m playwright install firefox
```

## 2) Capture all sections

```bash
python tools/capture_all_sections.py
```

Or capture one section only:

```bash
python tools/capture_all_sections.py --section 10
```

## 3) Commit and push screenshots

```bash
git add screenshots SECTION*_SCREENSHOTS.md
git commit -m "Add captured screenshot files"
git push
```

## Notes

- Screenshot files are large; for long-term storage consider Git LFS:

```bash
git lfs install
git lfs track "screenshots/*.png"
```
