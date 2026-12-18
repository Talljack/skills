#!/usr/bin/env node
/**
 * Zero-dependency README quality auditor for `product-readme-writer`.
 * Checks a repository's README.md (and optional README_zh.md) against:
 *   1. Broken relative file/image links
 *   2. Missing fenced code block language tags & copy-hostile `$ ` prefixes
 *   3. AI marketing buzzword slop (EN + ZH)
 *   4. Privacy leaks (local absolute paths like /Users/... or C:\Users\...)
 *   5. Above-the-fold conversion gate:
 *      - Restrained badges (1..6) or explicit download/demo CTA in top 40 lines
 *      - Real visual proof (<img>/<picture>/![]()) separated from code quick-start
 *      - Archetype-aware visual requirement (--archetype app|saas|ext requires real images)
 *   6. Wall-of-text paragraphs (>6 consecutive prose lines)
 *   7. License / footer presence
 *   8. Bilingual sync (README.md <-> README_zh.md switcher & H2 section parity)
 *
 * Usage:
 *   node scripts/audit-readme.mjs [repo-path] [--archetype auto|app|saas|cli|sdk|agent|ext|template]
 */

import fs from 'node:fs';
import path from 'node:path';

let targetArg = process.cwd();
let archetype = 'auto';

for (let i = 2; i < process.argv.length; i++) {
  const arg = process.argv[i];
  if (arg === '--archetype' && process.argv[i + 1]) {
    archetype = process.argv[++i].toLowerCase();
  } else if (arg.startsWith('--archetype=')) {
    archetype = arg.split('=')[1].toLowerCase();
  } else if (!arg.startsWith('--')) {
    targetArg = arg;
  }
}

const targetDir = path.resolve(targetArg);
const readmeEnPath = path.join(targetDir, 'README.md');
const readmeZhPath = path.join(targetDir, 'README_zh.md');

if (!fs.existsSync(readmeEnPath)) {
  console.error(`✗ No README.md found in ${targetDir}`);
  process.exit(1);
}

// Auto-detect visual-heavy archetypes from repo manifests when archetype === 'auto'
if (archetype === 'auto') {
  const hasIosOrMac =
    fs.existsSync(path.join(targetDir, 'project.yml')) ||
    fs.existsSync(path.join(targetDir, 'Info.plist')) ||
    fs.readdirSync(targetDir).some((f) => f.endsWith('.xcodeproj') || f.endsWith('.xcworkspace'));
  const hasWebApp =
    fs.existsSync(path.join(targetDir, 'next.config.js')) ||
    fs.existsSync(path.join(targetDir, 'next.config.mjs')) ||
    fs.existsSync(path.join(targetDir, 'next.config.ts'));
  const hasExtension = fs.existsSync(path.join(targetDir, 'manifest.json'));

  if (hasIosOrMac) archetype = 'app';
  else if (hasExtension) archetype = 'ext';
  else if (hasWebApp) archetype = 'saas';
  else archetype = 'general';
}

const VISUAL_REQUIRED_ARCHETYPES = new Set(['app', 'saas', 'ext']);

const AI_SLOP_PATTERNS = [
  { label: 'revolutionary', re: /\brevolutionary\b/gi },
  { label: 'next-gen / next-generation', re: /\bnext-gen(?:eration)?\b/gi },
  { label: 'seamlessly', re: /\bseamlessly\b/gi },
  { label: 'empower', re: /\bempower(?:s|ing|ed)?\b/gi },
  { label: 'game-changing', re: /\bgame-?chang(?:ing|er)\b/gi },
  { label: 'supercharge', re: /\bsupercharg(?:e|es|ing|ed)\b/gi },
  { label: 'all-in-one', re: /\ball-in-one\b/gi },
  { label: '赋能', re: /赋能/g },
  { label: '一站式', re: /一站式/g },
  { label: '颠覆性', re: /颠覆性/g },
  { label: '极致体验', re: /极致体验/g },
];

function stripCodeFences(text) {
  return text.replace(/```[\s\S]*?```/g, '');
}

function isBadgeImage(tagOrUrl) {
  return /img\.shields\.io|actions\/workflows\/[^"')]+\/badge\.svg|badge\.fury\.io|codecov\.io/i.test(
    tagOrUrl
  );
}

function countNonBadgeImages(text) {
  let count = 0;
  for (const m of text.matchAll(/!\[[^\]]*\]\(([^)\s]+)/g)) {
    if (!isBadgeImage(m[1])) count++;
  }
  for (const m of text.matchAll(/<img\b[^>]*src=["']([^"']+)["'][^>]*>/gi)) {
    if (!isBadgeImage(m[1])) count++;
  }
  return count;
}

function auditFile(filePath, fileName) {
  const raw = fs.readFileSync(filePath, 'utf8');
  const lines = raw.split(/\r?\n/);
  const errors = [];
  const warnings = [];
  const passes = [];

  const prose = stripCodeFences(raw);

  // 1. Check relative links & images
  const brokenLinks = [];
  const mdLinkRe = /!?\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g;
  const htmlSrcRe = /(?:src|srcset|href)=["']([^"']+)["']/g;

  const checkRelTarget = (target) => {
    if (
      !target ||
      target.startsWith('http://') ||
      target.startsWith('https://') ||
      target.startsWith('mailto:') ||
      target.startsWith('#') ||
      target.startsWith('data:')
    ) {
      return;
    }
    const clean = target.split('#')[0].split('?')[0].trim();
    if (!clean) return;
    const resolved = path.resolve(path.dirname(filePath), clean);
    if (!fs.existsSync(resolved)) {
      brokenLinks.push(clean);
    }
  };

  for (const m of prose.matchAll(mdLinkRe)) checkRelTarget(m[1]);
  for (const m of prose.matchAll(htmlSrcRe)) checkRelTarget(m[1]);

  if (brokenLinks.length > 0) {
    const unique = [...new Set(brokenLinks)];
    errors.push(`Broken relative link(s)/image(s): ${unique.join(', ')}`);
  } else {
    passes.push('All relative links & images resolve on disk');
  }

  // 2. Privacy leak check (local machine absolute paths)
  const localPathMatches = raw.match(/(?:\/Users\/[A-Za-z0-9._-]+|\/home\/[A-Za-z0-9._-]+|C:\\Users\\[A-Za-z0-9._-]+)/g);
  if (localPathMatches && localPathMatches.length > 0) {
    errors.push(`Local machine path leaked in README: ${[...new Set(localPathMatches)].join(', ')}`);
  }

  // 3. Fenced code blocks: language tag + `$ ` prefix trap
  let inFence = false;
  let fenceLang = '';
  let missingLangCount = 0;
  let dollarPrefixCount = 0;

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    const fenceMatch = line.match(/^```(.*)$/);
    if (fenceMatch) {
      if (!inFence) {
        inFence = true;
        fenceLang = fenceMatch[1].trim();
        if (!fenceLang) missingLangCount++;
      } else {
        inFence = false;
        fenceLang = '';
      }
      continue;
    }
    if (inFence && /^(bash|sh|zsh|shell|console)$/i.test(fenceLang)) {
      if (/^\s*\$\s+\S/.test(line)) {
        dollarPrefixCount++;
      }
    }
  }

  if (missingLangCount > 0) {
    warnings.push(`${missingLangCount} fenced code block(s) missing a language tag`);
  } else {
    passes.push('All fenced code blocks specify a language tag');
  }

  if (dollarPrefixCount > 0) {
    warnings.push(`${dollarPrefixCount} shell command line(s) include a leading "$ " prompt (hurts copy-paste)`);
  }

  // 4. AI buzzword slop check
  const slopHits = [];
  for (const { label, re } of AI_SLOP_PATTERNS) {
    const matches = prose.match(re);
    if (matches && matches.length > 0) {
      slopHits.push(`${label} (${matches.length})`);
    }
  }
  if (slopHits.length > 0) {
    warnings.push(`AI/marketing buzzwords detected: ${slopHits.join(', ')}`);
  } else {
    passes.push('Zero AI marketing buzzwords detected');
  }

  // 5. Above-the-fold conversion gate (badges/CTA + real visual proof separated from code)
  const top40 = lines.slice(0, 40).join('\n');
  const top60 = lines.slice(0, 60).join('\n');
  const badgeMatches = top40.match(/img\.shields\.io|actions\/workflows\/[^"')]+\/badge\.svg/g) || [];
  const hasTopCtaLink = /https?:\/\/|\[[^\]]+\]\(\.?\/[^)]+\)/i.test(top40);

  if (badgeMatches.length > 6) {
    warnings.push(`Above-the-fold badge bloat: ${badgeMatches.length} badges in top 40 lines (recommend <= 6)`);
  } else if (badgeMatches.length > 0) {
    passes.push(`Restrained badge count (${badgeMatches.length} <= 6)`);
  } else if (!hasTopCtaLink) {
    warnings.push('Above-the-fold hero lacks badges or primary download/demo CTA links in top 40 lines');
  }

  const realImagesInTop60 = countNonBadgeImages(top60);
  const realImagesTotal = countNonBadgeImages(prose);
  const hasCodeInTop60 = /```/.test(top60);

  if (VISUAL_REQUIRED_ARCHETYPES.has(archetype)) {
    if (realImagesInTop60 > 0) {
      passes.push(`Real product visual(s) in top 60 lines (${realImagesInTop60} image(s))`);
    } else if (realImagesTotal > 0) {
      warnings.push(`Archetype "${archetype}": screenshots exist (${realImagesTotal}) but none appear above the fold (top 60 lines)`);
    } else {
      warnings.push(`Archetype "${archetype}": no real product screenshots, GIF, or hero SVG found`);
    }
  } else if (realImagesInTop60 > 0 || hasCodeInTop60) {
    passes.push(
      realImagesInTop60 > 0
        ? `Visual proof appears in top 60 lines (${realImagesInTop60} image(s))`
        : 'Executable quick-start code appears in top 60 lines'
    );
  } else {
    warnings.push('No visual proof (screenshot/SVG/GIF) or quick-start code found in top 60 lines');
  }

  // 6. Wall-of-text paragraphs (>6 consecutive plain prose lines)
  let proseStreak = 0;
  let wallCount = 0;
  let fenceState = false;
  for (const line of lines) {
    if (/^```/.test(line)) {
      fenceState = !fenceState;
      proseStreak = 0;
      continue;
    }
    if (fenceState) continue;
    const trimmed = line.trim();
    const isStructural = !trimmed || /^([#>*\-+]|\d+\.|\||<|!\[)/.test(trimmed);
    if (isStructural) {
      if (proseStreak > 6) wallCount++;
      proseStreak = 0;
    } else {
      proseStreak++;
    }
  }
  if (proseStreak > 6) wallCount++;
  if (wallCount > 0) {
    warnings.push(`${wallCount} wall-of-text paragraph(s) (>6 consecutive lines without break)`);
  } else {
    passes.push('Clean paragraph rhythm (no walls of text)');
  }

  // 7. License / Footer check
  if (!/license|all rights reserved|开源协议|版权协议|协议/i.test(prose)) {
    warnings.push('No License section or mention found');
  }

  const h2Count = lines.filter((l) => /^##\s+/.test(l)).length;
  const score = Math.max(0, 100 - errors.length * 20 - warnings.length * 10);

  return { fileName, score, errors, warnings, passes, h2Count, raw };
}

const results = [auditFile(readmeEnPath, 'README.md')];

if (fs.existsSync(readmeZhPath)) {
  const zhRes = auditFile(readmeZhPath, 'README_zh.md');
  results.push(zhRes);

  const enRes = results[0];
  if (!enRes.raw.includes('README_zh.md')) {
    enRes.warnings.push('README.md is missing a language switcher link to README_zh.md');
    enRes.score = Math.max(0, enRes.score - 10);
  }
  if (!zhRes.raw.includes('README.md')) {
    zhRes.warnings.push('README_zh.md is missing a language switcher link to README.md');
    zhRes.score = Math.max(0, zhRes.score - 10);
  }
  if (Math.abs(enRes.h2Count - zhRes.h2Count) > 1) {
    zhRes.warnings.push(
      `H2 section drift between README.md (${enRes.h2Count}) and README_zh.md (${zhRes.h2Count})`
    );
    zhRes.score = Math.max(0, zhRes.score - 10);
  }
}

let hasErrors = false;
console.log(`\nREADME Audit Report — ${targetDir} [archetype: ${archetype}]\n`);

for (const r of results) {
  console.log(`=== ${r.fileName} (Score: ${r.score}/100) ===`);
  for (const p of r.passes) console.log(`  ✓ ${p}`);
  for (const w of r.warnings) console.log(`  ⚠ ${w}`);
  for (const e of r.errors) {
    hasErrors = true;
    console.log(`  ✗ ${e}`);
  }
  console.log('');
}

process.exit(hasErrors ? 1 : 0);
