#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Генерация PDF-материалов для ролевой игры (группа 5 человек).
Запуск:
  python3 generate_role_game_pdf.py
  python3 generate_role_game_pdf.py /путь/к/файлу.pdf
"""

from __future__ import annotations

import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    KeepTogether,
)


FONT_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def register_fonts() -> None:
    pdfmetrics.registerFont(TTFont("DejaVu", FONT_REGULAR))
    pdfmetrics.registerFont(TTFont("DejaVu-Bold", FONT_BOLD))


def make_styles():
    base = getSampleStyleSheet()
    base["Normal"].fontName = "DejaVu"
    base["Normal"].fontSize = 11
    base["Normal"].leading = 14

    styles = {
        "Normal": base["Normal"],
        "title": ParagraphStyle(
            "Title",
            parent=base["Normal"],
            fontName="DejaVu-Bold",
            fontSize=18,
            leading=22,
            spaceAfter=8,
        ),
        "subtitle": ParagraphStyle(
            "Subtitle",
            parent=base["Normal"],
            fontName="DejaVu-Bold",
            fontSize=13,
            leading=16,
            spaceAfter=6,
        ),
        "h2": ParagraphStyle(
            "H2",
            parent=base["Normal"],
            fontName="DejaVu-Bold",
            fontSize=14,
            leading=18,
            spaceBefore=10,
            spaceAfter=6,
        ),
        "h3": ParagraphStyle(
            "H3",
            parent=base["Normal"],
            fontName="DejaVu-Bold",
            fontSize=12,
            leading=16,
            spaceBefore=8,
            spaceAfter=4,
        ),
        "small": ParagraphStyle(
            "Small",
            parent=base["Normal"],
            fontSize=10,
            leading=13,
        ),
        "card_title": ParagraphStyle(
            "CardTitle",
            parent=base["Normal"],
            fontName="DejaVu-Bold",
            fontSize=12,
            leading=14,
            spaceAfter=4,
        ),
        "card_body": ParagraphStyle(
            "CardBody",
            parent=base["Normal"],
            fontSize=10,
            leading=13,
        ),
    }
    return styles


def card_block(title: str, lines: list[str], styles) -> Table:
    body = "<br/>".join([f"- {line}" for line in lines])
    content = [
        Paragraph(title, styles["card_title"]),
        Paragraph(body, styles["card_body"]),
    ]
    t = Table([[content]], colWidths=[170 * mm])
    t.setStyle(
        TableStyle(
            [
                ("BOX", (0, 0), (-1, -1), 1, colors.black),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return t


def small_card_block(title: str, styles) -> Table:
    content = [Paragraph(title, styles["card_body"])]
    t = Table([[content]], colWidths=[60 * mm])
    t.setStyle(
        TableStyle(
            [
                ("BOX", (0, 0), (-1, -1), 1, colors.black),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return t


def make_table(headers: list[str], rows: int, styles) -> Table:
    data = [headers]
    for _ in range(rows):
        data.append(["" for _ in headers])
    t = Table(data, colWidths=[50 * mm] * len(headers))
    t.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.8, colors.black),
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("FONTNAME", (0, 0), (-1, 0), "DejaVu-Bold"),
                ("FONTSIZE", (0, 0), (-1, 0), 10),
                ("FONTSIZE", (0, 1), (-1, -1), 10),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return t


def build_pdf(output_path: Path) -> None:
    register_fonts()
    styles = make_styles()

    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=16 * mm,
        title="Ролевая игра: Школьный день (группа 5)",
    )

    story = []

    # Титульная часть
    story.append(Paragraph("Ролевая игра для 2 класса: «Школьный день»", styles["title"]))
    story.append(Paragraph("Материалы для группы из 5 человек", styles["subtitle"]))
    story.append(
        Paragraph(
            "Состав группы: 1 учитель, 1 дежурный, 1 библиотекарь, 2 ученика.",
            styles["Normal"],
        )
    )
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("Цель занятия", styles["h2"]))
    story.append(
        Paragraph(
            "Понять школьные роли и обязанности, тренировать ответственность "
            "и вежливое общение, развивать сотрудничество.",
            styles["Normal"],
        )
    )
    story.append(Spacer(1, 4 * mm))

    story.append(Paragraph("Короткий план (35 минут)", styles["h2"]))
    plan = (
        "0:00–0:04 — вводная часть<br/>"
        "0:04–0:11 — математика<br/>"
        "0:11–0:18 — чтение<br/>"
        "0:18–0:25 — библиотека<br/>"
        "0:25–0:32 — афиша школы<br/>"
        "0:32–0:35 — рефлексия"
    )
    story.append(Paragraph(plan, styles["Normal"]))

    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph("Правила", styles["h2"]))
    rules = (
        "- Говорим по очереди, руку поднимаем.<br/>"
        "- Бережем книги и материалы.<br/>"
        "- Дежурный следит за порядком и временем.<br/>"
        "- Библиотекарь выдает книги и ведет журнал.<br/>"
        "- В конце — короткое обсуждение."
    )
    story.append(Paragraph(rules, styles["Normal"]))
    story.append(PageBreak())

    # Карточки ролей
    story.append(Paragraph("Карточки ролей (распечатать и разрезать)", styles["h2"]))
    story.append(Spacer(1, 2 * mm))
    role_cards = [
        card_block(
            "Учитель",
            ["Веду уроки", "Задаю вопросы", "Подвожу итоги"],
            styles,
        ),
        card_block(
            "Дежурный",
            ["Слежу за порядком", "Раздаю материалы", "Слежу за временем"],
            styles,
        ),
        card_block(
            "Библиотекарь",
            ["Выдаю книги", "Записываю в журнал", "Слежу за правилами"],
            styles,
        ),
        card_block(
            "Ученик 1",
            ["Слушаю и отвечаю", "Поднимаю руку", "Бережно отношусь к книгам"],
            styles,
        ),
        card_block(
            "Ученик 2",
            ["Выполняю задания", "Слушаю учителя", "Помогаю дежурному"],
            styles,
        ),
    ]
    for card in role_cards:
        story.append(KeepTogether([card, Spacer(1, 3 * mm)]))

    story.append(PageBreak())

    # Карточки заданий
    story.append(Paragraph("Карточки заданий: математика", styles["h2"]))
    story.append(
        Paragraph(
            "Устные задачи:<br/>"
            "1) У Маши 5 карандашей, она дала 2 подруге. Сколько осталось?<br/>"
            "2) В классе 7 девочек и 6 мальчиков. Сколько всего?<br/>"
            "3) На столе 9 яблок, 3 съели. Сколько осталось?",
            styles["Normal"],
        )
    )
    story.append(Spacer(1, 3 * mm))
    story.append(
        Paragraph(
            "Карточки (решить письменно):<br/>"
            "8 + 4 = __<br/>"
            "13 – 5 = __<br/>"
            "6 + 7 = __<br/>"
            "12 – 7 = __",
            styles["Normal"],
        )
    )

    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("Чтение", styles["h2"]))
    story.append(
        Paragraph(
            "Текст:<br/>"
            "«Утром Петя пришел в школу. Он помог дежурному протереть доску. "
            "Потом Петя взял книгу в библиотеке. Ему понравилась сказка.»",
            styles["Normal"],
        )
    )
    story.append(Spacer(1, 2 * mm))
    story.append(
        Paragraph(
            "Вопросы:<br/>"
            "1) Кто пришел в школу?<br/>"
            "2) Кому помог Петя?<br/>"
            "3) Что взял Петя в библиотеке?",
            styles["Normal"],
        )
    )

    story.append(PageBreak())

    # Карточки книг
    story.append(Paragraph("Карточки книг (6 шт.)", styles["h2"]))
    story.append(Paragraph("Распечатайте и вырежьте как «книги».", styles["small"]))
    book_titles = [
        "Сказка про дружбу",
        "Приключения в школе",
        "Веселые загадки",
        "История про котенка",
        "Наш класс",
        "Маленькие герои",
    ]
    book_cards = [small_card_block(title, styles) for title in book_titles]
    book_table = Table(
        [
            [book_cards[0], book_cards[1], book_cards[2]],
            [book_cards[3], book_cards[4], book_cards[5]],
        ],
        colWidths=[60 * mm, 60 * mm, 60 * mm],
        hAlign="LEFT",
    )
    book_table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    story.append(book_table)

    story.append(PageBreak())

    # Журналы
    story.append(Paragraph("Журнал дежурного", styles["h2"]))
    story.append(
        Paragraph("Отметьте присутствие и порядок в классе.", styles["small"])
    )
    story.append(make_table(["№", "Имя", "Присутствует (да/нет)", "Комментарий"], 8, styles))
    story.append(Spacer(1, 8 * mm))

    story.append(Paragraph("Журнал библиотекаря", styles["h2"]))
    story.append(Paragraph("Запишите выдачу книг.", styles["small"]))
    story.append(make_table(["№", "Имя", "Книга", "Дата"], 8, styles))

    story.append(PageBreak())

    # Сценарий ведущего
    story.append(Paragraph("Сценарий ведущего (готовый текст)", styles["h2"]))
    story.append(
        Paragraph(
            "<b>Вводная часть:</b> "
            "«Сегодня мы проведем школьный день. У нас есть роли: учитель, "
            "дежурный, библиотекарь и ученики. Играем аккуратно и ответственно.»",
            styles["Normal"],
        )
    )
    story.append(
        Paragraph(
            "<b>Математика:</b> "
            "«Сначала устные задачи, затем карточки. Кто готов — поднимает руку.»",
            styles["Normal"],
        )
    )
    story.append(
        Paragraph(
            "<b>Чтение:</b> "
            "«Слушаем текст, затем отвечаем на вопросы.»",
            styles["Normal"],
        )
    )
    story.append(
        Paragraph(
            "<b>Библиотека:</b> "
            "«Каждый по очереди выбирает книгу, библиотекарь записывает.»",
            styles["Normal"],
        )
    )
    story.append(
        Paragraph(
            "<b>Афиша:</b> "
            "«Нарисуйте афишу Дня открытых дверей. Дежурный следит за порядком.»",
            styles["Normal"],
        )
    )
    story.append(
        Paragraph(
            "<b>Рефлексия:</b> "
            "«Что получилось лучше всего? Кого похвалим за ответственность?»",
            styles["Normal"],
        )
    )

    doc.build(story)


def main() -> int:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("role_game_materials_group5.pdf")
    output = output.expanduser().resolve()
    build_pdf(output)
    print(f"PDF создан: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

