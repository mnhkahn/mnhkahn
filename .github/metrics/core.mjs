import { readFileSync } from "node:fs";
import render from "./upstream.mjs";

// Supply the complete public inventory before Classic computes totals and charts.
export default async function (page, options, dependencies) {
  const repositories = JSON.parse(readFileSync(new URL("./public-repositories.json", import.meta.url), "utf8"));
  options.data.user.repositories.nodes = repositories;
  options.data.user.repositories.totalCount = repositories.length;
  return render(page, options, dependencies);
}
