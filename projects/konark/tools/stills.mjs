// node stills.mjs <outdir> t1 t2 ...   (run with cwd = engine root)
import fs from "node:fs"; import path from "node:path";
const ENGINE = "/root/.cache/doorlessai/explainer-video";
const { startStaticServer } = await import(ENGINE + "/core/render/server.mjs");
const { launchHeadlessBrowser } = await import(ENGINE + "/core/render/browser.mjs");
const [out, ...ts] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
const srv = await startStaticServer({ rootDir: ENGINE });
const browser = await launchHeadlessBrowser();
const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 } });
const page = await ctx.newPage();
page.on("console", m => { if (m.type() === "error" || m.type() === "warning") console.log("[page]", m.text().slice(0, 300)); });
page.on("pageerror", e => console.log("[pageerror]", e.message));
await page.goto(`${srv.baseUrl}/films/konark/index.html?aspect=9:16&capture=1`, { waitUntil: "networkidle", timeout: 60000 });
await page.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
for (const t of ts) {
  const t0 = Date.now();
  await page.evaluate((s) => window.seekTo(s), Number(t));
  await page.waitForTimeout(60);
  const file = path.join(out, `k_${String(Number(t).toFixed(2)).padStart(6, "0")}.jpg`);
  await page.screenshot({ path: file, type: "jpeg", quality: 88 });
  console.log(file, Date.now() - t0, "ms");
}
await browser.close(); await srv.close();
