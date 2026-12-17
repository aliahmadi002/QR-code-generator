# QR Code Generator

A small command-line program that creates a QR code image from a URL using Python's `qrcode` library.

## Requirements

- Python 3
- `qrcode` with Pillow support

Install the dependency:

```bash
pip install "qrcode[pil]"
```

## Run

```bash
git clone https://github.com/aliahmadi002/QR-code-generator.git
cd QR-code-generator
python qr.py
```

Enter a URL when prompted.

## Output

The program saves the generated image as `pngqrcode.png`. The output location is currently set to a path inside the script, so update `file_path` in `qr.py` if that location does not exist on your computer.

## Author

[aliahmadi002](https://github.com/aliahmadi002)
