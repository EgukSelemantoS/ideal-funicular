#!/usr/bin/env python3
"""Generate a QR code image from text.

Usage: python generate_qr.py "some text" [-o qr.png]
Requires: pip install qrcode[pil]
"""
import argparse

import qrcode


def main():
    parser = argparse.ArgumentParser(description="Generate a QR code image.")
    parser.add_argument("data", help="Text or URL to encode")
    parser.add_argument("-o", "--output", default="qr.png", help="Output image path")
    parser.add_argument("--box-size", type=int, default=10, help="Pixels per module")
    parser.add_argument("--border", type=int, default=4, help="Border width in modules")
    args = parser.parse_args()

    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=args.box_size,
        border=args.border,
    )
    qr.add_data(args.data)
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save(args.output)
    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
