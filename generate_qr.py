#!/usr/bin/env python3
"""Generate a QR code image from text.

Usage: python generate_qr.py "some text" [-o qr.png] [--below-image patch.png]
Requires: pip install qrcode[pil]
"""
import argparse

import qrcode
from PIL import Image


def main():
    parser = argparse.ArgumentParser(description="Generate a QR code image.")
    parser.add_argument("data", help="Text or URL to encode")
    parser.add_argument("-o", "--output", default="qr.png", help="Output image path")
    parser.add_argument("--box-size", type=int, default=10, help="Pixels per module")
    parser.add_argument("--border", type=int, default=4, help="Border width in modules")
    parser.add_argument(
        "--below-image",
        help="Image (e.g. a shoulder patch) to place centered below the QR code",
    )
    args = parser.parse_args()

    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=args.box_size,
        border=args.border,
    )
    qr.add_data(args.data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

    if args.below_image:
        extra = Image.open(args.below_image).convert("RGBA")
        # Scale to the QR width, preserving aspect ratio
        if extra.width != img.width:
            ratio = img.width / extra.width
            extra = extra.resize((img.width, round(extra.height * ratio)))
        canvas = Image.new("RGB", (img.width, img.height + extra.height), "white")
        canvas.paste(img, (0, 0))
        canvas.paste(extra, (0, img.height), extra)
        img = canvas

    img.save(args.output)
    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
