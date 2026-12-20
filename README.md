# asset-prep

A lightweight Python script that bulk-optimizes PNG and JPG images into web-ready WebP files.

## Features
- Auto-creates `input/` and `output/` folders
- Resizes images proportionally to a max width of `1200px` (without upscaling smaller ones)
- Converts `RGBA`/`P` modes cleanly to `RGB` and exports as compressed `.webp`
- Prints before/after file sizes and percentage saved for each image

## Setup & Usage

1. **Clone the repository**
   ```bash
   git clone [https://github.com/Janukachaudhary/asset-prep.git](https://github.com/Janukachaudhary/asset-prep.git)
   cd asset-prep
