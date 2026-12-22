"""Kontrola vazeb na textury v rozbaleném vydání Open Rails."""
import argparse
import re
from pathlib import Path


def read_text(path):
    data = path.read_bytes()
    encoding = 'utf-16' if data.startswith((b'\xff\xfe', b'\xfe\xff')) else 'utf-8-sig'
    text = data.decode(encoding)
    if '\x00' in text or not re.search(r'\bshape\s*\(', text, re.I):
        raise ValueError(f'{path.name}: očekáván textový tvar, ověřte formát')
    return text


def references(shape, descriptor):
    sd = read_text(descriptor)
    target = re.search(r'\bshape\s*\(\s*("[^"]+"|[^\s()]+)', sd, re.I)
    if not target or target[1].strip('"').casefold() != shape.name.casefold():
        raise ValueError('nesprávný název modelu v .sd')
    flag = re.search(r'\bESD_Alternative_Texture\s*\(\s*(\d+)\s*\)', sd, re.I)
    if not flag and 'esd_alternative_texture' in sd.lower():
        raise ValueError('nečitelný příznak textur')
    flags = int(flag[1]) if flag else 0
    if flags not in (0, 1, 256, 257):
        raise ValueError(f'příznak {flags} vyžaduje samostatnou kontrolu')
    folders = ['']
    if flags & 1:
        folders.append('Snow/')
    if flags & 256:
        folders += [folder + 'Night/' for folder in folders]
    text = read_text(shape)
    names = re.findall(r'\bimage\s*\(\s*("[^"]+"|[^\s()]+)\s*\)', text, re.I)
    if not names or len(names) != len(re.findall(r'\bimage\s*\(', text, re.I)):
        raise ValueError('nelze ověřit seznam image v .s')
    return {folder + name.strip('"').replace('\\', '/') for folder in folders for name in names}


def check(root, fmt, errors):
    files = {}
    for path in (root / fmt).rglob('*'):
        if path.is_file():
            key = path.relative_to(root / fmt).as_posix().casefold()
            if key in files:
                errors.append(f'{fmt}: kolize názvů {key}')
            files[key] = path
    shapes = {k for k in files if k.startswith('shapes/') and k.endswith('.s')}
    if not shapes:
        errors.append(f'{fmt}/SHAPES: žádné modely, zkontrolujte kořen sady')
    for key in files:
        if key.startswith('shapes/') and key.endswith('.sd') and key[:-1] not in shapes:
            errors.append(f'{fmt}/{key}: chybí .s')
    for key in sorted(shapes):
        if key + 'd' not in files:
            errors.append(f'{fmt}/{key}: chybí .sd')
            continue
        try:
            for name in sorted(references(files[key], files[key + 'd'])):
                texture = files.get('textures/' + name.casefold())
                if not name.lower().endswith('.' + fmt.lower()):
                    errors.append(f'{fmt}/{key}: nesprávná přípona {name}')
                elif not texture or not texture.stat().st_size:
                    errors.append(f'{fmt}/{key}: chybí nebo je prázdná TEXTURES/{name}')
        except (OSError, ValueError) as exc:
            errors.append(f'{fmt}/{key}: {exc}')
    print(f'{fmt}: {len(shapes)} modelů')
    return shapes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path, help='složka obsahující ACE a DDS')
    parser.add_argument('--format', choices=['ACE', 'DDS'], help='ověřit jen jednu větev')
    args = parser.parse_args()
    errors = []
    if args.format:
        check(args.root, args.format, errors)
    else:
        ace = check(args.root, 'ACE', errors)
        dds = check(args.root, 'DDS', errors)
        for key in sorted(ace ^ dds):
            errors.append(f'{key}: chybí v {"DDS" if key in ace else "ACE"}')
    for error in errors[:20]:
        print(error)
    print(f'Kontrola odkazů na textury: {len(errors)} problémů')
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
