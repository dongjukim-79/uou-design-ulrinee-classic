## Mascot — 울리니 (Ulrinee)

울리니 is the university's official mascot: 울(UOU) + 기린(Kirin, the creature on the symbol mark) + 리니. In this edition it is a **supporting character** — it makes a page friendlier, but the brand is still carried by UOU Green and the school signature. Source: 울산대학교 홈페이지 › 대학소개 › 대학상징 › 마스코트 캐릭터, and its 「울리니 디자인 매뉴얼」 (checked 2026-12-03).

> 권리와 관리 (학교 매뉴얼 관리지침): 울리니의 모든 저작권과 활용 권한은 울산대학교에 있고, 원본 파일·응용 디자인·파생 콘텐츠도 학교 자산으로 관리된다. 색상·비율·형태는 매뉴얼을 따르며, 임의 변형(과도한 왜곡, 비정상 비율 조정, 무단 색상 변경)은 금지된다. 관리부서: 대외홍보팀. 학교 업무용 비상업 자료에서만 쓴다.

### Files — `assets/ulrinee/`

All files are the school's published PNGs (2D 기본형·응용형), unmodified except for the file name.

| File | Pose | Use for |
|---|---|---|
| `ulrinee-basic.png` | 기본형 정면 | Covers, the default figure, about/intro blocks |
| `ulrinee-wave.png` | 인사하는 모습 | Welcome, guides, event notices |
| `ulrinee-thumbsup.png` | 엄지척 | Done / submitted / approved |
| `ulrinee-cheer.png` | 응원 | Exams, deadlines, encouragement |
| `ulrinee-thinking.png` | 생각중 | Empty states, FAQ, "찾는 결과가 없어요" |
| `ulrinee-surprised.png` | 놀라는 모습 | Important change notices (with the words, never alone) |
| `ulrinee-sulky.png` | 삐짐 | Gentle "아쉬워요" moments (closed applications); never for errors that need action |
| `ulrinee-study.png` | 공부하는 모습 | Courses, learning materials |
| `ulrinee-campus.png` | 캠퍼스 탐방 | Maps, directions, campus tours |
| `ulrinee-graduation.png` | 졸업식 | Graduation, degrees, results |
| `ulrinee-heart.png` | 하트 | Thanks, congratulations |
| `ulrinee-jacket.png` | 과잠 입은 모습 | Student events, clubs |

`assets/ulrinee/official/` keeps the school's color guide and prohibited-use sheets as references. The manual PDF, 3D files, AI originals and emoticons are on the school page; they are not in this repository.

### Character colors (official 색상규정)

These belong to the character. Use them **only around the mascot** (callout backgrounds, mascot badges) — never for buttons, links, charts or large brand surfaces. UOU Green stays the one brand fill.

| Token | HEX | CMYK | Part |
|---|---|---|---|
| `ulrinee-body` | `#B9D887` | 33 / 4 / 58 / 0 | Body (main) |
| `ulrinee-pattern` | `#99C45C` | 48 / 9 / 77 / 0 | Body pattern (main) |
| `ulrinee-cream` | `#F9E79B` | 6 / 11 / 47 / 0 | Horns, belly, feet (main) |
| `ulrinee-mark` | `#76A854` | 60 / 21 / 81 / 0 | Forehead marks (sub) |
| `ulrinee-line` | `#2C3D28` | 81 / 65 / 89 / 44 | Outline, eyes (sub) |
| `ulrinee-blush` | `#EDBE7F` | 10 / 31 / 54 / 0 | Cheeks (sub) |
| `ulrinee-mouth` | `#F08C8C` | 6 / 58 / 35 / 0 | Inside the mouth (sub) |

- Text on `ulrinee-cream` or `ulrinee-body` uses `{colors.ulrinee-line}` (9.38:1 and 7.33:1). **Never white text** on character colors (white on `ulrinee-pattern` is 2.02:1).

### Usage rules

- **One figure per screen or page**, at most about 25% of the screen height. On slides, only on the cover, section dividers and the closing slide.
- **Never on data**: not on tables, charts, KPI numbers, forms that collect personal data, or official documents (공문, 결재 문서, 증명서).
- Place it on light backgrounds only (`{colors.canvas}`, `{colors.canvas-warm}`, `{colors.ulrinee-cream}`), with clear space of at least 25% of the figure height. Not on UOU Green or the deep-green band — the green character disappears there.
- The mascot never replaces the school signature on promotional pieces. When both appear, the signature follows **Print Rules**; the mascot sits apart from it.
- A pose never carries meaning by itself: an empty state, error or notice always has its sentence.

### Prohibited (학교 금지규정 — 5 cases)

1. Tilting the character (임의로 캐릭터를 기울인 경우)
2. Changing line weight or line color (임의로 라인값을 변경한 경우)
3. Changing colors (임의로 색상값을 변경한 경우) — this includes recoloring to UOU Green, grayscale, or white silhouettes
4. Changing the shape or proportions (임의로 형태를 변경한 경우) — no squashing, stretching or cropping into the body
5. Altering part of the character (임의로 캐릭터 일부를 변형한 경우) — no added props, swapped faces or traced redraws

Use the PNG files as they are; scale by height only. Drop shadows, outlines, filters and AI-generated "new poses" are not allowed. For a pose that does not exist, ask 대외홍보팀 instead of making one.

