# Wada colour combinations

348 combinations of two, three or four colours from Sanzo Wada's *Haishoku Soukan* (1933 to 1934), in `combinations.json`. Look them up with `python3 frontend/scripts/wada.py` (`show`, `find`, `list`, `groups`); see its `--help`.

- Plates 1 to 120 have two colours, 121 to 240 three, 241 to 348 four.
- Colours are in plate order: left to right for two and three colours; `[top, middle-left, middle-right, bottom]` for four.
- Hex is converted from print CMYK and is approximate. Check contrast with `palette.py` before using a pair for text.
- Matching colours to plate positions was done by sampling the scanned plates and was checked by eye on plates 1 to 40, nine four-colour plates and the 21 least certain plates; plate 337 was corrected from its printed caption.

## Feel groups

Each combination has one primary feel and four traits (temperature, lightness, energy, contrast), computed from the hex values by the rules in `wada.py`. They are Tabby's heuristic for finding a palette by mood, not Wada's wording; the boundaries are blunt, so look at a result before you use it. Filter with `find --feel calm --size 3`, or `--temp`, `--light`, `--energy`, `--contrast`.

- **playful-vivid** (24): several strong colours from different hue families: bright, lively, toy-like
  plates 40, 122, 130, 131, 154, 158, 164, 179, 198, 247, 251, 252, 253, 257, 262, 267, 277, 284, 286, 295, 312, 313, 315, 333
- **bold-contrast** (52): a big lightness gap between the lightest and darkest colour: poster-like, graphic
  plates 22, 50, 52, 60, 61, 62, 84, 94, 109, 113, 119, 126, 139, 141, 147, 151, 166, 168, 173, 189, 190, 192, 202, 207, 221, 229, 232, 243, 255, 263, 265, 268, 271, 273, 276, 289, 290, 296, 298, 303, 310, 321, 323, 325, 329, 336, 340, 341, 342, 344, 345, 348
- **elegant-dark** (23): at least half the colours dark, none very strong: serious, formal, luxurious
  plates 24, 28, 37, 38, 57, 82, 95, 98, 106, 110, 121, 161, 181, 182, 205, 226, 233, 237, 245, 314, 316, 318, 337
- **soft-pastel** (56): every colour light, none very strong: gentle, airy, friendly
  plates 3, 8, 10, 11, 12, 14, 15, 20, 21, 23, 29, 34, 41, 43, 44, 54, 55, 59, 72, 74, 76, 78, 80, 81, 86, 90, 92, 93, 99, 105, 111, 128, 132, 159, 162, 169, 176, 178, 180, 184, 188, 193, 195, 206, 223, 227, 230, 239, 260, 287, 292, 293, 300, 320, 327, 330
- **calm** (11): no strong colour and a small lightness gap: quiet, restful, plain
  plates 5, 9, 63, 64, 73, 79, 100, 143, 183, 199, 347
- **warm-earthy** (32): three quarters warm hues, none hot: autumn, natural, handmade
  plates 7, 13, 26, 27, 30, 33, 35, 46, 47, 71, 91, 97, 108, 112, 117, 120, 144, 165, 171, 174, 224, 238, 246, 248, 275, 279, 280, 282, 285, 288, 308, 328
- **fresh** (9): mostly cool hues, no hot colour, not dark: clean, clear, watery, green-blue
  plates 49, 135, 163, 167, 208, 259, 281, 291, 306
- **accent-led** (110): one or two strong colours among quieter ones: a clear focal accent
  plates 1, 2, 6, 17, 19, 25, 31, 32, 36, 39, 42, 45, 48, 51, 53, 65, 66, 68, 70, 77, 85, 87, 89, 96, 102, 104, 107, 114, 115, 118, 123, 124, 129, 133, 136, 137, 138, 140, 142, 145, 146, 148, 149, 150, 152, 153, 155, 156, 157, 160, 170, 185, 191, 194, 196, 200, 201, 204, 209, 210, 211, 212, 213, 215, 216, 219, 220, 222, 225, 228, 235, 236, 240, 241, 242, 244, 249, 250, 256, 261, 264, 266, 269, 270, 272, 274, 278, 294, 297, 299, 301, 302, 304, 305, 307, 309, 311, 317, 319, 322, 324, 326, 331, 332, 334, 335, 338, 339, 343, 346
- **vintage-muted** (31): the rest, all softened: mid tones, mixed colour, period feel
  plates 4, 16, 18, 56, 58, 67, 69, 75, 83, 88, 101, 103, 116, 125, 127, 134, 172, 175, 177, 186, 187, 197, 203, 214, 217, 218, 231, 234, 254, 258, 283
