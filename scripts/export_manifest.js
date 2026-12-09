// Run after the standalone manual has initialized, inside the release browser.
function exportChapters() {
  const normalize = (text) => text.replace(/\s+/g, " ").trim();
  const hidden = new Set(hiddenNavigationChapters);
  return chapters.map((chapter) => {
    renderContent(chapter);
    // The React viewer renders the title, lead and metadata itself.
    const metadata = content.querySelector(":scope > .metadata");
    while (content.firstChild !== metadata) content.firstChild.remove();
    metadata.remove();

    const sections = [];
    const sectionIds = new Set();
    function addSection(title, slug) {
      const base = chapter.id + "-" + slug;
      let id = base;
      for (let i = 2; sectionIds.has(id); i++) id = base + "-" + i;
      sectionIds.add(id);
      sections.push({ id, title, text: "" });
    }
    addSection("章節概述", "overview");
    sections[0].text = [chapter.number, chapter.title, chapter.keywords, chapter.lead].join(" ");
    const walker = document.createTreeWalker(content, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      const node = walker.currentNode;
      if (node.nodeName === "H2") {
        const title = normalize(node.textContent);
        const slug = title.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, "-").replace(/^-+|-+$/g, "");
        addSection(title, slug || "section-" + sections.length);
      } else if (node.nodeType === Node.TEXT_NODE) {
        sections.at(-1).text += " " + node.textContent;
      }
    }
    for (const section of sections) section.text = normalize(section.text);
    const { id, number, title, level, keywords, lead } = chapter;
    const parentId = level === 1 ? null : id.split(".")[0];
    return {
      id, number, title, level, parentId, keywords, lead,
      hiddenInNavigation: hidden.has(parentId ?? id),
      bodyHtml: content.innerHTML, sections,
      searchText: sections.map((section) => section.text).join(" ")
    };
  });
}

try {
  const data = exportChapters();
  document.body.replaceChildren(document.createElement("pre"));
  document.body.firstChild.id = "export-result";
  document.body.firstChild.textContent = JSON.stringify(data);
} catch (error) {
  document.body.textContent = String(error);
}
