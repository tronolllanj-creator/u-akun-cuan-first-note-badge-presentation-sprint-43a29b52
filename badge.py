from canvas import Canvas
from font import draw_text

# Palette constants (RGB tuples)
BG = (0x0D, 0x12, 0x26)
GOLD = (0xD4, 0xAF, 0x37)
GOLD_LIGHT = (0xF0, 0xD2, 0x6E)
CREAM = (0xF5, 0xEE, 0xDC)
MUTED = (0x96, 0x90, 0xBE)
WHITE = (0xFF, 0xFF, 0xFF)
STAFF_LINE = (0x78, 0x7F, 0xA0)
RULE_COLOR = (0x30, 0x3A, 0x5C)  # #303A5C = (48,58,92)

# Melody data
NOTES = ['C4', 'E4', 'G4', 'A4', 'G4', 'E4', 'D4', 'C4']
PITCHES = [0, 2, 4, 5, 4, 2, 1, 0]

def build() -> Canvas:
    c = Canvas(1024, 1024, BG)

    # Header
    draw_text(c, 'SOUNDCHECK', 48, 34, 4, MUTED, anchor='left')
    profile_w = 7 * 6 * 4  # 'PROFILE' 7 chars
    draw_text(c, 'PROFILE', 976 - profile_w, 34, 4, MUTED, anchor='left')
    c.fill_rect(48, 92, 928, 3, RULE_COLOR)
    draw_text(c, 'DETAIL PASSPORT', 48, 116, 4, GOLD_LIGHT, anchor='left')
    draw_text(c, 'FIRST NOTE BADGE STAMP', 48, 168, 3, MUTED, anchor='left')

    # Stamp circles (center 512, 395)
    cx, cy = 512, 395
    c.fill_circle(cx, cy, 195, GOLD)
    c.fill_circle(cx, cy, 186, BG)
    c.fill_circle(cx, cy, 173, GOLD)
    c.fill_circle(cx, cy, 170, BG)

    # "FIRST NOTE" text
    draw_text(c, 'FIRST NOTE', cx, 264, 5, GOLD_LIGHT, anchor='center')

    # Music note glyph (centered at 512, 423)
    gx, gy = 512, 423
    c.fill_ellipse(gx, gy, 26, 16, GOLD_LIGHT)  # head
    c.fill_rect(526, 345, 12, 84, GOLD_LIGHT)   # stem: x=526..538, y=345..429
    c.fill_polygon([(538, 345), (588, 367), (578, 393), (538, 377)], GOLD_LIGHT)  # flag

    # "SYMPHONY \u2022 PRELUDE"
    draw_text(c, 'SYMPHONY • PRELUDE', cx, 477, 3, MUTED, anchor='center')

    # Name
    draw_text(c, 'inisialt', cx, 636, 9, WHITE, anchor='center')

    # Pass
    draw_text(c, 'Prelude Pass #0427', cx, 748, 6, GOLD_LIGHT, anchor='center')

    # Melody label
    draw_text(c, 'MY 8-NOTE MELODY', cx, 826, 4, MUTED, anchor='center')

    # Staff lines
    staff_left, staff_right = 150, 874
    line_y = [880, 894, 908, 922, 936]
    for y in line_y:
        c.fill_rect(staff_left, y, staff_right - staff_left, 3, STAFF_LINE)

    # 8 quarter notes
    span = staff_right - staff_left  # 724
    for i in range(8):
        nx = staff_left + (span / 8.5) * (i + 0.55)
        pitch = PITCHES[i]
        ny = 936 - 7 * pitch  # higher pitch sits higher on the staff
        # Note head
        c.fill_ellipse(nx, ny, 20, 14, WHITE)
        # Stem (upwards from head, at right edge x+17..x+25)
        stem_x = nx + 17
        c.fill_rect(stem_x, ny - 40, 8, 40, WHITE)
        # Letter label
        draw_text(c, NOTES[i], nx, 962, 4, CREAM, anchor='center')

    return c
