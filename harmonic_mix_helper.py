#!/usr/bin/env python3
"""
Harmonic Mix Helper
A simple CLI tool to check musical key compatibility using the Camelot Wheel.
Perfect for DJs and producers planning harmonic mixes.
"""

import argparse
import sys
from typing import Dict, List, Tuple, Optional

# Camelot Wheel mapping: number -> (A=minor, B=major)
CAMELOT_WHEEL: Dict[int, Dict[str, str]] = {
    1: {"A": "Ab minor", "B": "B major"},
    2: {"A": "Eb minor", "B": "F# major"},
    3: {"A": "Bb minor", "B": "Db major"},
    4: {"A": "F minor", "B": "Ab major"},
    5: {"A": "C minor", "B": "Eb major"},
    6: {"A": "G minor", "B": "Bb major"},
    7: {"A": "D minor", "B": "F major"},
    8: {"A": "A minor", "B": "C major"},
    9: {"A": "E minor", "B": "G major"},
    10: {"A": "B minor", "B": "D major"},
    11: {"A": "F# minor", "B": "A major"},
    12: {"A": "Db minor", "B": "E major"},
}

# Reverse lookup: key name -> (number, letter)
KEY_TO_CAMELOT: Dict[str, Tuple[int, str]] = {}
for num, letters in CAMELOT_WHEEL.items():
    for letter, name in letters.items():
        KEY_TO_CAMELOT[name.lower()] = (num, letter)
        KEY_TO_CAMELOT[f"{num}{letter}".lower()] = (num, letter)
        # Common aliases
        if " minor" in name:
            KEY_TO_CAMELOT[name.replace(" minor", "m").lower()] = (num, letter)
        if " major" in name:
            KEY_TO_CAMELOT[name.replace(" major", "").lower()] = (num, letter)


def normalize_key(key: str) -> Optional[Tuple[int, str]]:
    """Normalize input key to (camelot_number, letter)."""
    key = key.strip().lower().replace("#", "#").replace("b", "b")
    # Handle formats like 8A, 8a, A minor, Am, etc.
    if key in KEY_TO_CAMELOT:
        return KEY_TO_CAMELOT[key]
    
    # Try common variations
    variations = [
        key,
        key.replace(" ", ""),
        key + " minor" if not key.endswith(("m", "minor", "major")) else key,
        key + " major" if len(key) <= 3 and not any(x in key for x in ["m", "minor"]) else key,
    ]
    for var in variations:
        if var in KEY_TO_CAMELOT:
            return KEY_TO_CAMELOT[var]
    return None


def get_compatible_keys(num: int, letter: str) -> List[Tuple[str, str, str]]:
    """
    Return list of compatible keys as (camelot_code, key_name, reason).
    Compatibility rules (Camelot Wheel):
    - Same key
    - Relative major/minor (same number, opposite letter)
    - Adjacent numbers (±1), same letter
    - Energy boost/drop (adjacent number, opposite letter) - optional but useful
    """
    compatibles = []
    
    # Same key
    name = CAMELOT_WHEEL[num][letter]
    code = f"{num}{letter}"
    compatibles.append((code, name, "Perfect match"))
    
    # Relative major/minor
    opposite = "B" if letter == "A" else "A"
    rel_name = CAMELOT_WHEEL[num][opposite]
    rel_code = f"{num}{opposite}"
    compatibles.append((rel_code, rel_name, "Relative major/minor"))
    
    # Adjacent same letter (±1)
    for delta in (-1, 1):
        adj_num = ((num - 1 + delta) % 12) + 1
        adj_name = CAMELOT_WHEEL[adj_num][letter]
        adj_code = f"{adj_num}{letter}"
        direction = "energy boost" if delta == 1 else "energy drop"
        compatibles.append((adj_code, adj_name, f"Adjacent ({direction})"))
    
    # Adjacent opposite letter (common DJ technique)
    for delta in (-1, 1):
        adj_num = ((num - 1 + delta) % 12) + 1
        adj_opp = CAMELOT_WHEEL[adj_num][opposite]
        adj_opp_code = f"{adj_num}{opposite}"
        compatibles.append((adj_opp_code, adj_opp, "Adjacent relative"))
    
    # Deduplicate while preserving order
    seen = set()
    unique = []
    for item in compatibles:
        if item[0] not in seen:
            seen.add(item[0])
            unique.append(item)
    return unique


def check_compatibility(key1: str, key2: str) -> Tuple[bool, str, List]:
    """Check if two keys are harmonically compatible."""
    n1 = normalize_key(key1)
    n2 = normalize_key(key2)
    
    if not n1:
        return False, f"Could not recognize key: '{key1}'", []
    if not n2:
        return False, f"Could not recognize key: '{key2}'", []
    
    num1, let1 = n1
    num2, let2 = n2
    
    code1 = f"{num1}{let1}"
    code2 = f"{num2}{let2}"
    name1 = CAMELOT_WHEEL[num1][let1]
    name2 = CAMELOT_WHEEL[num2][let2]
    
    if (num1, let1) == (num2, let2):
        return True, f"Perfect match: {code1} ({name1})", get_compatible_keys(num1, let1)
    
    # Same number, different letter
    if num1 == num2 and let1 != let2:
        return True, f"Relative major/minor: {code1} ({name1}) ↔ {code2} ({name2})", get_compatible_keys(num1, let1)
    
    # Adjacent numbers, same letter
    diff = min(abs(num1 - num2), 12 - abs(num1 - num2))
    if diff == 1 and let1 == let2:
        direction = "boost" if (num2 - num1) % 12 == 1 else "drop"
        return True, f"Adjacent keys (energy {direction}): {code1} ({name1}) ↔ {code2} ({name2})", get_compatible_keys(num1, let1)
    
    # Adjacent numbers, opposite letter
    if diff == 1 and let1 != let2:
        return True, f"Adjacent relative: {code1} ({name1}) ↔ {code2} ({name2})", get_compatible_keys(num1, let1)
    
    return False, f"Not directly compatible: {code1} ({name1}) and {code2} ({name2})", get_compatible_keys(num1, let1)


def suggest_keys(key: str) -> None:
    """Print compatible keys for a given key."""
    norm = normalize_key(key)
    if not norm:
        print(f"❌ Could not recognize key: '{key}'")
        print("   Try formats like: 8A, Am, A minor, C major, 5B, etc.")
        return
    
    num, letter = norm
    code = f"{num}{letter}"
    name = CAMELOT_WHEEL[num][letter]
    
    print(f"\n🎵 Key: {code} — {name}")
    print("─" * 50)
    print("Compatible keys for harmonic mixing:\n")
    
    for code_c, name_c, reason in get_compatible_keys(num, letter):
        marker = "★" if code_c == code else "•"
        print(f"  {marker} {code_c:4}  {name_c:15}  ({reason})")


def main():
    parser = argparse.ArgumentParser(
        description="Harmonic Mix Helper — Check key compatibility using the Camelot Wheel",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s check 8A 9A
  %(prog)s check "A minor" "C major"
  %(prog)s suggest 8A
  %(prog)s suggest "F# minor"
        """
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # check command
    check_parser = subparsers.add_parser("check", help="Check compatibility between two keys")
    check_parser.add_argument("key1", help="First key (e.g. 8A, Am, A minor)")
    check_parser.add_argument("key2", help="Second key")
    
    # suggest command
    suggest_parser = subparsers.add_parser("suggest", help="Suggest compatible keys for a given key")
    suggest_parser.add_argument("key", help="Key to analyze")
    
    args = parser.parse_args()
    
    if args.command == "check":
        compatible, message, suggestions = check_compatibility(args.key1, args.key2)
        status = "✅ Compatible" if compatible else "⚠️  Not ideal"
        print(f"\n{status}")
        print(message)
        if not compatible and suggestions:
            print("\nSuggestions for the first key:")
            for code_c, name_c, reason in suggestions[:6]:
                print(f"  • {code_c}  {name_c}  ({reason})")
    
    elif args.command == "suggest":
        suggest_keys(args.key)


if __name__ == "__main__":
    main()
