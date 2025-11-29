import argparse
import random

from PIL import Image

parser = argparse.ArgumentParser()
parser.add_argument("string")
parser.add_argument("output_file_name")
args = parser.parse_args()
paths = {
    'a': "public/symbols/a.png",
    'b': "public/symbols/b.png",
    'c': "public/symbols/c.png",
    'd': "public/symbols/d.png",
    'e': "public/symbols/e.png",
    'f': "public/symbols/f.png",
    'g': "public/symbols/g.png",
    'h': "public/symbols/h.png",
    'i': "public/symbols/i.png",
    'j': "public/symbols/j.png",
    'k': "public/symbols/k.png",
    'l': "public/symbols/l.png",
    'm': "public/symbols/m.png",
    'n': "public/symbols/n.png",
    'o': "public/symbols/o.png",
    'p': "public/symbols/p.png",
    'q': "public/symbols/q.png",
    'r': "public/symbols/r.png",
    's': "public/symbols/s.png",
    't': "public/symbols/t.png",
    'u': "public/symbols/u.png",
    'v': "public/symbols/v.png",
    'w': "public/symbols/w.png",
    'x': "public/symbols/x.png",
    'y': "public/symbols/y.png",
    'z': "public/symbols/z.png",
    ' ': "public/symbols/space.png"
}
def generate_image(sym_path_array: list[str]):
    images = [Image.open(path) for path in sym_path_array]
    gap = 2  # pixels between images
    scale = 10  # scale factor

    # Calculate total width and max height including gaps
    widths = [img.width for img in images]
    heights = [img.height for img in images]

    total_width = sum(widths) + gap * (len(images) - 1)
    max_height = max(heights)

    # Create new blank image
    new_img = Image.new("RGBA", (total_width, max_height))

    # Paste images with gap
    x_offset = 0
    for img in images:
        new_img.paste(img, (x_offset, 0))
        x_offset += img.width + gap

    # Scale up the final image
    new_img = new_img.resize((new_img.width * scale, new_img.height * scale), Image.NEAREST)

    new_img.save(f"public/out/{args.output_file_name if args.output_file_name.endswith(".png") else args.output_file_name + ".png"}")



letter_symbol_array = []
for letter in args.string.lower():
    if letter not in paths:
        continue
    else:
        letter_symbol_array.append(paths[letter])
generate_image(letter_symbol_array)


