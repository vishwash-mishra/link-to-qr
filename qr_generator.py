"""Link to QR - turn any link into a scannable QR code image.

Usage:
    python qr_generator.py https://example.com
    python qr_generator.py https://example.com my_qr.png

If no link is given on the command line, the script asks for one.
"""

import sys
from pathlib import Path

import qrcode


def make_qr(link: str, output: Path) -> Path:
    """Build a QR code for the link and save it as an image file."""
    qr = qrcode.QRCode(
        version=None,                                 # let the library pick the size
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,                                  # pixels per square
        border=4,                                     # quiet zone around the code
    )
    qr.add_data(link)
    qr.make(fit=True)

    image = qr.make_image(fill_color="black", back_color="white")
    image.save(output)
    return output


def main() -> None:
    # Link from the command line, or ask for it.
    link = sys.argv[1].strip() if len(sys.argv) > 1 else input("Enter the link: ").strip()
    if not link:
        print("No link given, nothing to do.")
        return

    # Optional second argument for the output file name.
    file_name = sys.argv[2] if len(sys.argv) > 2 else "qr_code.png"
    saved_to = make_qr(link, Path(file_name))
    print(f"QR code saved to {saved_to.resolve()}")


if __name__ == "__main__":
    main()
