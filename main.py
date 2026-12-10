# Brown butter brioche doughnuts, baked from scratch.
import os

RECIPE = """Brown Butter Brioche Doughnuts

Dough: 500 g bread flour, 7 g instant yeast, 60 g sugar, 8 g salt, 200 ml warm milk (38°C), 2 eggs, 60 g soft butter. Mix flour, yeast, sugar, salt, milk and eggs; knead 8 minutes, then add the butter and knead 5 more minutes until smooth and elastic. Cover and proof 75 minutes until doubled. Roll the dough 2 cm thick, cut 12 rings, and proof 30 minutes. Fry in oil at 178°C for 75 seconds per side until deep golden. Drain 2 minutes on paper.

Brown butter glaze: melt 60 g butter over medium heat until nutty and brown, about 3 minutes. Whisk in 120 g icing sugar, 30 ml milk and 5 ml vanilla until smooth. Dip each warm doughnut, let the glaze set 5 minutes, and serve."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
