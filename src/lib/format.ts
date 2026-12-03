export const href = (path = "") =>
  `${import.meta.env.BASE_URL.replace(/\/?$/, "/")}${path.replace(/^\//, "")}`;
export const clean = (text: string) =>
  text.replace(/[🎉🔗✉☎\uFE0F]/gu, "").trim();
export const name = (text: string) =>
  text
    .replace(/,/g, " ")
    .trim()
    .split(/\s+/)
    .map((part) => part[0].toUpperCase() + part.slice(1))
    .join(" ");
export const caption = (text: string) =>
  text.replace(
    /\[(\d{4})\.(\d{1,2})\]/,
    (_, year, month) => `[${year}.${month.padStart(2, "0")}]`,
  );
export function splitCaption(text: string) {
  const normalized = caption(text).trim();
  const match = normalized.match(/^\[([^\]]+)\]\s*(.*)$/s);
  if (!match) return { date: "", title: normalized };
  return { date: match[1], title: match[2].trim() };
}
export const yearOf = (text: string) => text.match(/\[(\d{4})\./)?.[1] || "";
export const expandedNews = (items: string[]) =>
  items.flatMap((item) => item.split(/\n\s*(?=\[Conference\])/)).map(clean);

const NEWS_HIGHLIGHT_RE =
  /(AACL-IJCNLP 2026 Main Conference|AACL-IJCNLP 2026|oral and poster sessions|first paper was accepted|Applied Economics Letters \(SSCI\)|International Journal of Fuzzy System|Best Presentation award|Sogang University|CMES AI-Robotics|CMES Robotics|EY 한영 컨설팅|INF 컨설팅그룹|Finance & Future \(FNF\) 컨설팅|시큐센 금융 리스크 컨설턴트|\(주\)미르테크|정규직으로 취업|취업연계 6개월 인턴|한국 통계학회\(KSS\)|한국 인공지능학회\(KAIA\)|한국 지능시스템학회\(KIIS\)|한국 자료분석학회\(JKDAS\)|한국 자료분석학회|석사 학위 우수 논문상|우수 논문상|우수논문상|포스터 장려상|장려상|석사과정생연구장려금|AI의 신뢰성 및 안정성 1차 워크샵|기획세션 강연|박사과정으로 전환|신입생 \d+명이 입학|ISIS2022|ISIS2021|IFUZZY2022|IFUZZY2021|accept|게재)/g;

export function highlightNews(text: string) {
  const parts: { text: string; strong: boolean }[] = [];
  let last = 0;
  for (const match of text.matchAll(NEWS_HIGHLIGHT_RE)) {
    const idx = match.index ?? 0;
    if (idx > last) parts.push({ text: text.slice(last, idx), strong: false });
    parts.push({ text: match[0], strong: true });
    last = idx + match[0].length;
  }
  if (last < text.length) parts.push({ text: text.slice(last), strong: false });
  return parts;
}

export const isCelebrationTag = (tag: string) =>
  ["[Paper]", "[Employment]", "[Award]", "[Welcome]"].includes(tag);
export function publications(items: string[]) {
  const groups: {
    year: string;
    papers: { title: string; citation: string }[];
  }[] = [];
  for (const item of items) {
    const text = item.trim();
    if (/^·\d{4}$/.test(text)) groups.push({ year: text.slice(1), papers: [] });
    else if (/^\[\d+\]/.test(text)) {
      const [title, ...rest] = text.split(/\n\s*/);
      groups.at(-1)!.papers.push({ title, citation: rest.join("\n") });
    } else groups.at(-1)!.papers.at(-1)!.citation += text;
  }
  return groups;
}
