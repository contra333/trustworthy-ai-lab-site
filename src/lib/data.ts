import yaml from "js-yaml";

const sources = import.meta.glob("../data/*.yaml", {
  eager: true,
  query: "?raw",
  import: "default",
}) as Record<string, string>;

export function loadYaml<T>(name: string): T {
  if (!/^[a-z][a-z0-9_-]*$/.test(name)) throw new Error("Invalid data name");
  const source = sources[`../data/${name}.yaml`];
  if (source === undefined) throw new Error(`Missing data: ${name}`);
  return yaml.load(source) as T;
}
