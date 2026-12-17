// Run after the standalone manual has initialized, inside the release browser.
try {
  const data = { ...AcroFlexReader.contract, chapters: indexedChapters };
  document.body.replaceChildren(document.createElement("pre"));
  document.body.firstChild.id = "export-result";
  document.body.firstChild.textContent = JSON.stringify(data);
} catch (error) {
  document.body.textContent = String(error);
}
