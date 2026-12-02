import type { ImageMetadata } from "astro";
const images = import.meta.glob<{ default: ImageMetadata }>(
  "../assets/photos/*",
  { eager: true },
);
export function photo(path: string): ImageMetadata {
  const image = images[`../assets/photos/${path.split("/").at(-1)}`];
  if (!image) throw new Error("Missing photograph");
  return image.default;
}
