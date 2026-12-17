// Classic script so the standalone manual also works directly from file://.
// The document center bundles this same release file at build time.
const AcroFlexReader = (() => {
  const contract = {
    readerVersion: "1.0.0",
    capabilities: [
      "global-search", "chapter-search", "search-highlight",
      "match-navigation", "search-linking", "chapter-navigation"
    ]
  };

  function indexChapter(chapter, content, hidden) {
    const normalize = (text) => text.replace(/\s+/g, " ").trim();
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
  }

  function normalizeSearchText(value) {
    return value.replace(/\s+/g, " ").trim().toLowerCase();
  }

  function makeSearchSnippet(text, query) {
    const matchAt = text.indexOf(query);
    const start = Math.max(0, matchAt - 36);
    const end = Math.min(text.length, matchAt + query.length + 72);
    return `${start > 0 ? "…" : ""}${text.slice(start, end)}${end < text.length ? "…" : ""}`;
  }

  function navigation(chapters) {
    const byId = new Map(chapters.map((chapter) => [chapter.id, chapter]));
    const roots = chapters.filter((chapter) => chapter.level === 1 && !chapter.hiddenInNavigation);
    const children = new Map();
    for (const chapter of chapters) {
      if (chapter.level === 1) continue;
      const parent = chapter.parentId ?? chapter.id.split(".")[0];
      if (!children.has(parent)) children.set(parent, []);
      children.get(parent).push(chapter);
    }
    return { byId, roots, children };
  }

  function createSearch(chapters) {
    const index = chapters.flatMap((chapter) => chapter.sections.map((section) => ({
      chapter, section, text: normalizeSearchText(section.text)
    })));
    return (value) => {
      const query = value.trim();
      const normalized = normalizeSearchText(query);
      const results = [];
      const chapterIds = new Set();
      const visibleIds = new Set();
      let total = 0;
      if (query) {
        for (const { chapter, section, text } of index) {
          if (!text.includes(normalized)) continue;
          total++;
          chapterIds.add(chapter.id);
          visibleIds.add(chapter.id);
          if (chapter.parentId) visibleIds.add(chapter.parentId);
          if (results.length < 30) results.push({ chapter, section, snippet: makeSearchSnippet(text, normalized) });
        }
      }
      return { query, results, total, chapterCount: chapterIds.size, visibleIds };
    };
  }

  function contentSearchPassages(content) {
    const walker = document.createTreeWalker(content, NodeFilter.SHOW_TEXT);
    const passages = [];
    while (walker.nextNode()) {
      const node = walker.currentNode;
      const parent = node.parentElement;
      if (!node.length || parent.closest("[hidden], [data-reader-ignore], script, style")) continue;
      const block = parent.closest("p, li, h1, h2, h3, h4, h5, h6, th, td, figcaption, dt, dd, pre, blockquote, div, section") || content;
      if (passages.at(-1)?.block !== block) passages.push({ block, nodes: [] });
      passages.at(-1).nodes.push(node);
    }
    return passages;
  }

  function highlightContentPassage(nodes, pattern) {
    const text = nodes.map((node) => node.data).join("");
    const ranges = [...text.matchAll(pattern)].map((match) => [match.index, match.index + match[0].length]);
    if (!ranges.length) return [];
    const highlights = [];
    let offset = 0;
    for (const node of nodes) {
      const endOffset = offset + node.length;
      const marks = [];
      // Mark from right to left so offsets stay valid within each original text node.
      for (const [start, end] of ranges.filter(([start, end]) => start < endOffset && end > offset).reverse()) {
        const localEnd = Math.min(node.length, end - offset);
        if (localEnd < node.length) node.splitText(localEnd);
        const match = node.splitText(Math.max(0, start - offset));
        const mark = document.createElement("mark");
        mark.className = "content-search-hit";
        match.replaceWith(mark);
        mark.append(match);
        marks.unshift(mark);
      }
      highlights.push(...marks);
      offset = endOffset;
    }
    return highlights;
  }

  // The two hosts supply their own form, translations and scroll container.
  function bindChapterSearch(form, content, formatStatus) {
    const input = form.querySelector('input[type="search"]');
    const status = form.querySelector('[role="status"]');
    const previous = form.querySelector('button[type="button"]');
    const next = form.querySelector('button[type="submit"]');
    const controller = new AbortController();
    const { signal } = controller;
    let contentMatches = [];
    let activeContentMatch = -1;
    let hasLinkedQuery = false;

    function showContentMatch(index) {
      contentMatches[activeContentMatch]?.forEach((mark) => mark.classList.remove("is-current"));
      activeContentMatch = index;
      const highlights = contentMatches[index];
      highlights.forEach((mark) => mark.classList.add("is-current"));
      status.textContent = formatStatus(index + 1, contentMatches.length);
      highlights[0].scrollIntoView({ block: "center", inline: "nearest" });
    }

    function moveContentMatch(direction) {
      const count = contentMatches.length;
      if (!count) return;
      const index = activeContentMatch < 0
        ? (direction < 0 ? count - 1 : 0)
        : (activeContentMatch + direction + count) % count;
      showContentMatch(index);
    }

    function clear() {
      const parents = new Set();
      for (const marks of contentMatches) {
        for (const mark of marks) {
          parents.add(mark.parentNode);
          mark.replaceWith(...mark.childNodes);
        }
      }
      parents.forEach((parent) => parent?.normalize());
      activeContentMatch = -1;
      contentMatches = [];
    }

    function refresh() {
      clear();
      const query = input.value.trim();
      const matchesByBlock = new Map();
      if (query) {
        const keywords = query.split(/\s+/).map((word) => word.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
        const pattern = new RegExp(keywords.join("\\s+"), "giu");
        for (const { block, nodes } of contentSearchPassages(content)) {
          const highlights = highlightContentPassage(nodes, pattern);
          if (!highlights.length) continue;
          if (!matchesByBlock.has(block)) matchesByBlock.set(block, []);
          matchesByBlock.get(block).push(...highlights);
        }
      }
      contentMatches = [...matchesByBlock.values()];
      previous.disabled = next.disabled = !contentMatches.length;
      status.textContent = query ? formatStatus(0, contentMatches.length) : "";
    }

    function clearLinkedQuery() {
      if (!hasLinkedQuery) return;
      input.value = "";
      hasLinkedQuery = false;
      refresh();
    }

    function open(chapter, sectionId, query) {
      if (query !== undefined) {
        input.value = query.trim();
        hasLinkedQuery = Boolean(input.value);
      }
      refresh();
      if (!sectionId) return false;
      const sectionIndex = chapter.sections.findIndex((section) => section.id === sectionId);
      if (sectionIndex < 0) return false;
      const headings = content.querySelectorAll("h2");
      const heading = headings[sectionIndex - 1];
      const nextHeading = headings[sectionIndex];
      if (query) {
        const matchIndex = contentMatches.findIndex(([mark]) =>
          (!heading || (heading.compareDocumentPosition(mark) & Node.DOCUMENT_POSITION_FOLLOWING))
          && (!nextHeading || (mark.compareDocumentPosition(nextHeading) & Node.DOCUMENT_POSITION_FOLLOWING)));
        if (matchIndex >= 0) {
          showContentMatch(matchIndex);
          return true;
        }
      }
      // A metadata-only hit has no mark in the visible text.
      if (!heading) return false;
      heading.scrollIntoView({ block: "start" });
      return true;
    }

    function searchInput(event) {
      if (event.isComposing) return;
      hasLinkedQuery = false;
      refresh();
      moveContentMatch(1);
    }

    input.addEventListener("input", searchInput, { signal });
    input.addEventListener("compositionend", searchInput, { signal });
    input.addEventListener("keydown", (event) => {
      if (event.key === "Enter" && event.shiftKey && !event.isComposing) {
        event.preventDefault();
        moveContentMatch(-1);
      }
    }, { signal });
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      moveContentMatch(1);
    }, { signal });
    previous.addEventListener("click", () => moveContentMatch(-1), { signal });

    return {
      open,
      clearLinkedQuery,
      dispose() {
        controller.abort();
        clear();
      }
    };
  }

  return { contract, indexChapter, navigation, createSearch, bindChapterSearch };
})();
