"""정본 DESIGN-UOU.md에 울리니 장을 끼워 DESIGN-ULRINEE-CLASSIC.md를 다시 만든다.

사용: python3 tools/build_classic.py <정본 저장소의 DESIGN-UOU.md>
정본이 바뀌면 이걸로 다시 만들고, 앞머리 derivedFrom 의 커밋 번호를 고친다.
끼우는 자리의 문장이 정본에서 바뀌면 assert 로 멈춘다 — 그때는 이 스크립트를 맞춘다.
"""
import sys,pathlib
here=pathlib.Path(__file__).resolve().parent
src=pathlib.Path(sys.argv[1])
mascot=(here/'mascot-chapter.md').read_text(encoding='utf-8')
s=src.read_text(encoding='utf-8')
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep('revision: 2026-12-04\nname: University of Ulsan (울산대학교)\ndescription: ',
    'revision: 2026-12-04\nderivedFrom: "dongjukim-79/uou-design-md @ 9763d36 (2026-12-04)"\nname: University of Ulsan — Ulrinee Classic (울산대학교 · 울리니 공식형)\ndescription: The Ulrinee Classic edition — the official UOU design grammar unchanged, plus the official mascot 울리니 (Ulrinee) as a supporting character for friendlier notices, guides and event material. ')
rep('  focus-ring: "#F2A900"\n','  focus-ring: "#F2A900"\n  ulrinee-body: "#B9D887"\n  ulrinee-pattern: "#99C45C"\n  ulrinee-cream: "#F9E79B"\n  ulrinee-mark: "#76A854"\n  ulrinee-line: "#2C3D28"\n  ulrinee-blush: "#EDBE7F"\n  ulrinee-mouth: "#F08C8C"\n')
rep('''  chart-reference-line:
    color: "{colors.ink-muted-60}"
    strokeDasharray: "4 4"
---''','''  chart-reference-line:
    color: "{colors.ink-muted-60}"
    strokeDasharray: "4 4"
  mascot-figure:
    image: "assets/ulrinee/ulrinee-basic.png"
    maxHeight: "25% of the screen"
    minHeight: 48px
    clearSpace: "25% of figure height"
    backgroundColor: "{colors.canvas}"
  ulrinee-callout:
    backgroundColor: "{colors.ulrinee-cream}"
    textColor: "{colors.ulrinee-line}"
    typography: "{typography.body-lg}"
    rounded: "{rounded.md}"
    padding: 24px
  badge-ulrinee:
    backgroundColor: "{colors.ulrinee-body}"
    textColor: "{colors.ulrinee-line}"
    typography: "{typography.badge-label}"
    rounded: "{rounded.xs}"
    padding: 3px 6px
---''')
rep('''> **What this system IS for:**''','''> **This is the Ulrinee Classic edition.** It is derived from the canonical grammar (`dongjukim-79/uou-design-md`, 2026-12-04). Everything below is the canonical grammar unchanged, except the added **Mascot — 울리니** chapter, three mascot components and the character colors. When the canonical grammar changes, this edition is rebuilt from it — do not edit the shared rules here.
>
> **What this system IS for:**''')
rep('''5. **Gray as structure**''','''6. **울리니 as a supporting character** (`{components.mascot-figure}`). At most one figure per page — in a welcome block, an empty state, or a `{components.ulrinee-callout}` — never on data, and never instead of the school signature.
5. **Gray as structure**''')
i=s.index('## Color Palette & Roles'); s=s[:i]+mascot+s[i:]
rep('''### Inputs & Forms''','''### Mascot components

**`mascot-figure`** — One 울리니 PNG from `assets/ulrinee/`, scaled by height only (48px minimum, at most about 25% of the screen), on `{colors.canvas}` or `{colors.canvas-warm}` with clear space of 25% of its height. Pick the pose from the table in **Mascot — 울리니**.

**`ulrinee-callout`** — A friendly box for a guide, FAQ answer or welcome message. Background `{colors.ulrinee-cream}`, text `{colors.ulrinee-line}` in `{typography.body-lg}`, rounded `{rounded.md}`, padding 24px. A small `mascot-figure` may sit at its left edge. One per page; never for warnings or errors (use the status colors).

**`badge-ulrinee`** — Light-green tag for student-friendly items (「신입생」, 「학생 행사」). Background `{colors.ulrinee-body}`, text `{colors.ulrinee-line}`, same size as `{components.badge-new}`.

### Inputs & Forms''')
rep('''- Use 윤고딕 (YoonGothic) as the primary face,''','''- Use one 울리니 figure per page at most, on a light background, with its sentence next to it.
- Use 윤고딕 (YoonGothic) as the primary face,''')
rep('''- Don't italicize Hangul''','''- Don't tilt, recolor, stretch, crop or redraw 울리니, and don't put it on tables, charts, official documents or UOU Green surfaces.
- Don't italicize Hangul''')
rep('''- **Animation/motion tokens**''','''- **Mascot sizing.** The school manual sets colors, proportions and the five prohibitions but no clear-space or minimum-size numbers; the 25% clear space, 48px minimum and one-per-page rule here are edition defaults.
- **Animation/motion tokens**''')
out=here.parent/'DESIGN-ULRINEE-CLASSIC.md'
out.write_text(s,encoding='utf-8'); print('ok', len(s.splitlines()))
