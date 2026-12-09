"""Export the AcroFlex website's chapters as an editable Word manual."""
import argparse
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Cm, Pt, RGBColor
from lxml import html
from PIL import Image

FONT = "Microsoft JhengHei"
COMPANY = "瑞紅科技股份有限公司"
TITLE = "AcroFlex 使用手冊"
BLUE = "184B70"
INK = "192B39"
WIDTH = Cm(17.4)


def xml(tag, **attrs):
    node = OxmlElement("w:" + tag)
    for key, value in attrs.items():
        node.set(qn("w:" + key), str(value))
    return node


def field(paragraph, instruction, cached=""):
    paragraph.add_run()._r.append(xml("fldChar", fldCharType="begin"))
    run = paragraph.add_run()
    code = xml("instrText")
    code.set(qn("xml:space"), "preserve")
    code.text = f" {instruction} "
    run._r.append(code)
    paragraph.add_run()._r.append(xml("fldChar", fldCharType="separate"))
    paragraph.add_run(cached)
    paragraph.add_run()._r.append(xml("fldChar", fldCharType="end"))


def setup_styles(doc):
    custom = ["Manual Lead", "Manual Figure", "Manual Cell", "Manual Code", "Manual List",
              "TOC 1", "TOC 2"]
    for name in custom:
        doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH).base_style = doc.styles["Normal"]
    styles = {
        "Normal": (11, INK, False, 0, 6),
        "Title": (19, INK, True, 0, 11),
        "Heading 1": (21, BLUE, True, 0, 10),
        "Heading 2": (15, BLUE, True, 12, 7),
        "Heading 3": (12.5, INK, True, 8, 5),
        "Heading 4": (11, BLUE, True, 6, 4),
        "Heading 5": (11, INK, True, 5, 4),
        "Header": (8.5, "4A6072", False, 0, 0),
        "Footer": (8.5, "4A6072", False, 0, 0),
        "Caption": (9.5, "4A6072", False, 3, 9),
        "Manual Lead": (11, "4A6072", False, 0, 9),
        "Manual Figure": (10, INK, False, 5, 0),
        "Manual Cell": (9.5, INK, False, 0, 0),
        "Manual Code": (10, BLUE, False, 2, 7),
        "Manual List": (11, INK, False, 0, 4),
        "TOC 1": (10.5, INK, True, 0, 2),
        "TOC 2": (10.5, INK, False, 0, 2),
    }
    for name, (size, color, bold, before, after) in styles.items():
        style = doc.styles[name]
        style.font.name = FONT
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.font.bold = bold
        style.font.italic = False
        style._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), FONT)
        pf = style.paragraph_format
        pf.space_before, pf.space_after = Pt(before), Pt(after)
        pf.line_spacing = 1.22
        if name.startswith("Heading") or name == "Manual Figure":
            pf.keep_with_next = True
        if name == "Caption":
            pf.keep_together = True
        if name in ("Header", "Footer"):
            pf.tab_stops.clear_all()
        if name in ("TOC 1", "TOC 2"):
            pf.line_spacing = Pt(17)
            pf.left_indent = Pt(0 if name == "TOC 1" else 16)
        if name == "Title":
            border = style._element.get_or_add_pPr().find(qn("w:pBdr"))
            if border is not None:
                border.getparent().remove(border)


def add_body_footer_line(footer, cached_page):
    tabs = footer.paragraph_format.tab_stops
    tabs.add_tab_stop(WIDTH // 2, WD_TAB_ALIGNMENT.CENTER)
    tabs.add_tab_stop(WIDTH, WD_TAB_ALIGNMENT.RIGHT)
    footer.add_run("\t")
    field(footer, "PAGE", cached_page)
    footer.add_run(f"\t{COMPANY}")


def configure_section(section, label=None, start=None):
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.top_margin, section.bottom_margin = Cm(1.7), Cm(1.7)
    section.left_margin, section.right_margin = Cm(1.8), Cm(1.8)
    section.header_distance, section.footer_distance = Cm(0.8), Cm(0.8)
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    existing = section._sectPr.find(qn("w:pgNumType"))
    if existing is not None:
        section._sectPr.remove(existing)
    if start:
        section._sectPr.insert_element_before(xml("pgNumType", start=start), "w:cols")
    if not label:
        return
    header = section.header.paragraphs[0]
    header.paragraph_format.tab_stops.add_tab_stop(WIDTH, WD_TAB_ALIGNMENT.RIGHT)
    header.add_run(f"{TITLE}\t{label}")
    footer = section.footer.paragraphs[0]
    if label == "目錄":
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
        footer.add_run(COMPANY)
    else:
        add_body_footer_line(footer, "1" if start else "")


def bookmark_name(chapter_id):
    return "chapter_" + chapter_id.replace(".", "_")


class Manual:
    def __init__(self, doc, root, selected, node):
        self.doc, self.root, self.selected, self.node = doc, root, selected, node
        existing = doc.part.numbering_part.element
        self.numbering = existing
        self.abstract_id = 100
        self.num_id = 100

    def link(self, paragraph, label, href):
        ref = href.removeprefix("#")
        link = xml("hyperlink")
        if href.startswith("#") and ref in self.selected:
            link.set(qn("w:anchor"), bookmark_name(ref))
        elif urlsplit(href).scheme in ("https", "http"):
            relation = paragraph.part.relate_to(href, RT.HYPERLINK, is_external=True)
            link.set(qn("r:id"), relation)
        else:
            paragraph.add_run(label)
            return
        run, properties = xml("r"), xml("rPr")
        properties.extend([xml("color", val=BLUE), xml("u", val="single")])
        text = xml("t")
        text.text = label
        text.set(qn("xml:space"), "preserve")
        run.extend([properties, text])
        link.append(run)
        paragraph._p.append(link)

    def inline(self, paragraph, element, bold=False, italic=False, code=False):
        def append(value):
            if not value:
                return
            run = paragraph.add_run(re.sub(r"\s+", " ", value))
            if bold:
                run.bold = True
            if italic:
                run.italic = True
            if code:
                run.font.color.rgb = RGBColor.from_string(BLUE)
                if value.isascii():
                    run.font.name = "Consolas"

        append(element.text)
        for node in element:
            tag = node.tag
            if tag == "br":
                paragraph.add_run().add_break()
            elif tag == "a":
                self.link(paragraph, node.text_content(), node.get("href", ""))
            elif tag not in ("figure", "img", "ol", "ul", "table"):
                self.inline(paragraph, node, bold or tag in ("strong", "b"),
                            italic or tag in ("em", "i"), code or tag == "code")
            append(node.tail)

    def list_block(self, element):
        ordered = element.tag == "ol"
        abstract_id, num_id = self.abstract_id, self.num_id
        self.num_id += 1
        self.abstract_id += 1
        abstract = xml("abstractNum", abstractNumId=abstract_id)
        level = xml("lvl", ilvl=0)
        level.extend([xml("start", val=element.get("start", "1")),
                      xml("numFmt", val="decimal" if ordered else "bullet"),
                      xml("lvlText", val="%1." if ordered else "•"),
                      xml("lvlJc", val="left")])
        properties = xml("pPr")
        properties.append(xml("ind", left=390, hanging=390))
        level.append(properties)
        abstract.append(level)
        self.numbering.insert_element_before(abstract, "w:num")
        numbering = xml("num", numId=num_id)
        numbering.append(xml("abstractNumId", val=abstract_id))
        self.numbering.append(numbering)
        for item in element.xpath("./li"):
            p = self.doc.add_paragraph(style="Manual List")
            p.paragraph_format.left_indent = Pt(19.5)
            num = p._p.get_or_add_pPr().get_or_add_numPr()
            num.get_or_add_ilvl().val = 0
            num.get_or_add_numId().val = num_id
            self.inline(p, item)
            for block in item.xpath("./figure|./ol|./ul|./table"):
                self.blocks([block])

    def image_data(self, pathname):
        p = (self.root / unquote(urlsplit(pathname).path)).resolve(strict=True)
        if not p.is_relative_to(self.root):
            raise ValueError(p)
        if p.suffix.lower() != ".svg":
            return p.read_bytes()
        # Convert SVG at print resolution using the bundled Sharp installation.
        module = Path(self.node).resolve().parent.parent / "node_modules" / "sharp"
        cmd = """require(process.argv[1])(process.argv[2], {density:300}).png().toBuffer()
                 .then(b => process.stdout.write(b)).catch(e => {console.error(e); process.exitCode=1;});"""
        return subprocess.check_output([self.node, "-e", cmd, str(module), str(p)])

    def figure(self, element):
        images = [element] if element.tag == "img" else element.xpath(".//img")
        caption = element.find("figcaption")
        for source in images:
            data = self.image_data(source.get("src"))
            with Image.open(BytesIO(data)) as raster:
                width, height = raster.size
            draw_width = int(min(WIDTH, Cm(14) * width / height, Pt(width * .82)))
            p = self.doc.add_paragraph(style="Manual Figure")
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pic = p.add_run().add_picture(BytesIO(data), width=draw_width,
                                          height=round(draw_width * height / width))
            pic._inline.docPr.set("descr", source.get("alt", ""))
        if caption is not None:
            self.inline(self.doc.add_paragraph(style="Caption"), caption)
        elif images and images[-1].get("alt"):
            self.doc.add_paragraph(images[-1].get("alt"), style="Caption")
        elif images:
            p.paragraph_format.keep_with_next = False

    def table(self, element):
        rows = element.xpath("./thead/tr|./tbody/tr|./tr")
        if not rows:
            return
        columns = sum(int(c.get("colspan", 1)) for c in rows[0])
        proportions = {2: (.29, .71), 3: (.22, .32, .46), 4: (.22, .26, .24, .28),
                       5: (.20, .18, .20, .21, .21), 6: (.15, .15, .23, .21, .16, .10)}
        widths = proportions.get(columns, (1 / columns,) * columns)
        table = self.doc.add_table(rows=len(rows), cols=columns)
        table.style = "Table Grid"
        table.autofit = False
        borders = xml("tblBorders")
        for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
            borders.append(xml(edge, val="single", sz=4, color="D9D9D9"))
        table._tbl.tblPr.insert_element_before(borders, "w:tblLook")
        for col, width in zip(table.columns, widths):
            col.width = int(WIDTH * width)
        for row in table.rows:
            for cell, width in zip(row.cells, widths):
                cell.width = int(WIDTH * width)
        covered = set()
        header_rows = len(element.xpath("./thead/tr"))
        for i, row in enumerate(rows):
            rp = table.rows[i]._tr.get_or_add_trPr()
            rp.append(xml("cantSplit"))
            if i < header_rows:
                rp.append(xml("tblHeader"))
            j = 0
            for source in row:
                while (i, j) in covered:
                    j += 1
                bottom = i + int(source.get("rowspan", 1)) - 1
                right = j + int(source.get("colspan", 1)) - 1
                cell = table.cell(i, j)
                if (bottom, right) != (i, j):
                    cell = cell.merge(table.cell(bottom, right))
                    covered.update((y, x) for y in range(i, bottom + 1) for x in range(j, right + 1))
                background = "EDF5FA" if i < header_rows else "F7FAFC" if i % 2 else "FFFFFF"
                cell._tc.get_or_add_tcPr().append(xml("shd", fill=background))
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                p = cell.paragraphs[0]
                p.style = "Manual Cell"
                if i < header_rows:
                    p.paragraph_format.keep_with_next = True
                self.inline(p, source, bold=source.tag == "th" or i < header_rows)
                j = right + 1
        self.doc.add_paragraph().paragraph_format.space_after = Pt(0)

    def blocks(self, elements):
        for element in elements:
            tag = element.tag
            if tag in ("h2", "h3", "h4"):
                self.doc.add_paragraph(element.text_content(), style=f"Heading {int(tag[1])+1}")
            elif tag == "p":
                self.inline(self.doc.add_paragraph(), element)
            elif tag in ("ol", "ul"):
                self.list_block(element)
            elif tag == "table":
                self.table(element)
            elif tag in ("figure", "img"):
                self.figure(element)
            elif tag == "pre":
                self.doc.add_paragraph(element.text_content(), style="Manual Code")
            elif tag in ("div", "section", "aside"):
                if (element.text or "").strip() or all(c.tag in ("strong", "code", "a") for c in element):
                    self.inline(self.doc.add_paragraph(), element)
                else:
                    self.blocks(element)
            else:
                raise ValueError(f"Unhandled block {tag!r}")


def put_cover(doc, path):
    section = doc.sections[0]
    configure_section(section)
    section.top_margin = section.bottom_margin = section.left_margin = section.right_margin = Cm(0)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    pic = p.add_run().add_picture(str(path), width=Cm(21), height=Cm(29.7))
    inline = pic._inline
    anchor = OxmlElement("wp:anchor")
    for key, value in dict(distT="0", distB="0", distL="0", distR="0", simplePos="0",
                           relativeHeight="0", behindDoc="1", locked="0",
                           layoutInCell="1", allowOverlap="1").items():
        anchor.set(key, value)
    origin = OxmlElement("wp:simplePos")
    origin.set("x", "0")
    origin.set("y", "0")
    anchor.append(origin)
    for tag in ("positionH", "positionV"):
        pos = OxmlElement("wp:" + tag)
        pos.set("relativeFrom", "page")
        offset = OxmlElement("wp:posOffset")
        offset.text = "0"
        pos.append(offset)
        anchor.append(pos)
    anchor.append(inline.find(qn("wp:extent")))
    anchor.append(OxmlElement("wp:wrapNone"))
    for child in list(inline):
        if child.tag != qn("wp:effectExtent"):
            anchor.append(child)
    inline.getparent().replace(inline, anchor)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chapters", required=True)
    parser.add_argument("--node", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--cover", type=Path)
    args = parser.parse_args()
    root = Path.cwd().resolve()
    script = Path(__file__).with_name("extract_chapters.cjs")
    records = json.loads(subprocess.check_output([args.node, str(script), str(root), args.chapters]))
    if not records:
        raise ValueError("No chapters selected")
    doc = Document()
    setup_styles(doc)
    doc.core_properties.title = "AcroFlex 超融合系統使用手冊"
    doc.core_properties.author = COMPANY
    settings = doc.settings.element
    settings.append(xml("doNotAutoCompressPictures"))
    settings.append(xml("updateFields", val="true"))
    with TemporaryDirectory() as scratch:
        cover = args.cover
        if cover is None:
            prefix = Path(scratch) / "cover"
            subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-singlefile", "-r", "220", "-png",
                            str(root / "output/pdf/AcroFlex_使用手冊_封面.pdf"), str(prefix)], check=True)
            cover = prefix.with_suffix(".png")
        put_cover(doc, cover)
    configure_section(doc.add_section(WD_SECTION.NEW_PAGE), "目錄")
    doc.add_paragraph("目錄", "Title")
    field(doc.add_paragraph(), r'TOC \o "1-2" \h \z \u', "更新目錄以顯示章節與頁碼")
    manual = Manual(doc, root, {chapter["id"] for chapter in records}, args.node)
    for i, chapter in enumerate(records):
        if chapter["level"] == 1:
            configure_section(doc.add_section(WD_SECTION.NEW_PAGE), f'第 {chapter["id"]} 章',
                              start=1 if i == 0 else None)
        p = doc.add_paragraph(style=f'Heading {chapter["level"]}')
        p._p.append(xml("bookmarkStart", id=i, name=bookmark_name(chapter["id"])))
        p.add_run(f'{chapter["number"]} {chapter["title"]}')
        p._p.append(xml("bookmarkEnd", id=i))
        if chapter["lead"]:
            doc.add_paragraph(chapter["lead"], style="Manual Lead")
        manual.blocks(html.fragment_fromstring(chapter["body"], create_parent=True))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(args.out)


if __name__ == "__main__":
    main()
