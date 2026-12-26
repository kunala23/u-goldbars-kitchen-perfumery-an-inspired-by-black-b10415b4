# Kitchen Perfumery: An Inspired-by Black Opium Recipe

[![License: MIT](https://img.shields.io/github/license/kunala23/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/kunala23/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)](https://github.com/kunala23/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/commits)
[![Repo size](https://img.shields.io/github/repo-size/kunala23/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)](https://github.com/kunala23/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

A tiny Python program built for make.fun's "Kitchen Perfumery: An
Inspired-by Black Opium Recipe" competition. It writes one short
recipe — at most 1000 characters — for a 28 g small batch of homemade
perfume inspired by Black Opium's publicly known notes (black coffee,
vanilla, jasmine, orange blossom, pear, pink pepper, patchouli,
cedar), not any proprietary formula, to `/output/entry.txt`. The
recipe gives grams per ingredient, mixing steps, maceration and curing
time, and patch-test safety notes, keeping the coffee dark and bitter
against the vanilla so the blend reads as a deep gourmand.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Python 3 standard library only; no network, no input files, and the
output is identical on every run. If `/output` is not writable, the
program falls back to `./output/entry.txt`.

## Status

Build-only, not submitted.
