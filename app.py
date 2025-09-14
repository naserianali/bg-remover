import argparse
from pathlib import Path
from rembg import remove
from PIL import Image


def remove_bg(input_path: Path, output_path: Path, alpha_matting: bool, alpha_fg: int, alpha_bg: int):
    with Image.open(input_path).convert("RGBA") as img:
        out = remove(
            img,
            alpha_matting=alpha_matting,
            alpha_matting_foreground_threshold=alpha_fg,
            alpha_matting_background_threshold=alpha_bg,
        )
        output_path.parent.mkdir(parents=True, exist_ok=True)
        out.save(output_path)
        print(f"Saved: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Remove background from an image.")
    parser.add_argument("input", type=str, help="Path to input image (jpg/png/webp/tiff)")
    parser.add_argument("-o", "--output", type=str, help="Path to output (defaults to <name>_nobg.png)")
    parser.add_argument("--matting", action="store_true", help="Enable alpha matting for cleaner edges")
    parser.add_argument("--fg", type=int, default=240, help="Alpha matting foreground threshold (default 240)")
    parser.add_argument("--bg", type=int, default=10, help="Alpha matting background threshold (default 10)")
    args = parser.parse_args()
    in_path = Path(args.input)

    if not in_path.exists():
        raise SystemExit(f"Input not found: {in_path}")

    out_path = Path(args.output) if args.output else in_path.with_name(in_path.stem + "_nobg.png")
    remove_bg(in_path, out_path, args.matting, args.fg, args.bg)


if __name__ == "__main__":
    main()
