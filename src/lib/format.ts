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
