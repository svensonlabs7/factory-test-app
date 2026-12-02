import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const __dirname = dirname(fileURLToPath(import.meta.url));
const html = readFileSync(join(__dirname, 'index.html'), 'utf8');

test('page has a heading', () => {
  assert.match(html, /<h1[^>]*>[^<]+<\/h1>/);
});

test('page has a two-sentence bio', () => {
  const bio = html.match(/<p id="bio"[^>]*>([\s\S]*?)<\/p>/);
  assert.ok(bio, 'expected a #bio paragraph');
  const sentences = bio[1].replace(/\s+/g, ' ').trim().split(/(?<=[.!?])\s+/).filter(Boolean);
  assert.equal(sentences.length, 2, `expected 2 sentences, got ${sentences.length}`);
});

test('page has a short list of links', () => {
  const links = html.match(/<ul id="links"[^>]*>([\s\S]*?)<\/ul>/);
  assert.ok(links, 'expected a #links list');
  const hrefs = [...links[1].matchAll(/<a\s+href="([^"]+)"/g)].map((m) => m[1]);
  assert.ok(hrefs.length >= 2 && hrefs.length <= 6, `expected a short link list, got ${hrefs.length}`);
});

test('page links its stylesheet', () => {
  assert.match(html, /<link[^>]*rel="stylesheet"[^>]*href="styles\.css"/);
});
