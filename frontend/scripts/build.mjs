import { mkdirSync, writeFileSync } from "node:fs";
import { formatMoney } from "../src/money.js";

mkdirSync("dist", { recursive: true });
const manifest = {
  app: "orderflow-web",
  sample: formatMoney(12345),
};
writeFileSync("dist/manifest.json", JSON.stringify(manifest, null, 2) + "\n");
