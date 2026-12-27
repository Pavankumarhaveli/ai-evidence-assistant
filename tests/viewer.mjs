// Smoke test the generated page's own JavaScript and all record switches in CI.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import vm from "node:vm";

const html = readFileSync(process.argv[2], "utf8");
const entries = new Map();
class Element {
  children = [];
  append(...nodes) { this.children.push(...nodes); }
  setAttribute(key, val) { this[key] = val; }
  replaceChildren(...nodes) {
    this.children = nodes;
    this.value = nodes[0]?.value;
  }
}
class Option {
  constructor(text, value) { this.text = text; this.value = value; }
}
const document = {
  getElementById: id => entries.get(id),
  createElement: () => new Element(),
};
for (const [, id] of html.matchAll(/ id="([^"]+)"/g)) entries.set(id, new Element());
entries.get("payload").textContent = html.split('type="application/json">')[1].split('</script>')[0];
vm.runInNewContext(html.split("<script>")[1].split("</script>")[0], {document, Option});
const data = JSON.parse(entries.get("payload").textContent);
const buttons = entries.get("cases").children;
assert.equal(buttons.length, data.cases.length);
let checks = 0;
for (const button of buttons) {
  button.onclick();
  const snapshot = data.cases.find(c => c.id === button.value);
  const select = entries.get("omit");
  assert.equal(select.value, "all");
  assert.equal(select.children.length, snapshot.sources.length + 1);
  for (const opt of select.children) {
    select.value = opt.value;
    select.onchange();
    const views = snapshot.views[opt.value];
    assert.equal(entries.get("drafts").innerHTML, views.rules + views.assisted);
    assert.equal(entries.get("raw").innerHTML, views.model);
    assert.equal(entries.get("sources").children.length, snapshot.sources.length);
    assert.equal(entries.get("flag").textContent.includes("unscored"), opt.value !== "all");
    checks++;
  }
}
console.log("Viewer states verified", checks);
