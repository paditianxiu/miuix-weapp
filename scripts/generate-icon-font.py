# Copyright 2026, compose-miuix-ui contributors
# SPDX-License-Identifier: Apache-2.0
# Adapted from Miuix SymbolOutline.kt to build a default-weight TrueType font.

"""Build the bundled Icon font from a local checkout of compose-miuix-ui."""

import argparse
import base64
import io
import re
from array import array
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphCoordinates
from fontTools.ttLib.tables.ttProgram import Program

SYMBOL_ROOT = Path('miuix-icons-symbol/src/commonMain/kotlin/top/yukonga/miuix/kmp/icon/symbol')
OUTPUT = Path(__file__).resolve().parents[1] / 'src/components/miuix-icon'
ALPHABET = "!#%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[]^_`abcdefghijklmnopqrstuvwxyz{|}~"
ALIASES = {'close': 'close-1', 'home': 'home-screen'}
SYMBOL_DECLARATION = re.compile(r'^val MiuixIcons\.Symbol\.([A-Za-z][A-Za-z0-9]*): VariableSymbol\b', re.MULTILINE)
ASCENT = 1040
DESCENT = -290
EM = ASCENT - DESCENT


def to_icon_name(symbol_name):
    name = re.sub(r'([A-Z])([A-Z][a-z])', r'\1-\2', symbol_name)
    name = re.sub(r'([a-z0-9])([A-Z])', r'\1-\2', name)
    return re.sub(r'([a-zA-Z])([0-9])', r'\1-\2', name).lower()


def read_symbols(upstream):
    symbols = {}
    for file in sorted((upstream / SYMBOL_ROOT).glob('*.kt')):
        source = file.read_text(encoding='utf-8')
        match = SYMBOL_DECLARATION.search(source)
        if match is None:
            continue
        name = to_icon_name(match[1])
        if name in symbols:
            raise ValueError(f'Duplicate icon name {name!r} in {file}')
        try:
            symbols[name] = read_symbol(source)
        except (AttributeError, IndexError, TypeError, ValueError) as error:
            raise ValueError(f'Invalid symbol outline in {file}') from error
    if not symbols:
        raise ValueError(f'No MiuixIcons.Symbol definitions found in {upstream / SYMBOL_ROOT}')
    if len(symbols) > 0x1900:
        raise ValueError('Too many symbols for the BMP Private Use Area')
    return symbols


def decode_base91(value):
    result = bytearray()
    pending = None
    bits = buffer = 0
    for char in value:
        digit = ALPHABET.index(char)
        if pending is None:
            pending = digit
            continue
        packed = pending + 91 * digit
        buffer |= packed << bits
        bits += 13 if (packed & 8191) > 88 else 14
        while bits >= 8:
            result.append(buffer & 255)
            buffer >>= 8
            bits -= 8
        pending = None
    if pending is not None:
        result.append((buffer | (pending << bits)) & 255)
    return result


def read_symbol(source):
    def metric(name, default):
        match = re.search(rf'\b{name} = (-?\d+),', source)
        return int(match[1]) if match else default

    encoded = re.search(r'\bencodedData = "([^"]+)"', source)[1]
    data = decode_base91(encoded)
    offset = 0

    def read_unsigned():
        nonlocal offset
        value = shift = 0
        while True:
            byte = data[offset]
            offset += 1
            value |= (byte & 127) << shift
            if byte < 128:
                return value
            shift += 7

    def read_signed():
        value = read_unsigned()
        return (value >> 1) ^ -(value & 1)

    contour_count = read_unsigned()
    point_count = read_unsigned()
    end_points = []
    end = -1
    for _ in range(contour_count):
        end += read_unsigned()
        end_points.append(end)
    if end != point_count - 1:
        raise ValueError('Invalid contour end points')

    flags = array('B', ((data[offset + i // 8] >> (i % 8)) & 1 for i in range(point_count)))
    offset += (point_count + 7) // 8
    ascent = metric('ascent', ASCENT)
    height = ascent - metric('descent', DESCENT)
    width = metric('advanceWidth', height)
    scale = EM / max(width, height)
    left = (EM - width * scale) / 2
    top = ASCENT - (EM - height * scale) / 2

    points = []
    x = y = 0
    for _ in range(point_count):
        x += read_signed()
        y += read_signed()
        points.append((round(left + x * scale), round(top + (y - ascent) * scale)))

    glyph = Glyph()
    glyph.numberOfContours = contour_count
    glyph.endPtsOfContours = end_points
    glyph.coordinates = GlyphCoordinates(points)
    glyph.flags = flags
    glyph.program = Program()
    glyph.program.fromBytecode([])
    color_match = re.search(r'\bdefaultColor = Color\(0xFF([0-9A-Fa-f]{6})\)', source)
    return glyph, f'#{color_match[1].lower()}' if color_match else None


def generate(upstream):
    mapping = {}
    glyphs = {'.notdef': Glyph(), 'space': Glyph()}
    colors = {}
    symbols = read_symbols(upstream)
    for code_point, name in enumerate(sorted(symbols), start=0xE000):
        glyph, color = symbols[name]
        mapping[name] = code_point
        glyphs[name] = glyph
        if color:
            colors[name] = color

    for alias, name in ALIASES.items():
        if alias in symbols or name not in symbols:
            raise ValueError(f'Cannot register alias {alias!r} for {name!r}')
        if name in colors:
            colors[alias] = colors[name]

    font = FontBuilder(EM, isTTF=True)
    # Keep the generated font byte-for-byte reproducible.
    font.font.recalcTimestamp = False
    font.font['head'].created = font.font['head'].modified = 3_850_000_000
    font.setupGlyphOrder(list(glyphs))
    font.setupCharacterMap({32: 'space', **{code: name for name, code in mapping.items()}})
    font.setupGlyf(glyphs)
    font.setupHorizontalMetrics({name: (EM, getattr(glyph, 'xMin', 0)) for name, glyph in glyphs.items()})
    font.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT, lineGap=0)
    font.setupNameTable({
        'familyName': 'Miuix Weapp Icons',
        'styleName': 'Regular',
        'psName': 'MiuixWeappIcons-Regular',
        'copyright': 'Copyright 2026, compose-miuix-ui contributors',
        'licenseDescription': 'Apache License, Version 2.0',
    })
    font.setupOS2(sTypoAscender=ASCENT, sTypoDescender=DESCENT, sTypoLineGap=0,
                  usWinAscent=ASCENT, usWinDescent=-DESCENT)
    font.setupPost()
    buffer = io.BytesIO()
    font.save(buffer)
    encoded_font = base64.b64encode(buffer.getvalue()).decode('ascii')

    header = '// Copyright 2026, compose-miuix-ui contributors\n// SPDX-License-Identifier: Apache-2.0\n// Generated by scripts/generate-icon-font.py.\n'
    glyph_entries = ''.join(f"  '{name}': '\\u{code_point:04X}',\n" for name, code_point in mapping.items())
    alias_entries = ''.join(f"  '{alias}': '\\u{mapping[name]:04X}',\n" for alias, name in ALIASES.items())
    alias_names = ', '.join(repr(alias) for alias in ALIASES)
    color_entries = ''.join(f"  '{name}': '{color}',\n" for name, color in colors.items())
    (OUTPUT / 'symbols.ts').write_text(
        f'{header}\nexport const iconGlyphs = {{\n{glyph_entries}{alias_entries}}} as const\n\n'
        'export type MiuixIconName = keyof typeof iconGlyphs\n\n'
        f'export const iconAliasNames: readonly MiuixIconName[] = [{alias_names}]\n\n'
        f'export const iconNativeColors: Partial<Record<MiuixIconName, string>> = {{\n{color_entries}}}\n',
        encoding='utf-8', newline='\n',
    )
    (OUTPUT / 'symbols.css').write_text(
        '/* Copyright 2026, compose-miuix-ui contributors\n'
        ' * SPDX-License-Identifier: Apache-2.0\n'
        ' * Generated by scripts/generate-icon-font.py.\n */\n'
        '@font-face {\n  font-family: "Miuix Weapp Icons";\n'
        '  font-style: normal;\n  font-weight: normal;\n'
        f'  src: url("data:font/ttf;base64,{encoded_font}") format("truetype");\n}}\n',
        encoding='utf-8', newline='\n',
    )


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('upstream', type=Path, help='Path to the compose-miuix-ui checkout')
    generate(parser.parse_args().upstream)
