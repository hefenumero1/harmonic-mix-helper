# Harmonic Mix Helper

A simple, zero-dependency Python CLI for checking musical key compatibility using the **Camelot Wheel**. Ideal for DJs and producers who want clean harmonic transitions.

## Features

- Check if two keys mix well together
- Get a full list of compatible keys for any given key
- Supports common notations: `8A`, `Am`, `A minor`, `C major`, `5B`, etc.
- Clear, readable output
- No external dependencies

## Installation

```bash
# Clone the repository
git clone https://github.com/hefenumero1/harmonic-mix-helper.git
cd harmonic-mix-helper

# Make it executable (optional)
chmod +x harmonic_mix_helper.py

# Run directly
python3 harmonic_mix_helper.py --help
```

Or just copy the single file anywhere and run it.

## Usage

### Check compatibility between two keys

```bash
python3 harmonic_mix_helper.py check 8A 9A
python3 harmonic_mix_helper.py check "A minor" "C major"
python3 harmonic_mix_helper.py check 5B 6B
```

### Get compatible key suggestions

```bash
python3 harmonic_mix_helper.py suggest 8A
python3 harmonic_mix_helper.py suggest "F# minor"
python3 harmonic_mix_helper.py suggest 12B
```

## Camelot Wheel Quick Reference

| Code | Minor (A)     | Major (B)     |
|------|---------------|---------------|
| 1A/1B| Ab minor      | B major       |
| 2A/2B| Eb minor      | F# major      |
| 3A/3B| Bb minor      | Db major      |
| 4A/4B| F minor       | Ab major      |
| 5A/5B| C minor       | Eb major      |
| 6A/6B| G minor       | Bb major      |
| 7A/7B| D minor       | F major       |
| 8A/8B| A minor       | C major       |
| 9A/9B| E minor       | G major       |
| 10A/10B| B minor    | D major       |
| 11A/11B| F# minor   | A major       |
| 12A/12B| Db minor   | E major       |

## Compatibility Rules

The tool considers the following as harmonically compatible:

1. **Same key** — Perfect match
2. **Relative major/minor** — Same Camelot number, opposite letter (e.g. 8A ↔ 8B)
3. **Adjacent keys** — ±1 number, same letter (energy boost or drop)
4. **Adjacent relative** — ±1 number, opposite letter

## Examples

```bash
$ python3 harmonic_mix_helper.py check 8A 8B
✅ Compatible
Relative major/minor: 8A (A minor) ↔ 8B (C major)

$ python3 harmonic_mix_helper.py suggest 9A
🎵 Key: 9A — E minor
Compatible keys for harmonic mixing:
  ★ 9A   E minor         (Perfect match)
  • 9B   G major         (Relative major/minor)
  • 8A   A minor         (Adjacent (energy drop))
  • 10A  B minor         (Adjacent (energy boost))
  • 8B   C major         (Adjacent relative)
  • 10B  D major         (Adjacent relative)
```

## Why Camelot?

The Camelot Wheel (used by Mixed In Key and many DJs) makes harmonic mixing visual and simple. Adjacent numbers and relative major/minor keys almost always sound smooth together.

## License

MIT

## Contributing

Issues and pull requests are welcome. This is a small, focused tool — keep suggestions practical.
