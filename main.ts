// Entry program for "Send X to @hammsyyh_" (Node 22, standard library only).
// The entry is the public X post named in POST.json at the repository root.
// This program validates that address and copies POST.json to the output
// directory, where the house reads it and scores the post's public views.
// It writes the same bytes on every run and touches nothing outside the
// repository and the output directory.

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

const POST_URL_RE =
  /^https:\/\/(www\.|mobile\.)?(x\.com|twitter\.com)\/([A-Za-z0-9_]+\/status|i\/web\/status)\/\d+([?#].*)?$/;

function readPostUrl(): string {
  const raw = readFileSync(join(BOT_DIR, 'POST.json'), 'utf8');
  const parsed = JSON.parse(raw) as { url?: unknown };
  if (typeof parsed.url !== 'string' || parsed.url.includes('<') || !POST_URL_RE.test(parsed.url)) {
    throw new Error('POST.json must hold a real post address, not the starter placeholder');
  }
  return raw;
}

const postJson = readPostUrl();
mkdirSync(OUTPUT_DIR, { recursive: true });
writeFileSync(join(OUTPUT_DIR, 'POST.json'), postJson);
