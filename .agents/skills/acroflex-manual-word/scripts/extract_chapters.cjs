const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const [root, range] = process.argv.slice(2);
const source = fs.readFileSync(path.join(root, 'assets', 'app.js'), 'utf8');
const boundary = source.indexOf('\nconst nav = ');
if (boundary < 0) throw new Error('Cannot locate the website chapter data.');
const chapters = vm.runInNewContext(source.slice(0, boundary) + '\nchapters', {}, { timeout: 2000 });
const groups = new Set(chapters.filter(chapter => chapter.level === 1).map(chapter => chapter.id));
const numbers = /^(\d+)(?:-(\d+))?$/.exec(range);
if (range !== 'all' && !numbers) throw new Error('Use all, a chapter number, or a range such as 1-2.');
let chosen = groups;
if (numbers) {
  const first = Number(numbers[1]);
  const last = Number(numbers[2] || numbers[1]);
  if (first > last || last - first >= groups.size) throw new Error('Invalid chapter range.');
  chosen = new Set(Array.from({ length: last - first + 1 }, (_, index) => String(first + index)));
  if ([...chosen].some(chapter => !groups.has(chapter))) throw new Error('Chapter not found.');
}

function addChapterDirectory(chapter) {
  const children = chapters.filter(child => child.level === 2 && child.id.startsWith(chapter.id + '.'));
  if (!children.length) return;

  const directories = [...chapter.body.matchAll(/<ul class="chapter-directory" data-start="(\d+)"><\/ul>/g)];
  function list(childrenInGroup) {
    const items = childrenInGroup.map(child => {
      const label = (child.number + ' ' + child.title)
        .replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
      return `<li><a href="#${child.id}">${label}</a></li>`;
    });
    return `<ul class="chapter-directory">${items.join('')}</ul>`;
  }
  if (!directories.length) {
    chapter.body += '<h2>章節導覽</h2>' + list(children);
    return;
  }
  directories.forEach(([placeholder, start], index) => {
    const end = Number(directories[index + 1]?.[1] ?? Infinity);
    const entries = children.filter(child => {
      const number = Number(child.id.split('.')[1]);
      return number >= Number(start) && number < end;
    });
    chapter.body = chapter.body.replace(placeholder, list(entries));
  });
}

const extra = source.slice(source.indexOf('function renderContent('), source.indexOf('function selectChapter('));
for (const chapter of chapters) {
  if (!chosen.has(chapter.id.split('.')[0])) continue;
  if (chapter.id === '1.1' || chapter.id === '1.2') {
    const powerTemplates = [...extra.matchAll(/powerPlanning\.innerHTML = `([^`]+)`/g)];
    const heading = chapter.body.indexOf('<h2>後面板與網路擴充</h2>');
    const end = chapter.body.indexOf('</table>', heading);
    if (heading < 0 || end < 0 || !powerTemplates[1]) throw new Error('Check hardware section supplements.');
    const insert = powerTemplates[1][1].replaceAll('${chapter.title}', chapter.title);
    chapter.body = chapter.body.slice(0, end + 8) + insert + chapter.body.slice(end + 8);
  }
  if (chapter.id === '2' && chapter.body.includes('class="empty-state"')) {
    chapter.body = '<p>本章依序介紹 AcroCube 主機的登入、網路、磁碟陣列、叢集、快取與系統設定，並說明如何登出、關機及重新啟動。</p>';
  }
  if (chapter.id === '2.4') {
    const excerpts = [...extra.matchAll(/(firstStorageFigure|createdRaidFigure)\.insertAdjacentHTML\("afterend", `([^`]+)`\)/g)];
    const ends = [...chapter.body.matchAll(/<figure class="figure-card storage-screen"[\s\S]*?<\/figure>/g)]
      .map(match => match.index + match[0].length);
    if (ends.length !== 8 || excerpts.length !== 2) throw new Error('Check RAID section supplements.');
    for (const [point, excerpt] of [[ends[6], excerpts[1]], [ends[0], excerpts[0]]]) {
      chapter.body = chapter.body.slice(0, point) + excerpt[2] + chapter.body.slice(point);
    }
  }
  if (chapter.level === 1) addChapterDirectory(chapter);
}
process.stdout.write(JSON.stringify(chapters.filter(chapter => chosen.has(chapter.id.split('.')[0]))));
