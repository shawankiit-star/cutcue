"""Split plain SRT captions into short, balanced groups."""
import argparse
import re
from pathlib import Path


def millis(t):
    h, m, s, ms = map(int, re.split('[:,]', t))
    if m >= 60 or s >= 60:
        raise ValueError('Invalid timestamp ' + t)
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def stamp(t):
    seconds, ms = divmod(t, 1000)
    minutes, s = divmod(seconds, 60)
    h, m = divmod(minutes, 60)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'


def split_srt(source, limit=3):
    if limit not in (1, 2, 3):
        raise ValueError('Choose 1, 2 or 3 words')
    result = []
    ts = r'([0-9]{2,}:[0-9]{2}:[0-9]{2},[0-9]{3})'
    for block in re.split(r'\n[ \t]*\n+', source.lstrip('\ufeff').replace('\r', '').strip()):
        lines = block.splitlines()
        if len(lines) < 3 or not lines[0].isdigit():
            raise ValueError('Expected numbered SRT cues with text')
        match = re.fullmatch(ts + r'\s*-->\s*' + ts, lines[1].strip())
        if not match:
            raise ValueError('Invalid timing in cue ' + lines[0])
        start, end = map(millis, match.groups())
        body = ' '.join(lines[2:])
        if re.search(r'<[^>]+>|\{[^}]+\}', body):
            raise ValueError('Export plain captions without formatting tags')
        words = body.split()
        count = (len(words) + limit - 1) // limit
        if not count or end - start < count:
            raise ValueError('Missing text or insufficient duration in cue ' + lines[0])
        size, extra = divmod(len(words), count)
        offset = 0
        for i in range(count):
            stop = offset + size + (i < extra)
            a = start + (end - start) * i // count
            b = start + (end - start) * (i + 1) // count
            text = ' '.join(words[offset:stop])
            result.append(f'{len(result)+1}\n{stamp(a)} --> {stamp(b)}\n{text}')
            offset = stop
    return '\n\n'.join(result) + '\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--words', type=int, choices=[1, 2, 3], default=3)
    args = parser.parse_args()
    try:
        data = split_srt(args.source.read_text(encoding='utf-8-sig'), args.words)
        with args.output.open('x', encoding='utf-8') as out:
            out.write(data)
    except (ValueError, OSError) as error:
        parser.error(str(error))
