// Fotografa cada peça gerada por pecas.py: feed -> ../posts, stories -> ../stories
// Uso: node render.js [nome-da-peça ...]
const {chromium} = require('playwright'); const path = require('path'); const fs = require('fs');
const dir = path.join(__dirname, 'html');
const lista = JSON.parse(fs.readFileSync(path.join(dir, 'lista.json')));
const filtro = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  for (const p of lista) {
    if (filtro.length && !filtro.includes(p.nome)) continue;
    const h = p.story ? 1920 : 1350;
    const pg = await b.newPage({viewport: {width: 1080, height: h}, deviceScaleFactor: 1});
    await pg.goto('file://' + path.join(dir, p.nome + '.html'), {waitUntil: 'networkidle'});
    await pg.evaluate(() => document.fonts.ready);
    const out = path.join(__dirname, '..', p.story ? 'stories' : 'posts', p.nome + '.jpg');
    await pg.screenshot({path: out, type: 'jpeg', quality: 93});
    await pg.close(); console.log('ok', p.nome);
  }
  await b.close();
})();
