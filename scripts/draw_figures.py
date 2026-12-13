"""Redraw legacy figures for the AI Literacy 2027 book in the newer visual style.

Usage: python draw_figures.py OUTPUT_DIR
"""
import sys
import cairocffi as cairo

OUT = sys.argv[1]
S = 2  # render scale for crisp output

INK = (0.12, 0.16, 0.22)
MUTED = (0.36, 0.40, 0.46)
AXIS = (0.33, 0.38, 0.45)
PAL = {
    "blue": ((0.89, 0.93, 0.97), (0.18, 0.43, 0.64)),
    "green": ((0.88, 0.94, 0.91), (0.16, 0.49, 0.36)),
    "orange": ((0.98, 0.90, 0.87), (0.76, 0.25, 0.05)),
    "purple": ((0.94, 0.90, 0.98), (0.49, 0.23, 0.93)),
    "grey": ((0.94, 0.95, 0.96), (0.55, 0.58, 0.62)),
}


def surface(w, h):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w * S, h * S)
    c = cairo.Context(surf)
    c.scale(S, S)
    c.set_source_rgb(1, 1, 1)
    c.paint()
    return surf, c


def font(c, size, weight="normal", italic=False):
    c.select_font_face("Inter", cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if weight == "bold" else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)


def wrap(c, text, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if c.text_extents(trial)[4] <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(c, text, x, y, width, size, color=INK, weight="normal", italic=False,
               align="center", lh=1.3):
    font(c, size, weight, italic)
    c.set_source_rgb(*color)
    lines = wrap(c, text, width)
    for i, line in enumerate(lines):
        adv = c.text_extents(line)[4]
        tx = x + (width - adv) / 2 if align == "center" else x
        c.move_to(tx, y + size + i * size * lh)
        c.show_text(line)
    return len(lines) * size * lh


def rrect(c, x, y, w, h, r=10):
    c.new_path()
    c.arc(x + w - r, y + r, r, -1.5708, 0)
    c.arc(x + w - r, y + h - r, r, 0, 1.5708)
    c.arc(x + r, y + h - r, r, 1.5708, 3.1416)
    c.arc(x + r, y + r, r, 3.1416, 4.7124)
    c.close_path()


def box(c, x, y, w, h, color, lw=2.0, r=10):
    fill, stroke = PAL[color]
    rrect(c, x, y, w, h, r)
    c.set_source_rgb(*fill)
    c.fill_preserve()
    c.set_source_rgb(*stroke)
    c.set_line_width(lw)
    c.stroke()


def title(c, t, sub=None):
    text_block(c, t, 40, 22, 2000, 26, INK, "bold", align="left")
    if sub:
        text_block(c, sub, 40, 62, 2000, 16, MUTED, align="left")


def timeline(fname, ttl, sub, x0, x1, events, bands, note, w=1600, h=580):
    """Ordinal timeline: events evenly spaced, alternating above and below the axis.
    bands: (first_index, last_index, label, color)."""
    surf, c = surface(w, h)
    title(c, ttl, sub)
    ax_y = 330
    left, right = 140, w - 70
    n = len(events)
    step = (right - left) / n

    def X(i):
        return left + (i + 0.5) * step

    for (a, b, label, color) in bands:
        fill, stroke = PAL[color]
        xa, xb = X(a) - step / 2 + 3, X(b) + step / 2 - 3
        c.set_source_rgb(*fill)
        c.rectangle(xa, ax_y - 14, xb - xa, 28)
        c.fill()
        font(c, 13, "bold")
        c.set_source_rgb(*stroke)
        adv = c.text_extents(label)[4]
        c.move_to((xa + xb) / 2 - adv / 2, ax_y + 5)
        c.show_text(label)
    c.set_source_rgb(*AXIS)
    c.set_line_width(2)
    c.move_to(left, ax_y - 14); c.line_to(right, ax_y - 14); c.stroke()
    c.move_to(left, ax_y + 14); c.line_to(right, ax_y + 14); c.stroke()
    c.move_to(right, ax_y - 22); c.line_to(right + 16, ax_y); c.line_to(right, ax_y + 22); c.close_path(); c.fill()

    cw, ch = 2 * step - 22, 132
    for i, (yr, label, text, color) in enumerate(events):
        cx = X(i)
        up = i % 2 == 0
        by = ax_y - 44 - ch if up else ax_y + 44
        bx = min(max(cx - cw / 2, 20), w - 20 - cw)
        fill, stroke = PAL[color]
        c.set_source_rgb(*stroke)
        c.set_line_width(1.5)
        c.move_to(cx, ax_y - 14 if up else ax_y + 14)
        c.line_to(cx, by + ch if up else by)
        c.stroke()
        c.arc(cx, ax_y - 14 if up else ax_y + 14, 4.5, 0, 6.2832)
        c.fill()
        box(c, bx, by, cw, ch, color, lw=1.8)
        text_block(c, label, bx + 8, by + 10, cw - 16, 18, stroke, "bold")
        text_block(c, text, bx + 14, by + 42, cw - 28, 14.5, INK, lh=1.3)
    text_block(c, note, 40, h - 48, w - 80, 14, MUTED, italic=True, align="left")
    surf.write_to_png(f"{OUT}/{fname}")


timeline(
    "Timeline_1950_2000.png",
    "The Foundation Years: key milestones, 1950–2000",
    "Symbolic AI, early learning machines and two AI winters",
    1948, 2001,
    [
        (1950, "1950", "Turing asks \"Can machines think?\" and proposes the imitation game", "blue"),
        (1955, "1955", "Dartmouth proposal first uses the term \"artificial intelligence\"", "blue"),
        (1956, "1956", "Dartmouth summer workshop: usually treated as the founding event", "blue"),
        (1958, "1958", "Rosenblatt's perceptron, an early learning machine", "green"),
        (1966, "1966", "ELIZA shows rule-based conversation", "blue"),
        (1969, "1969", "Minsky and Papert's Perceptrons highlights limits of simple networks", "green"),
        (1975, "Mid-1970s", "First AI winter: funding and interest fall", "grey"),
        (1981, "1980s", "Expert systems find commercial use", "blue"),
        (1986, "1986", "Backpropagation popularized for training neural networks", "green"),
        (1990, "1987–1993", "Second AI winter: expert systems fail to scale", "grey"),
        (1997, "1997", "IBM Deep Blue defeats Kasparov, using search and special hardware", "orange"),
    ],
    [(6, 6, "Winter", "grey"), (9, 9, "Winter", "grey")],
    "Blue: symbolic AI and its uses · Green: learning machines and neural networks · Grey: AI winters · Orange: landmark demonstration. "
    "Genetic algorithms and fuzzy logic also developed during this period.",
)

timeline(
    "Timeline_2006_2026.png",
    "Modern AI development: key milestones, 2006–2026",
    "Widely accessible AI capabilities expanded from analysis, to generation, to systems that act. All three coexist.",
    2005, 2027,
    [
        (2006, "2006", "Hinton and colleagues revive training of deep networks", "blue"),
        (2012, "2012", "AlexNet cuts ImageNet errors; the deep learning boom begins", "blue"),
        (2014, "2014", "GANs introduce adversarial generative modeling", "green"),
        (2016, "2016", "AlphaGo defeats Lee Sedol at Go", "blue"),
        (2017, "2017", "The transformer: \"Attention Is All You Need\"", "blue"),
        (2020, "2020", "GPT-3 scales language models; AlphaFold predicts protein structures", "green"),
        (2021, "2021", "Stanford researchers coin \"foundation model\"", "green"),
        (2022, "2022", "ChatGPT and image generators bring generative AI to the public", "green"),
        (2024, "2024", "Reasoning models; MCP introduced; EU AI Act in force; Nobel Prizes recognize AI research", "purple"),
        (2025, "2025", "Capable open-weight reasoning models; MCP moves to the Linux Foundation", "purple"),
        (2026, "2026", "Agents widely available; DOL AI Literacy Framework; EU AI Omnibus", "purple"),
    ],
    [(0, 4, "Deep learning", "blue"), (5, 7, "Generative AI era", "green"),
     (8, 10, "Reasoning, agents, regulation", "purple")],
    "Generative models and intelligent agents were studied for decades before these dates. "
    "What changed is that capable systems became widely accessible.",
)


# ---- learning strategies ----
def card_row(fname, ttl, cards, note, w=1600, h=440, highlight=None):
    surf, c = surface(w, h)
    title(c, ttl)
    n = len(cards)
    gap = 22
    cw = (w - 80 - gap * (n - 1)) / n
    ch = h - 190
    for i, (head, body, foot) in enumerate(cards):
        x = 40 + i * (cw + gap)
        y = 90
        color = highlight.get(i, "blue") if highlight else "blue"
        box(c, x, y, cw, ch, color)
        stroke = PAL[color][1]
        text_block(c, head, x + 10, y + 22, cw - 20, 21, stroke, "bold")
        text_block(c, body, x + 16, y + 80, cw - 32, 16.5, INK)
        text_block(c, foot, x + 16, y + ch - 58, cw - 32, 15, MUTED, italic=True)
    text_block(c, note, 40, h - 70, w - 80, 14, MUTED, align="left")
    surf.write_to_png(f"{OUT}/{fname}")


card_row(
    "LearningStrategies2027.png",
    "Five learning strategies: how learning is reused, shared, evolved and combined",
    [
        ("Transfer", "Reuse knowledge learned on one task or dataset for another, by fine-tuning or as a fixed feature extractor",
         "Less data and cost"),
        ("Federated", "Train collaboratively without pooling raw data; only model updates are shared",
         "Reduces data centralization; not a privacy guarantee on its own"),
        ("Evolutionary", "Improve a population of candidate solutions through selection, variation and inheritance",
         "Global search; evolving designs"),
        ("Hybrid", "Combine different methods or representations, such as neural and fuzzy or neural and symbolic",
         "Interpretability and flexibility"),
        ("Multimodal", "Learn from several kinds of data at once: text, images, audio, video, sensors",
         "Richer understanding"),
    ],
    "Strategies describe how learning is organized. Paradigms (supervised, unsupervised, semi-supervised, "
    "self-supervised, reinforcement) describe what information a system learns from.",
    highlight={1: "orange"},
)


# ---- context engineering techniques ----
def grid(fname, ttl, sub, items, note, cols=4, w=1600, h=540):
    surf, c = surface(w, h)
    title(c, ttl, sub)
    gap = 22
    rows = (len(items) + cols - 1) // cols
    cw = (w - 80 - gap * (cols - 1)) / cols
    ch = (h - 220 - gap * (rows - 1)) / rows
    for i, (num, head, body, color) in enumerate(items):
        r, k = divmod(i, cols)
        x = 40 + k * (cw + gap)
        y = 105 + r * (ch + gap)
        box(c, x, y, cw, ch, color)
        stroke = PAL[color][1]
        text_block(c, f"{num}. {head}" if num != "+" else f"+ {head}", x + 18, y + 18, cw - 36, 20, stroke, "bold", align="left")
        text_block(c, body, x + 18, y + 60, cw - 36, 15.5, INK, align="left")
    text_block(c, note, 40, h - 75, w - 80, 14, MUTED, align="left")
    surf.write_to_png(f"{OUT}/{fname}")


grid(
    "ContextEngineering2027.png",
    "Core context engineering techniques",
    "Shaping what the model can see when it responds or acts",
    [
        ("1", "Role design", "Define the AI's role and purpose. Typed in a chat, this is a user-provided role prompt, not a system instruction.", "blue"),
        ("2", "Instruction layering", "Combine role, task, format and goal in one structured request.", "blue"),
        ("3", "Priming with examples", "Supply a model of what good looks like, with its source cited.", "blue"),
        ("4", "Chained prompts", "Break a complex task into stages, each building on the last.", "blue"),
        ("5", "Output shaping", "Specify tone, style, length and format.", "green"),
        ("6", "Exclusions", "State what to leave out (negative context).", "green"),
        ("7", "Multimodal context", "Combine text with images, charts or data.", "green"),
        ("+", "Knowledge sources", "Attached documents, retrieval (RAG) and connectors bring in external information. Retrieval is not verification.", "purple"),
    ],
    "Persistent context (personalized instructions, memory, configured assistants and workspaces) is set at the application level and reused across conversations.",
)
print("done")
