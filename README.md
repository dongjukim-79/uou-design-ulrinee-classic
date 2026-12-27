# UOU 디자인 · 울리니 공식형 (Ulrinee Classic)

울산대학교 디자인 문법 정본([uou-design-md](https://github.com/dongjukim-79/uou-design-md))을 **그대로 두고**, 학교 공식 마스코트 **울리니**를 보조 캐릭터로 더한 판이에요. 안내문·학생 안내·행사 자료를 조금 더 친근하게 만들 때 써요.

**▶ 미리보기 페이지: https://dongjukim-79.github.io/uou-design-ulrinee-classic/**

[![미리보기](assets/preview.png)](https://dongjukim-79.github.io/uou-design-ulrinee-classic/)

<!-- family:start -->
<!-- cards -->
### 이런 도구도 만들었습니다

<p>
<a href="https://github.com/dongjukim-79/uwin-mcp-dist"><img src="https://dongjukim-79.github.io/uou-design-md/assets/family/uwin.png" width="270" alt="업무를 말로 자동화하고 싶다면 — UWIN MCP"></a>
<a href="https://github.com/dongjukim-79/uou-rule-mcp"><img src="https://dongjukim-79.github.io/uou-design-md/assets/family/rule.png" width="270" alt="규정 조문을 바로 찾고 싶다면 — 울산대 규정 MCP"></a>
<a href="https://github.com/dongjukim-79/pseudonymizer-mcp"><img src="https://dongjukim-79.github.io/uou-design-md/assets/family/pseudo.png" width="270" alt="AI에 명단을 넣기 불안하다면 — 가명화 MCP"></a>
<a href="https://github.com/dongjukim-79/UOU_Event_Helper"><img src="https://dongjukim-79.github.io/uou-design-md/assets/family/event.png" width="270" alt="행사 서류가 산더미라면 — 행사의 여왕"></a>
<a href="https://github.com/dongjukim-79/uou-parking-helper"><img src="https://dongjukim-79.github.io/uou-design-md/assets/family/park.png" width="270" alt="행사 주차등록이 번거롭다면 — 주차등록 자동화 도우미"></a>
<a href="https://github.com/dongjukim-79/my-ai-secretary-guide"><img src="https://dongjukim-79.github.io/uou-design-md/assets/family/secretary.png" width="270" alt="내 일을 아는 비서가 필요하다면 — AI 비서 만들기"></a>
<a href="https://github.com/dongjukim-79/agent-cluster-kit"><img src="https://dongjukim-79.github.io/uou-design-md/assets/family/cluster.png" width="270" alt="여러 PC의 AI를 묶고 싶다면 — 에이전트 클러스터"></a>
<a href="#함께-만든-도구"><img src="https://dongjukim-79.github.io/uou-design-md/assets/family/all.png" width="270" alt="함께 만든 도구 전체 보기"></a>
</p>
<!-- family:end -->

> 공개 페이지는 윤고딕 대신 Pretendard로 보여요. 실제 업무 문서는 윤고딕을 써요.

## 정본과 다른 점

| 항목 | 정본 | 울리니 공식형 |
|---|---|---|
| 색·글꼴·부품·인쇄 규칙 | UOU Green · 윤고딕 · 4px 버튼 | **그대로** |
| 로고 | 학교 SVG 시그니처 | 그대로 — 울리니는 시그니처를 대신하지 않아요 |
| 캐릭터 | 없음 | 울리니 그림 12장, 쓰는 자리, 학교 금지규정 5가지 |
| 색 이름표 | — | 울리니 공식 색 7가지(`ulrinee-*`, 캐릭터 주변에만) |
| 부품 | — | `mascot-figure` · `ulrinee-callout` · `badge-ulrinee` |

**어느 판을 쓰나요?** 업무 문서·공문·보고서는 정본을 써요. 학생·신입생 안내, 행사 안내처럼 친근함이 필요한 자료만 이 판을 써요. 화면을 더 넓고 가볍게 쓰고 싶다면 [모던형](https://github.com/dongjukim-79/uou-design-ulrinee-modern)을 보세요.

## 쓰는 법

`DESIGN-ULRINEE-CLASSIC.md`와 `assets/ulrinee/` 폴더를 AI(Claude 등)에게 함께 건네고 이렇게 말해요.

> 이 디자인 문법대로 신입생 수강신청 안내 페이지를 만들어 줘. 울리니는 맨 위 안내 상자에 한 번만 넣어 줘.

## 들어 있는 것

| 위치 | 내용 |
|---|---|
| `DESIGN-ULRINEE-CLASSIC.md` | 정본 문서 + 울리니 장 |
| `assets/ulrinee/` | 울리니 공식 PNG 12장(학교 원본, 이름만 바꿈), `official/`에 학교 색상규정·금지규정 원본 |
| `UOU_CI/svg/` | 학교 로고 SVG(정본과 같음, 부서 시그니처 343개 포함) |
| `tools/` | 정본 도구 2개 + 이 판을 다시 만드는 `build_classic.py`·`mascot-chapter.md` |
| `UOU_CI_font/` | 윤고딕 자리(파일 없음 — 상용 글꼴) |
| `index.html` | 미리보기 페이지(GitHub Pages) |

## 정본이 바뀌면

이 판의 공통 규칙은 정본에서만 고쳐요. 정본이 바뀌면 다시 만들어요.

```bash
python3 tools/build_classic.py ~/Dev/uou-design-md/DESIGN-UOU.md
```

그다음 문서 앞머리의 `derivedFrom` 커밋 번호를 고치고, 로고·도구가 바뀌었으면 정본에서 같이 복사해요.

## 출처와 권리

- 울리니 캐릭터와 학교 로고(UI)의 권리는 **울산대학교**에 있어요. 학교 홈페이지(대학소개 › 대학상징 › 마스코트 캐릭터, 울산대 UI)에 공개된 원본을 고치지 않고 실었어요. 학교 업무용 **비상업** 용도로만 쓰고, 계약·사전 승인 없는 상업적 사용은 할 수 없어요.
- 울리니 관리부서: 울산대학교 대외홍보팀. 없는 자세가 필요하면 새로 만들지 말고 문의해요.
- 윤고딕(YDYGO)은 윤디자인의 상용 글꼴이라 넣지 않았어요. 미리보기 글꼴은 Pretendard(SIL OFL 1.1)예요.
- 참고한 멘티 판: [uou-design-ulrinee](https://github.com/dandyjaewon-beep/uou-design-ulrinee), [uou-design-edge](https://github.com/Sungjukim92/uou-design-edge).

<!-- family:start -->
## 함께 만든 도구

같은 제작자(Kim DongJu · dongjukim@ulsan.ac.kr)가 만들어 공개한 도구입니다.

- **[UWIN MCP](https://github.com/dongjukim-79/uwin-mcp-dist)** — UWIN ERP 업무를 AI 앱에 말로 시키는 자동화 도구 — 품의·예산·출장 등 저장까지 · [소개 페이지](https://dongjukim-79.github.io/uwin-mcp-dist/intro.html)
- **[울산대 규정 MCP](https://github.com/dongjukim-79/uou-rule-mcp)** — 울산대학교 현행 규정 전체를 AI에서 조문 근거로 검색·인용하는 MCP 서버 · [소개 페이지](https://dongjukim-79.github.io/uou-rule-mcp/)
- **[가명화 MCP](https://github.com/dongjukim-79/pseudonymizer-mcp)** — 생성형 AI로 민감자료를 다룰 때 개인정보를 내 PC에서 가역 가명화하는 엔진 + MCP 서버 · [소개 페이지](https://dongjukim-79.github.io/pseudonymizer-mcp/)
- **[행사의 여왕](https://github.com/dongjukim-79/UOU_Event_Helper)** — 학교 행사(세미나·공유회·경진대회)의 행정 산출물을 계획부터 결과보고까지 만드는 로컬 웹앱
- **[주차등록 자동화 도우미](https://github.com/dongjukim-79/uou-parking-helper)** — QR로 모은 행사 참석자 차량번호를 nicepark 웹할인시스템에 일괄 등록하는 프로그램 · [소개 페이지](https://dongjukim-79.github.io/uou-parking-helper/)
- **[나만의 AI 비서 만들기](https://github.com/dongjukim-79/my-ai-secretary-guide)** — 프롬프트 하나를 붙여 넣으면 인터뷰부터 시작해 내 업무 비서를 만들어 주는 안내서 · [소개 페이지](https://dongjukim-79.github.io/my-ai-secretary-guide/)
- **[AI 에이전트 클러스터 시작 꾸러미](https://github.com/dongjukim-79/agent-cluster-kit)** — 여러 대의 컴퓨터에 있는 Claude를 지식 저장소와 작업 위임으로 묶는 설계서와 템플릿
- **[UOU 디자인 문법 (정본)](https://github.com/dongjukim-79/uou-design-md)** — 울산대 업무용 화면·문서·홍보물 디자인 규칙(DESIGN-UOU.md)과 학교 로고 SVG
- **[UOU 디자인 문법 · 울리니 모던형](https://github.com/dongjukim-79/uou-design-ulrinee-modern)** — 모던형 디자인 문법 + 공식 마스코트 울리니
<!-- family:end -->
