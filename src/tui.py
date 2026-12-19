from blessed import Terminal


def draw_box(term: Terminal, text, color, side_padding=11, vertical_padding=1):
    text_lines = text.split("\n")

    longest = 0
    for line in text_lines:
        if len(line) > longest:
            longest = len(line)

    box_width = longest + 2 + 2 * side_padding
    box_height = 2 + len(text_lines) + 2 * vertical_padding
    box_left = (term.width - box_width) // 2
    box_top = (term.height - box_height) // 2

    top_border = "┌" + "─" * (box_width - 2) + "┐"
    empty_line = "│" + " " * (box_width - 2) + "│"
    bottom_border = "└" + "─" * (box_width - 2) + "┘"

    text_box_lines = []
    for line in text_lines:
        text_box_lines.append(
            "│" + " " * side_padding + line.center(longest) + " " * side_padding + "│"
        )

    box_lines = (
        [top_border]
        + [empty_line] * vertical_padding
        + text_box_lines
        + [empty_line] * vertical_padding
        + [bottom_border]
    )

    out = ""
    for i, line in enumerate(box_lines):
        out += term.move_xy(box_left, box_top + i) + color(line)
    return out
