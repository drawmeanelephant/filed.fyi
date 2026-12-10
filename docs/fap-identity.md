# FAP identity

Usage rules for the Filed Ambassador Program seal, certificate, and social card. The public charter is `content/reference/fref-0955-fap.md` (`reference/FREF-0955-FAP`). This note is an operational reference for ambassadors and maintainers; it creates no review body and no recurring work.

The citation is **FAP**. Do not expand or explain it.

## 1. Device

The device is a restrained rectangular filing seal: `FAP` above a ruled accession line, framed by `FILED & FORGOTTEN` and `AMBASSADOR`. A small vermilion lozenge sits below the accession line. The geometry is deliberately plain: two rectangular rules, two accent rules, and one ruled pair beneath the letters.

The seal signifies an entered affiliation. It does not verify legal identity, confer institutional accreditation, or grant permission to act for the archive. It is not a signature, watermark, security feature, or proof of authorship.

## 2. Files

All files live in `content/reference/fref-0955-fap.assets/` and publish beneath `reference/FREF-0955-FAP.assets/`.

| File | Use | Text equivalent |
|---|---|---|
| `fap-seal.svg` | Light seal, scalable master | FAP above a ruled accession line, framed by FILED & FORGOTTEN and AMBASSADOR; ink on archive paper with vermilion rules. |
| `fap-seal-dark.svg` | Dark seal, scalable master | Same geometry; paper-coloured lettering and rules on archive ink with a lightened vermilion rule. |
| `fap-seal-1024.png` | Light seal, 1024 × 1024 raster | Same as the light SVG. |
| `fap-seal-dark-1024.png` | Dark seal, 1024 × 1024 raster | Same as the dark SVG. |
| `fap-social-card.svg` | Social card master, 1200 × 630 | Light seal beside FILED AMBASSADOR PROGRAM and "Recognition entered in the roll. No duties attached." |
| `fap-social-card.png` | Social card raster, 1200 × 630 | Same as the social SVG. |
| `fap-certificate-template.svg` | Editable landscape certificate, 1600 × 1131 | Certificate of affiliation with bracketed name, tier, and appointment year. |

The `.svg` files contain no scripts, external fonts, remote images, or network references. They may be opened in a text editor or vector application and edited directly. The PNG files are flat raster renderings.

## 3. Colour

Colours are the Cantilever tokens. Do not substitute brighter or more saturated values.

| Role | Light seal | Dark seal | Cantilever token |
|---|---|---|---|
| Ground | `#f4f0e7` | `#1f2824` | `--paper` / `--ink` |
| Primary lettering and rules | `#1f2824` | `#f4f0e7` | `--ink` / `--paper` |
| Accent rules and lozenge | `#b24d35` | `#d67a60` | `--accent`; dark uses a lightened accent for contrast |
| Secondary text, social card only | `#46514a` | — | `--ink-soft` |
| Divider, social card only | `#ddd8cd` | — | `--line` |

The dark accent `#d67a60` is a rendering adjustment, not a new theme token. It keeps the vermilion device visible on ink. Do not use `--accent-strong` (`#8e3828`) as the seal accent on dark grounds.

For accessibility, use the light seal on light grounds and the dark seal on dark grounds. Do not place the light seal on paper-coloured text panels where its outer rule disappears, and do not invert the whole image. The SVG `title` and `desc` elements supply a short text equivalent; surrounding Markdown must repeat the meaning when the image conveys information not already in the text.

## 4. Typography

The masters name the Cantilever families first and then system fallbacks:

- `FAP`: `Crimson Pro`, `Iowan Old Style`, `Palatino Linotype`, Georgia, serif, 600.
- `FILED & FORGOTTEN` and `AMBASSADOR`: `Plus Jakarta Sans`, `Helvetica Neue`, Arial, sans-serif, 600, with wide tracking.
- Registry lines: `IBM Plex Mono`, `SFMono-Regular`, Menlo, monospace.

No font file is embedded. A renderer without the named families uses the fallbacks. Do not convert the live text to outlines in the editable certificate master; the text is intended to remain replaceable.

## 5. Clear space

Keep clear space on every side equal to at least one quarter of the seal width. No lettering, border, photograph, or other mark may enter that space. For the square seal, the clear space is 128 units on a 512-unit canvas.

The seal already includes its own ground. Do not crop away the outer rule or place the device inside another bordered frame.

## 6. Minimum size

- Light and dark SVG seals: 48 px square for digital use. Below 48 px, use the letters `FAP` as text rather than the seal.
- PNG seals: 128 px square. Do not upscale the PNG beyond 1024 px; use the SVG instead.
- Social card: use the 1200 × 630 PNG as supplied. Do not recompress it through a service that strips colour or adds a watermark.
- Certificate template: the master is A4 landscape ratio at 1600 × 1131 px. It may be printed at A4 or reduced to 50 percent without editing the layout. Below 50 percent, re-enter the text in a larger size rather than scaling the whole sheet.

## 7. Backgrounds

Use the light seal on `--paper`, `--surface`, white, or other pale neutral grounds. Use the dark seal on `--ink`, black, or other dark neutral grounds. Do not place the seal over photographs, patterns, gradients, or text. Do not add shadows, bevels, glows, embossing, or a circular crop.

## 8. Certificate fields

The certificate master contains exactly three editable fields:

| Field | Replace with |
|---|---|
| `[NAME]` | The citation name shown on the current roster; a pseudonym is valid. |
| `[TIER]` | `Fellow`, `Senior Fellow`, or `Distinguished Fellow`, exactly as entered. |
| `[YYYY]` | The four-digit appointment year shown on the roster. |

No separate certificate date is required. No signature, countersignature, serial number, QR code, or verification URL is required. The certificate is a self-service rendering of the public roster citation, not a credential issued by an external authority. Do not add a real person's name to the template before that person has been appointed.

## 9. Misuse

Do not:

- alter the proportions, rotate, skew, outline, recolour, or rearrange the seal;
- replace `FAP` with a tier initial, a personal monogram, or an expansion;
- add ribbons, stars, laurel, crowns, chain links, or extra seals;
- imply verification, accreditation, employment, endorsement, authority, or exclusivity;
- use the mark on merchandise offered for sale, or in a context suggesting payment;
- use the current honorific after withdrawal or removal, or use the emeritus citation as a current one;
- add an animation, hover effect, or interactive behaviour to the seal.

## 10. Text-only affiliation

The assets are optional. An ambassador may always use plain text instead:

```text
Fellow of the Filed Ambassador Program, appointed 2026.
Senior Fellow of the Filed Ambassador Program, appointed 2026.
Distinguished Fellow of the Filed Ambassador Program, appointed 2026.
```

Withdrawal and removal end current honorific use. A preserved emeritus citation is historical and must be labelled `Emeritus`.
