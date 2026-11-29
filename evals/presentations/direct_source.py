from statistics import mean

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


FONT = "Microsoft YaHei"
WHITE = "FFFFFF"
INK = "14243A"
MUTED = "475970"
BACKGROUND = "F3F6FA"
BLUE = "1D4ED8"
TEAL = "08796E"


def color(hex_value):
    return RGBColor.from_string(hex_value)


def new_deck():
    deck = Presentation()
    deck.slide_width = Inches(13.333)
    deck.slide_height = Inches(7.5)
    return deck


def panel(slide, x, y, w, h, fill):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color(fill)
    shape.line.fill.background()
    return shape


def label(slide, x, y, w, h, value, size, fg=INK, bold=False,
          align=PP_ALIGN.LEFT, fill=None):
    if fill:
        shape = panel(slide, x, y, w, h, fill)
    else:
        shape = slide.shapes.add_textbox(
            Inches(x), Inches(y), Inches(w), Inches(h)
        )
    frame = shape.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.margin_left = frame.margin_right = Inches(0.12)
    frame.margin_top = frame.margin_bottom = 0
    paragraph = frame.paragraphs[0]
    paragraph.alignment = align
    run = paragraph.add_run()
    run.text = value
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color(fg)
    return run


def page(deck, tag, title, accent, note=None):
    slide = deck.slides.add_slide(deck.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color(BACKGROUND)
    panel(slide, 0.65, 0.61, 0.08, 1.32, accent)
    label(slide, 0.88, 0.56, 11.6, 0.35, tag, 14, accent, True)
    label(slide, 0.88, 1.00, 11.6, 0.93, title, 34, INK, True)
    if note:
        label(slide, 0.88, 6.93, 11.6, 0.32, note, 12, MUTED)
    return slide


def table(slide, x, y, widths, row_height, rows, accent, size=17):
    for row_index, row in enumerate(rows):
        left = x
        for column_index, (width, value) in enumerate(zip(widths, row)):
            fill = accent if row_index == 0 else (
                WHITE if row_index % 2 else "E5EDF5"
            )
            label(
                slide, left, y + row_index * row_height, width, row_height,
                str(value), size, WHITE if row_index == 0 else INK,
                row_index == 0,
                PP_ALIGN.LEFT if column_index == len(widths) - 1 else PP_ALIGN.CENTER,
                fill,
            )
            left += width


def algorithm():
    deck = new_deck()
    tag = "课程讲解  /  二分查找"
    slide = page(deck, tag, "在有序数组中找第一个 ≥ 4 的位置", BLUE)
    label(slide, 0.88, 2.03, 11.6, 0.53,
          "数组从小到大排列。等于 4 就符合条件，重复时取最靠左的位置。", 21)
    label(slide, 0.88, 2.91, 1.5, 0.4, "零基下标", 16, MUTED)
    label(slide, 0.88, 3.48, 1.5, 0.83, "数组元素", 16, MUTED)
    for index, value in enumerate([2, 4, 4, 7, 9]):
        x = 2.45 + 1.75 * index
        label(slide, x, 2.91, 1.5, 0.4, str(index), 16, MUTED,
              align=PP_ALIGN.CENTER)
        label(slide, x, 3.48, 1.5, 0.83, str(value), 28,
              WHITE if index == 1 else INK, True, PP_ALIGN.CENTER,
              BLUE if index == 1 else WHITE)
    label(slide, 0.88, 5.02, 11.6, 0.66,
          "答案是下标 1，也就是左边那个 4。", 25, BLUE, True)
    label(slide, 0.88, 5.85, 11.6, 0.51,
          "从 [left, right) = [0, 5) 开始。左端包含，右端排除。", 20)

    slide = page(deck, tag, "每轮比较中间元素，再收缩区间", BLUE)
    label(slide, 0.88, 2.00, 11.6, 0.52,
          "mid = (left + right) // 2，整数除法向下取整。", 21)
    table(slide, 1.0, 2.76, [1.95, 1.15, 1.65, 3.10, 3.45], 0.65, [
        ["当前区间", "mid", "a[mid]", "更新", "更新后的区间"],
        ["[0, 5)", 2, 4, "right = mid", "[0, 2)"],
        ["[0, 2)", 1, 4, "right = mid", "[0, 1)"],
        ["[0, 1)", 0, 2, "left = mid + 1", "[1, 1)"],
    ], BLUE)
    label(slide, 0.88, 5.62, 11.6, 0.44,
          "a[mid] < 4 时，mid 及其左侧都太小，从 mid + 1 继续找。", 19)
    label(slide, 0.88, 6.14, 11.6, 0.44,
          "a[mid] ≥ 4 时，mid 已符合条件。把右边界移到 mid，再检查左侧。", 19)

    slide = page(deck, tag, "左右边界相遇时，返回 left", BLUE)
    panel(slide, 1.0, 2.20, 5.42, 4.42, INK)
    lines = [
        "def lower_bound(a, target):",
        "    left, right = 0, len(a)",
        "    while left < right:",
        "        mid = (left + right) // 2",
        "        if a[mid] < target:",
        "            left = mid + 1",
        "        else:",
        "            right = mid",
        "    return left",
    ]
    for index, line in enumerate(lines):
        run = label(slide, 1.15, 2.48 + index * 0.40, 5.12, 0.38,
                    line, 16, WHITE)
        run.font.name = "Consolas"
    label(slide, 6.75, 2.30, 5.55, 1.10,
          "当 left == right，区间为空，两个边界指向同一个位置。", 21)
    label(slide, 6.75, 3.60, 5.55, 0.65,
          "查 4 时，left == right == 1。", 22, BLUE, True)
    label(slide, 6.75, 4.50, 5.55, 1.52,
          "没有元素 ≥ 目标值时，返回数组长度 n。例如查 10，返回 5。", 21)
    deck.save("direct-algorithm.pptx")


def pilot():
    old = [12, 10, 9, 11, 12, 8, 10, 12]
    new = [8, 8, 9, 7, 8, 6, 9, 9]
    old_mean, new_mean = mean(old), mean(new)
    deck = new_deck()
    tag = "项目汇报  /  试点评估"
    note = "本汇报中的记录均为演示用模拟数据"
    slide = page(deck, tag, "新版平均耗时少 2.5 分钟", TEAL, note)
    table(slide, 1.0, 2.35, [1.25, 1.30, 2.00, 6.90], 0.81, [
        ["版本", "次数", "平均耗时", "逐次耗时（分钟）"],
        ["旧版", len(old), f"{old_mean:.1f} 分钟", "、".join(map(str, old))],
        ["新版", len(new), f"{new_mean:.1f} 分钟", "、".join(map(str, new))],
    ], TEAL)
    label(slide, 0.88, 5.18, 11.55, 0.87,
          f"这两组记录的均值相差 {old_mean - new_mean:.1f} 分钟，"
          f"约为旧版均值的 {(old_mean - new_mean) / old_mean:.0%}。", 23, TEAL, True)

    slide = page(deck, tag, "新版多 1 次返工，两组任务难度未控制", TEAL, note)
    for x, name, value in [(1.0, "旧版需返工", "1 / 8"), (6.85, "新版需返工", "2 / 8")]:
        panel(slide, x, 2.36, 5.48, 2.03, WHITE)
        label(slide, x + 0.22, 2.52, 5.02, 0.48, name, 19, MUTED)
        label(slide, x + 0.22, 3.05, 5.02, 1.00, value, 39, TEAL, True)
    label(slide, 0.88, 4.87, 11.6, 0.55,
          "两组任务未配对，也未控制任务难度。", 23, INK, True)
    label(slide, 0.88, 5.64, 11.6, 0.74,
          "现有记录无法确定耗时和返工差异有多少来自版本本身。", 21, MUTED)

    slide = page(deck, tag, "用相同任务配对复测，再决定是否推广", TEAL, note)
    steps = [
        ("安排复测", "选定一批任务，每项任务分别用旧版和新版完成。"),
        ("统一记录", "对每项任务记录两个版本的耗时，以及是否需要返工。"),
        ("评估推广", "比较每项任务的耗时差和两版的返工情况，再决定是否扩大试点。"),
    ]
    for index, (heading, description) in enumerate(steps):
        y = 2.31 + index * 1.30
        label(slide, 1.0, y, 2.10, 1.03, heading, 20, WHITE, True,
              PP_ALIGN.CENTER, TEAL)
        label(slide, 3.12, y, 9.25, 1.03, description, 20, INK, fill=WHITE)
    deck.save("direct-pilot.pptx")


if __name__ == "__main__":
    algorithm()
    pilot()