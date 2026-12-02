const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const html = fs.readFileSync(path.join(__dirname, 'index.html'), 'utf8');

test('page has a heading', () => {
  const heading = html.match(/<h1[^>]*>(.*?)<\/h1>/s);
  assert.ok(heading, 'expected an <h1> element');
  assert.ok(heading[1].trim().length > 0, 'heading text must not be empty');
});

test('page has a two-sentence bio', () => {
  const bio = html.match(/<p class="bio"[^>]*>(.*?)<\/p>/s);
  assert.ok(bio, 'expected a <p class="bio"> element');
  // shortcut: miscounts abbreviations like "e.g." as sentence breaks; upgrade to a real sentence splitter if the bio copy ever needs one.
  const sentences = bio[1].trim().split(/(?<=[.!?])\s+/).filter(Boolean);
  assert.equal(sentences.length, 2, `expected 2 sentences, got ${sentences.length}`);
});

test('page has a short list of links', () => {
  const list = html.match(/<ul class="links"[^>]*>(.*?)<\/ul>/s);
  assert.ok(list, 'expected a <ul class="links"> of links');
  const links = [...list[1].matchAll(/<a\s+href="([^"]*)"/g)].map((m) => m[1]);
  assert.equal(links.length, 3, `expected 3 links, got ${links.length}`);
  links.forEach((href) => assert.ok(href.length > 0, 'link href must not be empty'));
});

test('page links a stylesheet that exists on disk', () => {
  const link = html.match(/<link[^>]*rel="stylesheet"[^>]*>/);
  assert.ok(link, 'expected a <link rel="stylesheet">');
  const href = link[0].match(/href="([^"]+)"/);
  assert.ok(href, 'expected the stylesheet <link> to carry an href');
  const cssPath = path.join(__dirname, href[1]);
  assert.ok(fs.existsSync(cssPath), `expected ${href[1]} to exist on disk`);
});
