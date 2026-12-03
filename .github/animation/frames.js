const fs = require("node:fs/promises");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium } = require("playwright");

async function main() {
  const [html, outdir] = process.argv.slice(2);
  if (!html || !outdir) throw new Error("Usage: node frames.js <HTML file> <frame folder>");
  await fs.mkdir(outdir, { recursive: true });

  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 640 } });
    const url = pathToFileURL(path.resolve(html));
    for (const second of [0, 2, 3, 4, 5, 6, 8]) {
      url.hash = "t=" + second;
      await page.goto(url.href);
      await page.reload();
      await page.screenshot({ path: path.join(outdir, "animation-" + second + ".png") });
    }
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error.message);
  process.exitCode = 1;
});
