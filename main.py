"""
👖 BLUE JEANS WUXIA ENGINE v2.31.0 — main.py
무협 웹소설 집필 엔진 (Streamlit Cloud 배포용)
© 2026 BLUE JEANS PICTURES

[변경 이력]
v2.31.0 (2026-12-03) — 작가 2차 점검(아미고 1~15화) 전달사항 반영
  · 문체 검수: '있었다' 몰림(5문장 중 3)·'였다' 몰림(5문장 중 4)·'그녀' 3회 이상·번역투 구조·'~다고 했다' 연속 → 필수(T1) 실패
    '있었다' 화당 12회 초과·'그는/그의'·'그것'·복수 '~들'·부정 3연속·'~것이 보였다'·'것과 같았다'·현재형 강의·앞 회차와 같은 문장 → 경고(T2)
    단문 3연속은 경고로 내림 (작가 수정본도 쓰는 리듬)
  · 분량 보강: 덧붙일 문단마다 거름망(supplement_issues) — 뒤집기·경구·강의·비유 맺기·대명사·새 용어·설명 문답이 있으면 버린다.
    보강은 지금 원고(episodes_15) 기준으로만 끼워 넣고, 끝난 뒤 문체 검수를 다시 돌린다 (기존 재판정 유지)
  · 문체 점검 표에 새 항목 열 추가
v2.30.0 (2026-12-03) — 작가 수작업 교정(아미고 1~15화)을 엔진에 반영
  · 집필 규칙 [작가 교정] 11개 (prompt.py), Core Arc 규칙 14 (회차 끝)
  · 문체 점검에 '~했을 뿐이다'·'~이 아니었다' 패턴 추가 (engine_validator.py, 필수 T1, 회차당 1회)
v2.29.0 (2026-12-01) — 📚 용어사전이 엔진에 실린다
  · 회차를 쓰고 대장을 만들 때마다 사전에 없는 새 용어를 사전 끝에 자동으로 덧붙인다 (추가 호출 없음, _glossary_text·_glossary_absorb)
  · 덧붙인 줄은 다음 회차 집필·판정·한자 병기 검사에 바로 들어가고 백업 JSON에도 저장된다
  · 사전 칸에 '📚 용어사전 DOCX' 받기 (파일 이름에 날짜·시각), 방금 덧붙인 항목 표시
v2.28.2 (2026-11-30) — 원고 DOCX·무공대전 DOCX 파일 이름에 생성 날짜·시각(KST, 연월일_시분)을 붙임 (JSON은 이미 적용)
v2.28.1 (2026-11-30) — 기획서 보강 원칙 (prompt.py)
v2.28.0 (2026-11-30) — 기획서 충실 원칙 (prompt.py SYSTEM_PROMPT)
v2.27.0 (2026-11-30) — 기준표 H2에 첫 등장 한자 병기 검사 연결 (_hanja_terms, _prior_text)
v2.26.2 (2026-11-30) — 대회 규칙 누락 수정·1화 승부의 규칙 점검 (prompt.py)
v2.26.1 (2026-11-30) — Core Arc 새로 생성: 작가 설정 잠금을 최우선으로 주입(이전에는 빠져 있었음), '구성부터 다시' 체크 시 예전 원고 발췌를 참고하지 않음
v2.26.0 (2026-11-30) — UI: 현황판 '지금 할 일'을 하나만 크게 표시(나머지는 접음), 미정 N건 알림 제거
v2.25.1 (2026-11-30) — 몰아쓰기: 본문이 문장 중간에서 끊기면(길이 한도·미완 문장) 다시 쓰고, 그래도 끊기면 저장하지 않고 오류로 표시
v2.25.0 (2026-11-30) — 1화 위기 선행형 규칙·기준표 O1 강화 (prompt.py)
v2.24.0 (2026-11-30) — 비용 절감
  · 생각 강도: Opus high→medium, Sonnet medium→low (생각 토큰은 출력 단가로 청구)
  · 프롬프트 캐싱(1시간): 본문 집필 프롬프트의 공통 자료(캐릭터 바이블·규칙 약 3.7만 자)를 앞에 두고 캐시 → 두 번째 회차부터 그 부분은 5%
  · 몰아쓰기 '기준 미달이면 보정 1회' 기본 끔
  · 💵 API 사용 기록: 호출마다 실제 토큰·추정 비용을 현황판에 표시 (백업 JSON에 저장)
v2.23.7 (2026-11-30) — 🔤 낱말 일괄 바꾸기 (설계 전체, 선택 시 원고까지 · 작가 클릭으로만)
v2.23.6 (2026-11-30) — 🧩 검색 응답을 못 읽으면 검색 없이 한 번 더 시도
v2.23.5 (2026-11-30) — 구간 재설계 입력(시작·끝·메모·유지 비트)을 백업 JSON에 저장·복원
v2.23.4 (2026-11-30) — 🧩 미정 해결: 이미 채택했거나 제안 대기 중인 질문은 다시 보내지 않음 (중복 제안·크레딧 낭비 방지)
v2.23.3 (2026-11-30) — 🧩 미정 해결: 지금 할 일 안내·질문 번호·채택 완료 안내, 현황판에 채택 대기 우선 표시
v2.23.2 (2026-11-30) — 🧩 미정 해결: 작가가 적은 질문을 자동 포함 (multiselect 기본값이 갱신되지 않아 0건으로 잡히던 문제)
v2.23.1 (2026-11-30) — 떡밥 스케줄 표 붙여넣기 불러오기 (id | 질문 | 설치 | 중간 공개 | 회수 | 회수 방식)
v2.23.0 (2026-11-24) — 🪝 떡밥 스케줄 (1화 몰빵 · N화마다 회수)
  · STEP 2 '🪝 떡밥 스케줄': 회수 단위(5/10화), 엔진 초안 만들기(Opus), 표 편집·저장, 점검(빈 구간·1화 떡밥 수·순서),
    구간별 회수·공개 표
  · Core Arc 생성·구간 재설계에 스케줄 주입, 회차 집필 연속성 블록에 '이번 화 회수 / 일부 공개 / 아직 풀면 안 됨 / 새로 던질 떡밥'
  · 판정 H3: 회수 회차에 회수 장면이 없으면 미달, 회수 전 누설 문장은 🛠 보정에서 그 문장만 교정
  · 현황판: 스케줄 없음·점검 문제 안내
v2.22.0 (2026-11-24) — 🧩 미정 해결: 엔진이 구체적 방법을 찾아 제안 (검색 + 창작)
  · call_claude_research(): Anthropic 웹 검색 서버 도구(web_search_20250305, max_uses 5) 호출, pause_turn 이어 받기,
    인용 출처 수집. 검색이 막힌 계정이면 검색 없이 다시 호출
  · STEP 2 맨 위 '🧩 미정 해결': 설계의 미정 항목 자동 수집 + 작가 질문 입력 → 항목마다 장면형 안 3개(추천 표시·근거·약점·
    새로 필요한 인물) → 채택하면 작가 설정 잠금에 추가되고 항목이 닫힌다. 다시 제안·버리기
  · 현황판 다음 할 일에 미정 건수·채택 대기 제안 표시
v2.21.1 (2026-11-24) — 기준표 O1(1화 7요소)·O2(2화 4요소) — 작가 지정 초반 구성 원칙
v2.21.0 (2026-11-24) — 1화 판 전체 제시: 기준표 O1·Core Arc 규칙 12 (prompt·engine_validator). 구조 미달이라 자동 재집필 대상 아님 — 작가 확인
v2.20.1 (2026-11-23) — DOCX 글꼴 함초롬바탕 통일: 표지·목차·본문·메타·기획서·무공 대전, 영문·숫자까지 (docx_builder)
v2.20.0 (2026-11-22) — 대사·지문 줄바꿈 원칙 (작가 지정)
  · 집필·보정이 끝날 때마다 format_dialogue_paragraphs() 적용 — 대사는 독립 문단, 지문은 다른 문단,
    두 인물의 대사는 한 문단에 넣지 않음. 예외: 짧은 화자 표시(말했다·물었다…)는 같은 문단, 문장 속 인용은 지문 안
  · 글자는 바꾸지 않는다 (공백 제외 글자가 하나라도 달라지면 원문 유지하는 안전장치)
  · 🧾 연속성 대장 칸: '↵ 줄바꿈 정리' — 이미 있는 회차 일괄 정리 (정리 전 원고는 버전 보관)
  · 📥 수정 원고 일괄 불러오기: '등록하면서 줄바꿈 원칙 적용' 체크박스 (기본 켬)
  · 기준표 F1 대사 줄바꿈(필수, 코드 판정) — 미달이면 🛠 보정에서 코드가 문단을 나눔
v2.19.0 (2026-11-22) — 작가 검토 반영: 상태 장부 · 세계관 사전 · AI 말투 차단 · 수정 원고 일괄 불러오기
  · 판정: Q1(상태·회상 정합)에 ledger_state_text, T1/T2(문체)에 세계관 사전 @상징 규칙, K1에 세계관 사전
  · 연속성 블록: 세계관 사전 + 상태 장부(앞 화 끝 상태·소지품·대사 기록·'처음'·해설한 기술·단서) + 오래 안 나온 인물(E1)
  · 🛠 보정: T1 초과 문장·Q1 모순 문장·D1 비문을 그 문장만 교정 (재집필 아님)
  · 🧾 연속성 대장 칸: 📚 세계관 사전(작가 확정본, 대장에서 초안 만들기) · 문체 점검 표 · 등장 공백 인물
  · 📥 수정 원고 일괄 불러오기: 'EP12. 제목' 줄로 회차를 나눠 본문 등록 (기존 원고는 버전 보관, 그 회차 대장 초기화)
  · 현황판 다음 할 일: 대장 없는 회차 · v2.19 새 항목 없는 대장 · 세계관 사전 미확정 안내
v2.18.0 (2026-11-22) — 📋 작업 현황판
  · [작가 지적] "뭔가 너만 알고. UI가 불편한 건 뭐지?" — 엔진 상태를 화면이 직접 말하게 한다
  · 화면 맨 위 작업 현황판: 원고 n화 · 기준 미달 n화 · 마지막 백업 시각
    - 백업 상태: 마지막으로 받은 JSON 이후 바뀐 회차·Core Arc를 표시 ('백업 필요 — EP12'), 바로 옆에 받기 버튼
    - 전체 원고 DOCX 만들기·받기 (현재 본문 전체)
    - 진행 중 작업(몰아쓰기·보정·대장·구간 재설계) 표시
    - 다음 할 일: 백업 → 미달 처리 → (재설계 끝 회차까지 썼으면) 다음 구간 재설계 → 몰아쓰기 시작 회차
  · 새로고침·창 닫기 경고: 백업 안 된 변경이 있거나 작업이 돌 때만 브라우저가 묻는다
  · 빈 세션에서 '가장 최근 자동 저장본 불러오기' 버튼을 맨 위에 바로 표시
  · 모든 백업 JSON 버튼(현황판·프로젝트 저장·묶음 저장)이 마지막 백업 시점을 기록. JSON 불러오기 = 백업 최신
  · 🛠 보정 회차 선택칸: 처음에는 비워 두고 '미달 전체 선택' 버튼을 따로 둔다
v2.17.1 (2026-11-22) — 보정 절약형
  · 구조 미달 재집필(본문 전체 재출력)은 '구조 미달은 본문 전체 재집필' 체크박스(fix_redo, 기본 끔)를 켰을 때만.
    끄면 표에 '재집필 안 함 (작가 확인)'으로 남긴다
  · 분량 보강: 본문 통째 재출력 → 덧붙일 문단만 받아 _insert_paragraphs()가 원문 문장 뒤에 끼워 넣음
    (끝 15% 마지막 장면은 손대지 않음, 기존 문장은 구조상 바뀌지 않음)
v2.17.0 (2026-11-22) — 단역 이름 자동 부여
  · _assign_minor_names() — 매 실행마다 Core·Extension Arc·회차 플롯에 남은 자리표시에 이름을 붙인다.
    이미 붙인 이름은 그대로, 원고 본문은 건드리지 않는다. 회차 집필 때 플롯 생성 직후 한 번 더 확인
  · 세션 키 minor_names(단역 이름표) — 백업 JSON에 저장
  · STEP 3 🧾 연속성 대장 칸에 🏷 단역 이름표: 고쳐서 적용하면 설계 속 이름도 바뀐다 (같은 이름 중복 차단)
  · 🛠 보정: 본문에 '1학년 A'가 남아 있으면 이름표로 바로 바꾸고, 이름표에 없는 자리표시는 그 문장만 교정
v2.16.0 (2026-11-22) — Core Arc 구간 재설계 · 연재 드라마 규칙
  · STEP 2 Core Arc 탭 🔁 구간 재설계: 시작~끝 회차, 리뷰·작가 메모, 유지할 비트를 넣으면 그 구간만
    10화씩 다시 짠다. 구간 앞 5화와 뒤 2화를 함께 보여 이음매를 맞춤. 끊기면 이어서, 응답이 불완전하면 정지
  · 재설계 전 Core Arc는 버전으로 보관(최근 5개)·되돌리기, 재설계한 회차의 기존 회차 플롯은 삭제(본문 유지)
  · 몰아쓰기로 기존 본문을 다시 쓰면 이전 본문을 버전으로 보존
  · Core Arc 설계 원칙에 연재 드라마 규칙 8개, 비트에 picks_up·win_or_loss·antagonist_move
v2.15.0 (2026-11-22) — 연속성 대장 · 연재 점검 (EP1~15 외부 리뷰 반영)
  · [작가 요청] "이 의견 받아서 보완" → "엔진 보완"
  · 회차 플롯·본문·분량 보강에 연속성 블록 주입: 작가 설정 잠금 · 앞 화 마지막 장면 원문(800자) ·
    미회수 훅 · 이미 끝난 장면/소개/시연 · 설정 대장 · 말투·호칭 · 이미 설명한 세계관 · 반복 금지 표현
  · 대장은 몰아쓰기(요약 직후)와 ⑥ 회차 요약 때 본문에서 자동 추출. 기존 회차는 🧾 칸에서 일괄 생성
  · 기준표: C2 앞 화 훅 이어받기 · R1 재소개·재시연 없음 · X2 메타 노출 없음 — 판정관에 앞 화 엔딩과 대장 전달
  · 🛠 보정: R1·X2 위반 문장도 K1처럼 그 문장만 교정, 본문 줄 앞 '#' 자동 제거
  · STEP 3 🧾 연속성 대장 · 연재 점검 칸: 설정 잠금 입력, 대장 일괄 생성(끊겨도 이어감),
    5화 단위 점검(엔딩 쏠림·승리 없음·악역 무행동·모티프 실종), 반복 표현, 한자 불일치, 메타 노출,
    다음 회차 연속성 블록 미리보기
v2.14.3 (2026-11-22) — 원고 저장을 STEP 3 맨 아래로 · 보정 선택칸 버그
  · [작가 요청] "원고 저장은 모든 단계가 끝났으니 맨 아래로 가야" — 📦 묶음 저장을
    STEP 3 맨 아래 '📦 마무리 · 원고 저장'으로 옮김. 상단 안내 문구도 위치에 맞게 수정
  · 🛠 보정할 회차: 보정 후 선택칸이 비거나 엉뚱한 회차가 남던 버그 — 미달 목록이 바뀌면
    선택을 새 미달 목록으로 맞춤 (multiselect default 변동 제거)
v2.14.2 (2026-11-22) — 분량 압축 (상한 초과)
  · fix_episode_pipeline ④: 상한을 넘으면 덜어 낼 문장 목록을 받아 원문과 정확히 일치하는 문장만 삭제.
    마지막 장면(끝 12%)은 삭제 대상에서 제외, 결과가 하한+200자 아래면 반려. 압축 전 원고는 버전으로 남음
v2.14.1 (2026-11-21) — 보정 실패 시 정지
  · [사고] 실제 앱에서 일괄 보정 13화가 'API 잔액 부족(400)'으로 모두 실패하며 끝까지 헛돎
  · 한 회차가 실패하면 일괄 보정을 멈추고 이유를 표시. 실패 회차의 글자 수 표시를 '→0'에서 원래 값으로
v2.14.0 (2026-11-21) — 🛠 기준 미달 보정
  · [작가 요청] "미달되는 건 어떻게 할 생각이야?" / "분량이 모자라면 무협으로 메꾼다. 초식. 싸움 장면. 세계관 설명 등."
  · fix_episode_pipeline(): 보정 전 원고를 버전으로 저장 → 구조 미달(M1·P1·C1·H1·A1·S1)은 재집필 1회 →
    K1 위반 문장만 교정({old,new} 정확 치환) → 분량 부족은 무협 보강(기존 문단 90% 이상·마지막 장면
    보존을 코드가 확인, 아니면 반려) → 재판정 → 자동 저장
    재집필 결과가 원래 분량의 80% 미만이면 반려
  · STEP 3 🛠 기준 미달 보정 칸: 미달 회차 자동 선택, 끊겨도 이어 가는 일괄 보정, 전/후 결과 표
  · 기준표 칸: 'EP 보정' 버튼, 보정 전 버전 선택·되돌리기 (회차당 5개)
  · 몰아쓰기: '기준 미달이면 보정 1회' 체크박스 (기본 켬)
v2.13.2 (2026-11-21) — 몰아쓰기 끊김 자동 재개
  · [사고] 실제 앱에서 EP2~15 몰아쓰기가 EP3 직후 멈춤 (Core Arc 30화 끊김과 같은 양상:
    10~15분쯤 화면이 다시 실행되며 진행 중이던 반복이 잘림)
  · 몰아쓰기 계획(대상·완료 회차·등급·플랫폼·판정·Arc)을 batch_active에 남기고,
    화면이 다시 실행될 때마다 남은 회차부터 자동으로 이어 간다. 중간에 끊긴 회차는 처음부터 다시 쓴다
  · '⏹ 몰아쓰기 중지' 버튼 — 계획을 지운다 (끝난 회차는 남음)
  · 진행 중에는 시작 버튼 비활성, '이어서 진행 중' 안내 표시
v2.13.1 (2026-11-21) — 몰아쓰기 '끝 회차 지정'
  · [작가 요청] "15화까지 원고 생성해" — 5/10/20화 단위로는 정확한 회차에서 멈출 수 없었다
  · 회차 수에 '끝 회차 지정' 추가: 시작~끝 회차 범위만 쓴다 (건너뛰기 설정은 그대로 적용)
v2.13.0 (2026-11-21) — ⚡ 몰아쓰기 · 📦 5화/10화 묶음 저장
  · [작가 요청] "한번에 몰아쓰기도 넣어둬" / "에피소드 5단위든 10단위든 저장이 되게"
  · write_episode_pipeline() — 회차 한 편: (앞 3화 요약이 비었으면 먼저 채움) → 플롯(있으면 재사용, 실패 시 1회 재시도) → 본문(Opus,
    1,500자 미만이면 1회 재시도) → 회차 요약(다음 플롯 재료) → 📏 기준표 판정 → 자동 저장
  · STEP 3 ⚡ 몰아쓰기: 시작 회차 + 5/10/20화/끝까지, 본문 있는 회차 건너뛰기, 기준표 판정 켜기/끄기.
    한 화가 실패하면 거기서 멈추고 앞 회차는 남긴다. 재집필은 자동으로 하지 않는다(작가 클릭 원칙).
    끝나면 회차별 글자 수·기준표·미달 항목 표
  · STEP 3 📦 묶음 저장: 5화/10화 단위로 완성된 묶음마다 원고 DOCX(build_season_docx) +
    그 시점 백업 JSON. 받은 묶음은 '받음'으로 표시, 안 받은 묶음이 있으면 상단 안내
v2.12.6 (2026-11-21) — 저장 시각을 한국 시각으로
  · 실제 앱 확인: 자동 저장본 시각이 서버 기준(UTC)으로 9시간 이르게 표시됨
  · main.py의 datetime.now()가 KST(UTC+9)를 돌려주도록 감쌈 — 자동 저장본·JSON 파일 이름·저장 시각 모두 적용
v2.12.5 (2026-11-21) — 원고 자동 저장·백업
  · [작가 요청] "원고는 중간중간 저장-백업되도록 해줘"
    (11-21 실사용: Core Arc 30화에서 실행이 끊겨 세션 유실 위험 확인)
  · autosave_project() — 프로젝트 전체를 autosave/작품명__시각.json으로 저장, 작품별 최근 10개 유지.
    내용이 바뀌었을 때만 쓴다(본문 서명 비교). 실패해도 작업은 계속된다
  · 저장 시점: Core·Extension 10화 구간마다, 회차 본문·재집필·5축 검수 직후, 매 화면 갱신 끝
  · 💾 프로젝트 저장/불러오기 안에 🕘 자동 저장본 — 목록·되돌리기·내려받기
  · 세션이 비었는데 자동 저장본이 있으면 상단에 안내, 사이드바에 마지막 자동 저장 시각
  · 한계: 앱이 잠들거나 재부팅되면 서버 디스크가 비워진다 → JSON 내려받기 병행 안내
v2.12.4 (2026-11-09) — Core Arc도 분할 생성
  · STEP 2 ① Core Arc: 뼈대 → 10화씩, 구간마다 저장, '▶ 이어서 생성 (EPn부터)'
  · generate_arc_chunked() — Core·Extension 공용 분할 생성 함수 (구간 검증·2회 실패 시 정지)
  · 이어 쓰기 맥락: 직전 10화 전문 + 그 이전 회차는 제목·클리프행어 요약
  · core_outline 세션·백업 키 추가
v2.12.3 (2026-11-09) — Extension Arc 분할 생성 (응답 잘림 수정)
  · [사고] "2번 끊겼어. 또 해도 끊길 거 같은데" — Extension 50화 한 번 요청이 64,000토큰에서 잘림
  · 뼈대(회차당 한 줄) → 10화씩 생성. 구간마다 session_state에 저장
  · 구간 응답 검증: 범위 밖·중복 회차 제거, 앞에서부터 빈틈없이 이어진 회차만 채택.
    한 구간을 두 번 연속 못 받으면 멈추고 그때까지 저장
  · '▶ 이어서 생성' 버튼 — 저장된 마지막 회차 다음부터 (이미 있는 51~85화를 살려 86화부터)
  · extension_outline을 백업 키에 추가

v2.12.2 (2026-11-07) — 배포 후 ImportError 수정 (오래된 모듈 캐시)
  · [사고] Streamlit Cloud 로그: v2.9.0 배포(11-06 14:38 UTC)부터
    "ImportError: cannot import name 'WORLD_TYPES' from 'prompt'" 반복.
    GitHub의 prompt.py에는 WORLD_TYPES가 있고, 새로 받은 사본은 Python 3.11에서
    정상 import — 클라우드 프로세스가 예전 prompt 모듈을 메모리에 붙들고 있던 것
  · main.py import 직전에 로컬 모듈 5개를 파일 수정 시각 기준으로 다시 읽는다
    (prompt → profession_pack → parser → docx_builder → engine_validator 순)
v2.12.1 (2026-11-07) — 집필 플랫폼 기본값 문피아
  · [작가 요청] "문피아를 디폴트로 하고 네이버를 선택으로."
  · STEP 3 플랫폼 선택: 문피아(5,000~6,000자)가 항상 기본. 네이버웹소설 등은 선택.
    이전에는 컨셉 카드의 target_platform(아미고는 네이버웹소설)이 기본값을 바꿔
    분량 기준이 4,000~5,000자로 잡혔다. 선택 항목에 분량 범위를 함께 표시하고,
    컨셉 카드 타깃과 다르면 안내 문구를 띄운다
v2.12.0 (2026-11-07) — 최고의 무협 기준표 (객관 판정) · 작가 원고 = 기준점
  · [작가 요청] "채점의 기준은 객관적이야. 부족한 요소. 기준미달." /
    "회별로 끊어서 간다. 버튼은 내가 누른다." — 자동 연속 집필은 만들지 않는다
  · STEP 3 📏 최고의 무협 기준표 패널 (서사 장치 연속성 다음)
      — 버튼 하나로 판정: 필수 8 · 조건부 1(경쟁 규칙) · 권장 2. 결과는 충족/미달/누락/해당 없음
      — 판정관은 Sonnet(집필 Opus와 분리), 인용 대조·위치 확인은 코드
      — 본문이 바뀌면 "다시 판정 필요" 표시 (본문 서명 비교)
      — 기준 미달 항목은 REDO 재집필 지시에 자동 포함
  · 작가 원고 = 기준점 — 📥 원고 불러오기의 기본 동작을 '기준점으로 등록'으로 변경.
    엔진 본문은 그대로 두고 같은 기준표로 나란히 판정, "작가 원고는 충족 · 엔진은 미달"
    항목을 표시. 본문으로 등록하는 기존 기능은 두 번째 버튼으로 유지
  · STEP 1 통합 시작의 원고 파일도 기준점으로 등록 (본문 슬롯에 넣지 않음).
    기준점 원고는 참고 발췌로 기획 프롬프트에 들어간다
  · 정본 기획서 표시 [확정·원고] → [참고·원고]
  · 백업에 standard_results · benchmarks · benchmark_results 포함
v2.11.0 (2026-11-07) — Strength Picker (정본 기획서 하나 → 진단 → 채택)
  · [작가 요청] "파일 하나로 작성하고, 엔진은 그 파일을 파악해서 장점만 당겨오게.
    지금 기획서가 100점 만점이 아니잖아." v2.10.0의 통합 시작은 입력 칸이
    세 개(기획서·메모·원고)에 체크박스 다섯 개라 복잡했고, 기획서를 통째로 따랐다.
  · 🧭 통합 시작 탭 재설계 — 파일 하나 · 버튼 두 개
      ① 기획서 진단 — 표시 없는 원문을 요소 단위(로그라인·인물·학교·대회·사건·결말·
        무공 체계)로 KEEP / IMPROVE / GAP 판정, 강점·약점·보강 제안
      채택표 — 영역·요소·판정·강점·약점·제안·채택. 채택은 원문 유지 / 제안 채택 /
        보류. 기본값은 강점만 '원문 유지', 나머지는 '보류'. 제안 칸은 작가가 직접 고쳐 쓸 수 있다
      ② 채택해서 시작 — 채택표를 최우선 지시로 만들어 컨셉 카드부터 서사 장치까지 생성
  · 기획서 줄 앞 표시를 그대로 따른다 — [확정]·[확정·원고] 고정 / [검토] 작가 결정 /
    [미정] 비워 둠. '작가 방향' 섹션은 자동으로 최우선 지시가 된다
  · 메모·확정 원고 파일·생성 범위는 "추가 입력 (선택)" 접힘 칸으로 이동
  · 기획서 서명에 채택표 포함 — 채택을 바꾸면 이전 산출물에 '이전 기준' 경고
  · 백업에 brief_diagnosis · adoption_block 포함
v2.10.0 (2026-11-07) — Planning Start Pack (기획부터 한 번에 시작)
  · [사고 원인] 아미고의 컨셉 카드·Core Arc·캐릭터 바이블이 작가가 이미 버린
    1차 기획서(v1.0) 위에 만들어져 있었다. 작가가 고친 방향을 넣을 칸이 없었고,
    기획서가 바뀌어도 이전 산출물에 아무 표시가 없었다.
  · STEP 1 🧭 통합 시작 탭 신설 (첫 번째 탭)
    — 기획서 + 작가 방향 메모(최우선) + 확정 원고(여러 개)를 한 번에 입력
    — 한 번의 클릭으로 컨셉 카드 → 초식 바이블 → 스토리라인 →
      세계관 바이블 초안(빈 칸만) → 서사 장치 초안(빈 표만)
    — 원고는 파일 이름의 EP001 / 3화로 회차를 찾아 등록, 출처를 '작가'로 기록
    — 결과 요약과 '작가 결정이 필요한 항목'을 한 화면에 표시
  · 작가 방향 메모(author_direction) — concept_card에도 저장되어 Core Arc·플롯·
    집필·캐릭터 바이블·세계관·서사 장치 프롬프트 최상단에 우선 주입
  · 기획서 버전 추적 — 산출물마다 생성 당시 기획서 서명 기록(artifact_sigs).
    기획서·메모가 바뀌면 STEP 2 상단에 "이전 기획서 기준" 경고
  · 출처 없는 인물 경고 — 기획서·작가 메모에 없는 인물이 컨셉 카드·바이블에
    있으면 STEP 2 상단과 바이블 생성 직후에 표시 (아미고 7/25 강무진, 7/27 서정록 검출)
  · 컨셉 카드 "빈 필드 자동 보강" — 원래 비어 있던 인물 이름 칸은 보강 후 다시 비우고
    새 조연 추가를 막는다 (이름 창작 이중 차단)
  · STEP 2 ⓪ 탭에 📐 서사 장치 편집표 — 사사 대장 / 그릇 각성 / 레퍼런스 차별
  · STEP 3 📥 작가 원고 불러오기 — 회차별 DOCX·TXT 등록 (요약·검수 결과 초기화)
  · STEP 3 📐 서사 장치 연속성 검사 + REDO 재집필 주입
  · 모델 교체 — claude-opus-4-7 → claude-opus-5-5, claude-sonnet-4-6 → claude-sonnet-5-5
    · 5.5는 thinking이 항상 켜지고 max_tokens에 포함된다. 한도 상향:
      Arc 32K→64K / 회차 8K→32K / 구조·분석 6K·4K→16K / 소형 1~2K→8K
    · effort: 집필(Opus) high, 구조·검수(Sonnet) medium — extra_body로 전달
    · 응답이 한도에서 잘리면(stop_reason=max_tokens) 화면에 경고
    · temperature/top_p/top_k는 기존과 같이 사용하지 않는다
  · 프로젝트 백업에 author_direction · episode_meta · artifact_sigs 포함
v2.9.0 (2026-11-06) — 세계 유형 축 + 판타지 수위 다이얼 (World Type Pack)
  · STEP 2에 ⓪ 세계관 바이블 탭 신설 (Core Arc 앞)
    — 세계 유형 선택: 현대 무림형 / 중원 강호형 / 조선 역사형
      (저장 전에는 공식 기본값으로 해석 — F4는 현대 무림, 그 외 중원 강호)
    — 판타지 수위 0~3 + 클라이맥스 구간 수위·시작 회차 (선택)
    — 세계 유형별 바이블 필드 7~10개 입력 칸
    — 📄 기획서에서 빈 칸 초안 채우기 (Sonnet). 이미 입력한 칸은 덮어쓰지
      않는다. 초안은 저장 버튼을 눌러야 반영된다 (작가 확인 단계)
    — 경지·등급 체계는 기존 세계관·무공 대전 칸이 비어 있을 때만 옮겨 적는다
    — 값은 concept_card(world_type · fantasy_level · fantasy_peak_* ·
      world_bible)에 저장되므로 프로젝트 JSON 백업에 자동 포함된다
  · STEP 3 장르 밀도 검사에 concept_card 전달 — 수위별 쿼터 적용
  · STEP 3에 🌐 세계 정합 검사 신설 (A33 — 시대착오·수위 초과, API 미사용)
  · REDO 재집필에 세계 정합 검출 결과 주입
v2.8.1 (2026-11-06) — 원고 서식 재복구 + 헤더 동기화
  · docx_builder v2.8.1 (둥근 따옴표·함초롬바탕·여백 2.0cm 재적용) 연동.
    main.py 코드 변경 없음 — DOCX 빌더 함수 시그니처가 그대로다.
  · 헤더 누락분 정정: v2.7.2(A32 문장 선두 기호 금지 · 구분선 가운데 정렬)는
    prompt.py · engine_validator.py · docx_builder.py만 바뀌어 main.py
    헤더가 v2.7.1에 머물러 있었다. 사이드바 배지는 prompt.py의
    ENGINE_VERSION을 읽으므로 화면 표시는 원래 정상이었다.
v2.7.2 (2026-07-28) — A32 문장 선두 기호 금지 + 구분선 정렬 (main.py 변경 없음)
v2.7.1 (2026-07-27) — STEP 3 작업 순서 직관화 (UI 전용)
  · [사고 원인] STEP 3의 실행 버튼이 세 군데로 흩어져 있고, 화면 순서가
    실제 작업 흐름과 어긋났다. 특히 회차 요약·DOCX 다운로드가 검수보다
    위에 있어 검수 전 원고를 확정본처럼 다루도록 유도했다. 회차 요약은
    다음 회차 플롯의 입력 재료이므로, 재집필 전 원고로 요약을 뜨면 그
    내용이 다음 회차에 그대로 흘러간다. 배치 문제가 데이터 흐름 문제로
    번지는 구조였다.
  · 모든 실행 버튼에 작업 순서 번호 부여
    ① 플롯 생성 → ② 본문 집필 → ③ 규칙 기반 검수 → ④ LLM 깊이 검수
    → ⑤ 약점 보완 재집필(REDO 시) → ⑥ 회차 요약 → ⑦ DOCX 다운로드
  · 회차 선택 직후 진행 순서 안내 + 완료 체크(✅/⬜) 표시
  · 다음에 눌러야 할 버튼을 primary 색으로 자동 강조
  · ⑥ 회차 요약 · ⑦ DOCX 다운로드를 검수 결과 아래로 이동
  · 15금 변환 · 품질 체크(구버전) · 독자 시뮬레이터를
    🧰 보조 도구 (선택 · 순서 무관) 로 분리 — 번호 체계에서 제외
  · STEP 1 서브탭에 "4가지 중 하나만 선택" 안내 추가
  · STEP 2 서브탭에 필수(①②③) / 선택 표기 추가
  · 프롬프트 · 룰 · 검수 로직 변경 없음. 화면 배치와 라벨만 변경
v2.7.0 (2026-07-26) — Martial Codex (성장하는 무공 대전)
  · [사고 원인] martial_bible이 기획서 1회 추출로 끝나고 쓰기 경로가
    없었다. 실측: 작가 원고 EP1에서 8종, EP2에서 4종이 바이블 밖에서
    태어났다. 50화면 200~300종 규모 — 41개 고정 목록으로는 불가능.
  · [정정] 앞서 "바이블에 서술 문장이 오염 등재됐다"고 진단했으나
    실제로는 데이터가 아니라 읽는 쪽의 문제였다.
    _collect_bible_terms가 faction_arts의 signature·training
    서술 필드를 초식명 버킷에 넣고 있었다. 수집기를 수정했다.
  · STEP 2에 ⚔️ 무공 대전 탭 신설
    — 문파별 확장 생성 (12종 배치. 60종 일괄은 토큰 초과로 잘린다)
    — 검수 대기 → 작가 승인 → 병합. 자동 등록 없음
    — 등록 게이트 7종: 관용명 차단 / 중복·유사 / 필수 4필드 /
      한자 철자 충돌 / 등급 정원 / 이름 형식 / 출처 태그
    — 바이블 정화 (서술문 격리, 삭제 아닌 _rejected 이동)
    — 병합 직전 스냅샷 자동 보존 (_snapshots, 최근 5개)
  · 📕 무공 대전 DOCX 별첨 문서 출력
    표지 / 개관 / 경지 서열 / 등급 정의 / 문파별 장 / 무공 상세 /
    기보 / 무기 / 금기 / 용어 색인(한글·한자·영문)
    원고 완료 후 작품 제안서에 그대로 첨부하는 완성 설정집
  · 프로듀서 노트 예시 문구 수정 — "한자 병기 최소화"가 A29와
    정반대 방향으로 유도하고 있었다

v2.6.0 (2026-07-26) — Genre Density Pack (장르 밀도 회복)
  · [사고 패턴 N] 아미고 EP1·EP2 엔진 원고와 작가 원고 정량 대조:
      작가 EP2 — 무공 명명 9종 / 한자 병기 16회 / 내공 어휘 10회
      엔진 EP2 — 무공 명명 0종 / 한자 병기 0회 / 내공 어휘 0회
    그런데 기존 5축 검수는 엔진 원고에 MISE_EN_SCENE 90점,
    작가 원고에 80점 + "글로벌 친화 위반" 감점을 줬다.
    검수기가 장르가 죽은 원고를 더 높게 평가하고 있었다.
  · STEP 3에 🥋 무협 장르 밀도 검사 신설 (API 미사용, 재현성 100%)
    — A29 7개 쿼터 실측표 (무공 명명/병기/3박자/문파/내공/
      의성어/경지). EP1~EP4는 강화 임계값 적용
    — 명명 회피 관용구("이름이 없었다"·"그냥 됐다") 문장 단위 검출
    — PASS가 아니면 자동 펼침. 다른 검사보다 앞에 배치
  · REDO 재집필 프롬프트에 장르 밀도 리포트 **최우선** 주입
  · prompt.py 연동 — A29 무협 밀도 하한 / A30 무공 3박자 문법
    (명명→시연→해설) / A31 강호 좌표 룰 신설.
    EP1~EP4에 WUXIA_OPENING_DENSITY_SPEC 자동 주입
  · engine_validator.py 연동 — 한자 병기 감점 방향 반전,
    이름 붙은 무공 종수·3박자 해설을 MISE_EN_SCENE 배점에 반영
  · 회귀 검증 (아미고 4개 원고):
      작가 EP1/EP2  MISE 80 → 100  · 밀도 PASS 6/7
      엔진 EP1      MISE 87 →  86  · 밀도 WARN 4/7
      엔진 EP2      MISE 90 →  33  · 밀도 FAIL 1/7

v2.5.0 (2026-07-25) — Martial Consistency Scanner
  · STEP 3에 ⚔️ 초식 일관성 검사 신설 (API 미사용, 재현성 100%)
    — 바이블 초식 사용 현황 / 무협 관용명 침입(A28 위반)
    — 바이블 외 초식 후보(즉흥 작명 의심) / 한자 병기 반복
    — A28 위반 또는 초식 0회면 자동 펼침 (조기 경보)
  · REDO 재집필 프롬프트에 초식 검출 결과 자동 주입
  · 캐릭터 바이블 스키마에 martial_system 필드 요구 추가
    — v2.3.1이 이 필드를 읽었으나 생성 지시가 없어 항상 비었던
      배선 구멍 마감 (사고 패턴 L)
  · 🌱 IdeaSeed JSON 탭에 재료 손실 경고 신설 + 변환 프롬프트에
    인물·초식·경지 창작 금지 룰 추가 (사고 패턴 M)

v2.4.0 (2026-07-25) — Brief Material Containers (기획서 재료 그릇)
  · [사고 원인] 기획서 20,908자 중 12,000자만 앞·뒤 절단해 분석하고,
    발췌된 내용조차 담을 필드가 없어 별첨(무공·기보·무기)과
    스토리라인이 전량 소실. 집필 단계에서 LLM이 빈 자리를 무협
    관용구로 창작해 채웠음.
  · STEP 1 기획서 업로드 탭에 섹션 인식 결과 표시 신설
    — 개요/로그라인/기획의도/세계관/캐릭터/시놉시스/스토리라인/
      회차/별첨 별 분량을 업로드 즉시 확인
  · ⚔️ 초식 바이블 추출 버튼 신설 — 무공 분류·유파별 초식·기보·
    무기·금기·대회 규칙을 별도 JSON으로 확보 (편집 가능)
  · 📖 스토리라인 추출 버튼 신설 — 막 구조·오프닝 장면 확보
    (EP1 오프닝이 백지가 되는 문제 해결)
  · session_state에 martial_bible / storyline_acts 신설 +
    프로젝트 백업 대상에 추가
  · 플롯·집필·재집필 호출에 martial_bible 전달 — A28 작가 설정
    우선 룰이 매 회차 작동
  · Core Arc·회차 플롯 호출에 storyline_acts 전달 — 작가가 설계한
    막 구조와 오프닝 장면이 50화 비트 설계의 재료가 됨
  · 12,000자 초과 경고를 안내 문구로 교체 (섹션 압축으로 대체됨)

v2.3.1 (2026-07-25) — Worldbuilding & Martial Registry + Restore Fix
  · [수정] 프로젝트 복원 시 회차 키 타입 불일치 해결
    — JSON은 문자열 키("1"), session_state는 정수 키(1)를 쓰는데
      변환이 없어 복원 후 플롯·본문·검수가 사라진 것처럼 보였음
    — _normalize_episode_keys() 추가로 복원 시 정수 변환
  · 플롯·집필·재집필 호출에 character_bible / episode_plots 전달
    — 세계관 블록과 초식 사전이 매 회차 주입되도록 연결
  · prompt.py 연동: A26 매 회차 확장, A27 초식 일관성 룰,
    IdeaSeed 변환 스키마에 tone_preset·경지 체계 필드 추가

v2.3.0 (2026-07-23) — Youth Target Pack (1020 학원무협 강화)
  · 1020 타깃·장르 진단 UI 신설 (A25·A26, API 미사용)
    — 대사 비율·대사 밀도·묘사 연속·무공/격돌 표현을 표로 표시
    — 1~2화에서 미달 시 자동 펼침 (오프닝 품질 조기 경보)
  · REDO 재집필 시 문체 스캐너 + 1020 진단 결과를 함께 주입
  · prompt.py 연동: A25·A26 룰, EP1 오프닝 규격,
    클리프행어 주인공 축 룰, 플롯 스키마 확장

v2.2.0 (2026-07-23) — Prose Style Scanner + Anti-Measurement Pack
  · 문체 스캐너 UI 신설 — 본문 존재 시 자동 실행 (API 미사용, 무료)
    — A23 계측·리포트체 + A24 설정 재료 반복을 정적 검출
    — 검출 문장을 줄 단위 발췌로 표시, 수정은 하지 않음 (작가 영역)
  · REDO 재집필 시 스캐너 검출 결과를 프롬프트에 자동 주입
    — "막연히 잘 써라"가 아니라 위반 문장을 알고 다시 쓰게 함
  · prompt.py 연동: A23·A24 룰 신설, 바이블 버릇 발동 조건 규칙
  · engine_validator.py 연동: scan_prose_style() /
    format_prose_scan_report() 신설
  · docx_builder.py 연동(v2.1.8 포함): 메타 라인 제거, 빈 단락 제거,
    행간 1.5

v2.1.7 (2026-07-22) — safe_json Array Extraction Fix
  · [핵심] extract_json_block 괄호 탐색 순서 버그 수정
    — 항상 "{"를 먼저 탐색해서, 최상위가 배열([...])인 응답에서
       배열 안의 첫 회차 객체만 추출 → dict로 축소
    — Core Arc(50화 배열)가 isinstance(list) 검사에 걸려
       "Arc 생성 실패 — JSON 해석 불가"로 항상 실패하던 원인
    — 수정: 먼저 등장하는 괄호 타입을 최상위로 간주해 추출
  · safe_json 3단계 잘림 복구 재설계 — 요소 경계 인식 방식
    — 문자열 안의 괄호를 세거나 문자열 중간에서 자르던 약점 제거
    — 50화 중 N화에서 잘려도 앞의 완결된 회차를 온전히 복구
  · Core Arc 실패 시 디버그 표시 강화
    — 실패 단계·에러 내용·응답 앞/끝 2,000자 표시 (잘림 진단용)

v2.1.6 (2026-07-21) — Arc Token Fix
  · MAX_TOKENS_ARC 12000 → 32000 상향
    — 50화 Core Arc 응답이 12000 토큰 한도로 7화 부근에서 잘려
       safe_json 파싱 실패 → "Arc 생성 실패"로 처리되던 문제 해결
    — Extension Arc·Character Bible도 동일 상수 사용으로 함께 안정화
    — Opus 4.7 최대 출력 128K 범위 내, 스트리밍 사용 중이라 안전
  · Arc 생성 결과 처리 개선 — 부분 생성(잘림) 시 있는 만큼 보존하고
    경고 표시, 완전 실패 시 재시도·회차 축소 안내

v2.1.5 (2026-07-21) — Motif Schema Unification
  · build_core_arc_prompt의 narrative_motifs 딕셔너리 인덱싱
    (motifs[0])으로 인한 KeyError: 0 수정
  · build_validation_prompt의 motifs.get("primary") (배열 시
    실패)도 함께 정규화 — 두 함수가 서로 반대 자료형을 가정하던
    구조적 불일치 해소
  · prompt.py에 normalize_motif_list() 헬퍼 추가
    (main.py _normalize_motifs와 동일 로직, 프롬프트 계층용)
  · STEP 2 진단 라인 제거 (복원·카드 인식 정상 확인됨)

v2.1.4 (2026-07-21) — Restore Stability + Diagnostic
  · 프로젝트 불러오기가 rerun마다 반복 복원되던 문제 수정
    — 파일 식별자(_restored_file_sig)로 1회만 복원하도록 가드
  · 복원 완료 후 STEP 2 이동 안내 메시지 추가
  · STEP 2 카드 미인식 시 concept_card 실제 상태를 화면에
    표시하는 진단 라인 추가 (원인 확정 후 제거 예정)

v2.1.3 (2026-07-21) — Concept UX + Schema Fallback
  · 컨셉 카드 하단에 다음 단계(STEP 2) 진행 안내 추가
    — 자동 보강 후 화면이 초기 탭으로 돌아가 "막힌 것처럼"
       보이던 혼란 해소
  · 빈 필수 값(공식·타깃 플랫폼·등급) 자동 점검 및 안내 표시
  · 공식/플랫폼/등급 표시를 경로별 키명 폴백으로 처리
    (IdeaSeed 변환 경로는 wuxia_formula_main,
     아이디어 경로는 formula_key — 키명 불일치로 공란이던 문제)
  · 자동 보강 실패 시 기존 카드 보존 + 명시적 에러 알림
    (기존: 실패 시 카드가 None으로 소실될 수 있었음)

v2.1.2 (2026-07-21) — Hotfix
  · 컨셉 카드가 리스트로 저장될 때 프로젝트 저장부에서 발생하던
    AttributeError('list' object has no attribute 'get') 수정
  · _coerce_concept_card() 헬퍼 추가 — safe_json/직접입력이
    배열([{...}])을 반환해도 첫 dict 원소로 보정
  · concept_card 저장 6개 경로(기획서·아이디어·직접입력·
    IdeaSeed·편집저장·자동보강)에 일괄 적용
  · 프로젝트 저장 블록 title 추출에 dict 타입 가드 추가

v2.1.1 (2026-07-21) — Hotfix
  · 컨셉 카드 표시 시 narrative_motifs 자료형 불일치로 인한
    TypeError(unhashable type: 'slice') 수정
  · _normalize_motifs() 헬퍼 추가 — 배열/딕셔너리/문자열/None
    네 형태를 모두 표시용 리스트로 통일
    (IdeaSeed 변환 경로는 딕셔너리, 아이디어·직접입력 경로는
     배열을 생성하던 이원화 문제 흡수)

v2.1.0 (2026-05-19) — Quality Pack
  · prompt.py에서 ENGINE_VERSION / ENGINE_BUILD_DATE 상수 import
  · ROMANCE_FORMULAS / get_romance_formula_block import 추가
  · 사이드바 Engine Info 표시를 동적 버전으로 전환

v2.0 (2026-05) — Quality Validator + IdeaSeed System
v1.0 (2026-XX) — 초기 무협 엔진
"""
import streamlit as st
import streamlit.components.v1 as _components   # v2.18.0 — 새로고침 경고
from bj_header import render_header  # 공통 헤더 (Writer Engine 기준)
import anthropic
import json
import re
from datetime import datetime as _dt_datetime, timezone as _dt_tz, timedelta as _dt_td


class datetime(_dt_datetime):
    """v2.12.6 — 서버(UTC) 대신 한국 시각(KST, UTC+9)으로 now()를 돌려준다.
    저장 시각·파일 이름·자동 저장본 표시가 작가의 시계와 맞도록."""
    @classmethod
    def now(cls, tz=None):
        return _dt_datetime.now(tz or _dt_tz(_dt_td(hours=9))).replace(tzinfo=None) if tz is None \
            else _dt_datetime.now(tz)

# ──── v2.12.2: 로컬 모듈 최신화 ────
# Streamlit Cloud는 GitHub 변경을 받아도 이미 메모리에 올라간 prompt.py 등을
# 예전 판으로 계속 쓸 수 있다 (v2.9.0~v2.12.1 배포 후 ImportError: WORLD_TYPES).
# 파일 수정 시각이 바뀐 모듈만 다시 읽는다. prompt를 먼저, 그것을 읽는 모듈을 뒤에.
import importlib as _bj_il
import os as _bj_os
import sys as _bj_sys
for _bj_name in ("prompt", "profession_pack", "parser", "docx_builder", "engine_validator"):
    _bj_mod = _bj_sys.modules.get(_bj_name)
    if _bj_mod is None or not getattr(_bj_mod, "__file__", None):
        continue
    try:
        _bj_mt = _bj_os.path.getmtime(_bj_mod.__file__)
        if getattr(_bj_mod, "_bj_mtime", None) != _bj_mt:
            _bj_mod = _bj_il.reload(_bj_mod)
            _bj_mod._bj_mtime = _bj_mt
    except Exception:
        pass

from prompt import (
    SYSTEM_PROMPT,
    ENGINE_VERSION,                        # v2.1.0 신규
    ENGINE_BUILD_DATE,                     # v2.1.0 신규
    build_system_prompt,
    build_parse_brief_prompt,
    build_martial_bible_prompt,           # v2.4.0 신규
    build_storyline_extract_prompt,       # v2.4.0 신규
    build_martial_codex_expansion_prompt, # v2.7.0 신규
    MARTIAL_CODEX_TIERS,                  # v2.7.0 신규
    extract_brief_sections,               # v2.4.0 신규
    compress_brief_for_prompt,            # v2.4.0 신규
    build_brief_to_seed_prompt,           # v2.0 신규
    build_brief_episode_extraction_prompt, # v2.0 신규
    build_generate_concept_prompt,
    build_augment_concept_prompt,
    build_core_arc_prompt,
    build_extension_arc_prompt,
    build_extension_outline_prompt,   # v2.12.3
    build_core_arc_outline_prompt,    # v2.12.3
    build_arc_revision_block,         # v2.16.0
    ARC_CHUNK_SIZE,                   # v2.12.3
    EXTENSION_CHUNK_SIZE,             # v2.12.3
    build_plant_payoff_prompt,
    build_character_bible_prompt,
    build_episode_plot_prompt,
    build_episode_write_prompt,
    build_rating_convert_prompt,
    build_alternative_scene_prompt,
    build_quality_check_prompt,
    build_episode_summary_prompt,
    build_reader_simulation_prompt,
    WUXIA_FORMULAS,
    PROTAGONIST_TYPES,
    NARRATIVE_TONE_PRESETS,
    READER_PERSONAS,
    NARRATIVE_MOTIFS,
    PLATFORM_LENGTH,
    match_formulas,
    get_platform_length,
    # v2.0 신규
    WUXIA_CHARACTER_ROLES,
    WUXIA_HERO_MIND_FLOW,
    WUXIA_VALIDATION_WEIGHTS,
    WUXIA_MARKET_DATA,
    VALIDATION_THRESHOLDS,
    get_protagonist_subtype_block,
    get_character_role_block,
    get_stage_for_episode,
    detect_wuxia_work_orientation,
    build_wuxia_formula_strategy_block,
    build_wuxia_motif_block,
    build_wuxia_character_role_block,
    build_wuxia_mind_flow_arc_block,
    build_wuxia_market_viability_block,
    build_wuxia_ideaseed_to_concept_prompt,
    build_validation_prompt,
    build_episode_redo_prompt,
    # v2.1.0 신규
    ROMANCE_FORMULAS,
    get_romance_formula_block,
    # v2.3.0 신규
    is_youth_target,
    # v2.9.0 신규 — 세계 유형 · 판타지 수위
    WORLD_TYPES,
    FANTASY_LEVELS,
    resolve_world_type,
    resolve_fantasy_level,
    build_world_bible_prompt,
    build_world_bible_block,
    build_fantasy_level_block,
    # v2.10.0 신규 — 통합 시작 · 서사 장치
    build_author_direction_block,
    build_canon_excerpt,
    # v2.12.0 신규 — 최고의 무협 기준표
    build_standard_check_prompt,
    # v2.14.0 신규 — 기준 미달 보정
    build_length_extend_prompt,
    build_k1_fix_prompt,
    build_length_trim_prompt,   # v2.14.2
    # v2.15.0 — 연속성 대장
    build_ledger_extract_prompt,
    build_continuity_block,
    ledger_done_text,
    find_name_placeholders,                # v2.17.0 — 단역 이름 자동 부여
    generate_minor_names,
    apply_minor_names,
    parse_minor_names_text,
    _fix_josa,
    build_length_insert_prompt,            # v2.17.1 — 절약형 분량 보강
    ledger_state_text,                     # v2.19.0 — 상태 장부
    build_glossary_draft,                  # v2.19.0 — 세계관 사전 초안
    glossary_append_from_ledger, GLOSSARY_AUTO_HEADER,   # v2.29.0 — 용어사전 자동 덧붙임
    collect_open_items,                    # v2.22.0 — 미정 해결
    build_resolve_open_item_prompt,
    normalize_hook_schedule, hook_schedule_check, hooks_for_episode,   # v2.23.0 — 떡밥 스케줄
    build_hook_block, hook_schedule_text, build_hook_schedule_prompt,
    build_narrative_devices_prompt,
    build_narrative_device_block,
    NARRATIVE_DEVICE_FIELDS,
    # v2.11.0 신규 — 정본 기획서 진단 · 채택
    parse_tagged_brief,
    build_brief_diagnosis_prompt,
    diagnosis_rows,
    compose_adoption_block,
    DIAG_VERDICTS,
    DIAG_CHOICES,
)
from profession_pack import (
    PROFESSION_PACK,
    detect_profession_category,
    detect_protagonist_type,
    build_profession_block,
    build_multi_profession_block,
    build_protagonist_type_detail_block,
    auto_inject_profession_blocks,
)
from parser import parse_brief, split_episodes   # v2.19.0 split_episodes
from docx_builder import (
    build_episode_docx, build_season_docx, build_proposal_docx,
    build_martial_codex_docx,           # v2.7.0 신규
    build_glossary_docx,                # v2.29.0 신규
)
# v2.0 자가 검수 엔진
from engine_validator import (
    VALIDATION_MODES,
    compute_episode_validation_score,
    detect_transition_episodes,
    get_validation_mode_for_episode,
    generate_material_usage_report,
    summarize_cumulative_25,
    collect_hanja_terms,            # v2.27.0
    scan_prose_style,               # v2.2.0 신규
    format_prose_scan_report,       # v2.2.0 신규
    scan_martial_consistency,       # v2.5.0 신규
    format_martial_scan_report,     # v2.5.0 신규
    scan_wuxia_density,             # v2.6.0 신규
    format_wuxia_density_report,    # v2.6.0 신규
    sanitize_martial_bible,         # v2.7.0 신규
    merge_martial_codex,            # v2.7.0 신규
    format_codex_merge_report,      # v2.7.0 신규
    diagnose_youth_target,          # v2.3.0 신규
    format_youth_diagnosis_report,  # v2.3.0 신규
    scan_world_consistency,         # v2.9.0 신규
    format_world_consistency_report,  # v2.9.0 신규
    scan_device_continuity,         # v2.10.0 신규
    format_device_continuity_report,  # v2.10.0 신규
    find_unsourced_characters,      # v2.10.0 신규
    evaluate_episode_standard,      # v2.12.0 신규
    format_standard_report,         # v2.12.0 신규
    standard_text_sig,              # v2.12.0 신규
    scan_meta_leaks,                # v2.15.0
    cross_episode_repetition,       # v2.15.0
    hanja_variants,                 # v2.15.0
    series_check,                   # v2.15.0,
    style_scan, parse_symbol_rules, roster_gaps, STYLE_LABELS,   # v2.19.0
    supplement_issues,                     # v2.31.0 — 보강 문단 거름망
    format_dialogue_paragraphs, dialogue_layout_issues,           # v2.20.0
)


# ══════════════════════════════════════════════
# Page Config
# ══════════════════════════════════════════════
st.set_page_config(
    page_title="BLUE JEANS · Wuxia Engine",
    page_icon="👖",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ══════════════════════════════════════════════
# CSS (블루진 디자인 시스템 완전 복제 from v2.6)
# ══════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css');
@import url('https://cdn.jsdelivr.net/gh/projectnoonnu/2408-3@latest/Paperlogy.css');
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&display=swap');

:root {
    --navy: #191970;
    --y: #FFCB05;
    --bg: #F7F7F5;
    --card: #FFFFFF;
    --card-border: #E2E2E0;
    --t: #1A1A2E;
    --r: #D32F2F;
    --g: #2EC484;
    --dim: #8E8E99;
    --light-bg: #EEEEF6;
    --display: 'Playfair Display', 'Paperlogy', 'Georgia', serif;
    --heading: 'Paperlogy', 'Pretendard', sans-serif;
    --body: 'Pretendard', -apple-system, sans-serif;
}
html, body, [class*="css"] {
    font-family: var(--body) !important;
    color: var(--t);
}
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"],
[data-testid="stMainBlockContainer"], [data-testid="stHeader"],
[data-testid="stBottom"], [data-testid="stSidebar"] {
    background-color: var(--bg) !important;
    color: var(--t) !important;
}
.brand-header {
    text-align: center;
    padding: 2rem 0 1.5rem;
    border-bottom: 2px solid var(--y);
    margin-bottom: 1.5rem;
}
.brand-header .company {
    font-family: var(--display);
    font-weight: 900; font-size: 0.85rem;
    letter-spacing: 0.35em; color: var(--navy);
    margin-bottom: 0.25rem;
}
.brand-header .engine {
    font-family: var(--heading);
    font-weight: 700; font-size: 1.6rem;
    letter-spacing: 0.5em; color: var(--navy);
    margin-bottom: 0.3rem;
}
.brand-header .tagline {
    font-family: var(--body);
    font-weight: 300; font-size: 0.7rem;
    letter-spacing: 0.3em; color: var(--dim);
}
.section-header {
    background: var(--y);
    padding: 8px 16px; border-radius: 4px;
    margin: 1.2rem 0 0.6rem; display: inline-block;
}
.section-header span {
    font-family: var(--heading);
    font-weight: 700; color: var(--navy);
    font-size: 0.85rem; letter-spacing: 0.05em;
}
.stButton > button {
    background: var(--navy) !important;
    color: #FFFFFF !important;
    border: none !important;
    font-family: var(--heading) !important;
    font-weight: 600 !important;
    letter-spacing: 0.05em !important;
    border-radius: 6px !important;
    padding: 0.5rem 1.5rem !important;
}
.stButton > button:hover {
    background: var(--y) !important;
    color: var(--navy) !important;
}
.stTabs [data-baseweb="tab-list"] {
    gap: 0;
    border-bottom: 2px solid var(--card-border);
}
.stTabs [data-baseweb="tab"] {
    font-family: var(--heading) !important;
    font-weight: 600 !important;
    color: var(--dim) !important;
    font-size: 0.9rem !important;
    padding: 0.8rem 2rem !important;
}
.stTabs [aria-selected="true"] {
    color: var(--navy) !important;
    border-bottom: 3px solid var(--y) !important;
}
.stProgress > div > div {
    background-color: var(--y) !important;
}
textarea { font-family: var(--body) !important; font-size: 0.9rem !important; }
.rating-badge-19 {
    background: var(--r); color: white;
    padding: 2px 8px; border-radius: 4px;
    font-size: 0.75rem; font-weight: 700;
}
.rating-badge-15 {
    background: var(--g); color: white;
    padding: 2px 8px; border-radius: 4px;
    font-size: 0.75rem; font-weight: 700;
}
.seq {
    display: inline-block;
    background: var(--navy); color: #FFFFFF !important;
    padding: 2px 10px; border-radius: 12px;
    font-family: var(--heading);
    font-weight: 700; font-size: 0.75rem;
    letter-spacing: 0.03em; margin-right: 6px;
}
.sub-tab-header {
    font-family: var(--heading);
    font-weight: 700; color: var(--navy);
    font-size: 1rem; margin: 1rem 0 0.5rem;
    padding-bottom: 0.3rem;
    border-bottom: 1px solid var(--card-border);
}
.mode-card {
    background: var(--card);
    border: 1px solid var(--card-border);
    border-radius: 8px;
    padding: 1rem;
    margin: 0.5rem 0;
}
.version-badge {
    display: inline-block;
    background: var(--light-bg);
    color: var(--navy);
    padding: 3px 10px;
    border-radius: 12px;
    font-family: var(--heading);
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.05em;
}
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════
# Brand Header
# ══════════════════════════════════════════════
render_header("WUXIA ENGINE", tagline="MARTIAL ARTS FICTION")


# ══════════════════════════════════════════════
# API Client & Model
# ══════════════════════════════════════════════
MODEL_OPUS = "claude-opus-5-5"      # v2.10.0 — 집필 (temperature/top_p/top_k 금지 · thinking 상시)
MODEL_SONNET = "claude-sonnet-5-5"  # v2.10.0 — 구조 분석·자가 검수
# v2.10.0: 5.5 모델은 thinking이 항상 켜져 있고 그 분량이 max_tokens에 포함된다.
#   4.7 시절 한도(회차 8,000)를 그대로 두면 본문이 생각에 밀려 잘린다.
MAX_TOKENS_ARC = 64000
MAX_TOKENS_EPISODE = 32000
MAX_TOKENS_STRUCTURE = 16000
MAX_TOKENS_ANALYSIS = 16000
MAX_TOKENS_SMALL = 8000
# effort — 집필은 high, 구조 추출·검수는 medium. output_config는 extra_body로 보낸다
#   (SDK 버전과 무관하게 동작)
MODEL_EFFORT = {MODEL_OPUS: "medium", MODEL_SONNET: "low"}   # v2.24.0 — 비용 절감 (high는 생각 토큰이 출력값으로 크게 붙음)


# v2.24.0 — 호출별 사용량·비용 기록 (단가: 100만 토큰당 USD, 2026-11 Claude 가격표 기준)
PRICE = {MODEL_OPUS: {"in": 4.0, "out": 20.0, "cr": 0.20, "cw": 8.0},      # cw = 1시간 캐시 쓰기
         MODEL_SONNET: {"in": 2.0, "out": 10.0, "cr": 0.10, "cw": 4.0}}
WEB_SEARCH_USD = 0.01


def _log_usage(model, usage, label=""):
    try:
        S = st.session_state
        g = lambda k: int(getattr(usage, k, 0) or 0)
        inp, out, cr, cw = g("input_tokens"), g("output_tokens"), g("cache_read_input_tokens"), g("cache_creation_input_tokens")
        srv = getattr(usage, "server_tool_use", None)
        ws = int(getattr(srv, "web_search_requests", 0) or 0) if srv else 0
        pr = PRICE.get(model, PRICE[MODEL_OPUS])
        usd = (inp * pr["in"] + out * pr["out"] + cr * pr["cr"] + cw * pr["cw"]) / 1e6 + ws * WEB_SEARCH_USD
        log = list(S.get("api_usage") or [])
        log.append({"at": datetime.now().strftime("%m-%d %H:%M:%S"), "model": "Opus" if model == MODEL_OPUS else "Sonnet",
                    "label": label or S.get("_usage_label", ""), "in": inp, "out": out, "cache_read": cr,
                    "cache_write": cw, "search": ws, "usd": round(usd, 4)})
        S.api_usage = log[-2000:]
    except Exception:
        pass


@st.cache_resource
def get_client():
    return anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])


CACHE_MARK = "<<<CACHE>>>"


def call_claude(prompt, max_tokens=MAX_TOKENS_STRUCTURE, model=None, system=None):
    if model is None:
        model = MODEL_SONNET
    if system is None:
        system = SYSTEM_PROMPT
    client = get_client()
    full = []
    # v2.24.0 — 프롬프트 캐싱: '<<<CACHE>>>' 앞부분(매번 같은 설정집)은 캐시에 두고 다시 읽을 때 5%만 낸다
    if CACHE_MARK in prompt:
        _head, _tail = prompt.split(CACHE_MARK, 1)
        content = [{"type": "text", "text": _head, "cache_control": {"type": "ephemeral", "ttl": "1h"}},
                   {"type": "text", "text": _tail or " "}]
    else:
        content = prompt
    kwargs = dict(
        model=model,
        max_tokens=max_tokens,
        system=[{"type": "text", "text": system}],
        messages=[{"role": "user", "content": content}],
    )
    effort = MODEL_EFFORT.get(model)
    if effort:
        kwargs["extra_body"] = {"output_config": {"effort": effort}}
    with client.messages.stream(**kwargs) as stream:
        # text_stream은 텍스트 조각만 내보낸다 (thinking 블록은 자동 제외)
        for text in stream.text_stream:
            full.append(text)
        try:
            _final = stream.get_final_message()
            _log_usage(model, getattr(_final, "usage", None))
            st.session_state["_last_stop"] = getattr(_final, "stop_reason", "")
            if getattr(_final, "stop_reason", "") == "max_tokens":
                st.warning(
                    f"⚠️ 응답이 길이 한도({max_tokens:,} 토큰)에서 잘렸습니다. "
                    "결과 끝부분이 비었을 수 있습니다. 다시 생성해 주세요."
                )
        except Exception:
            pass
    return "".join(full)


def _glossary_text():
    """v2.29.0 — 용어사전 전체: 작가 확정본 + 이번 실행에서 엔진이 덧붙였지만 아직 칸에 옮기지 않은 줄."""
    S = st.session_state
    base = S.get("canon_glossary") or ""
    pend = S.get("_glossary_pending") or []
    if not pend:
        return base
    head = "" if GLOSSARY_AUTO_HEADER in base else ((("\n\n" if base.strip() else "") + GLOSSARY_AUTO_HEADER))
    return base.rstrip() + head + "\n" + "\n".join(pend)


def _glossary_flush():
    """덧붙일 줄을 사전 칸에 옮긴다. 사전 입력 칸이 그려지기 전에만 부른다(위젯 값 변경 제한)."""
    S = st.session_state
    if S.get("_glossary_pending"):
        S["canon_glossary"] = _glossary_text()
        S["_glossary_pending"] = []


def _glossary_absorb(ep, entry):
    """v2.29.0 — 대장 한 회분에서 사전에 없는 용어를 뽑아 덧붙일 줄에 쌓는다 (LLM 호출 없음)."""
    S = st.session_state
    _, added = glossary_append_from_ledger(_glossary_text(), entry, ep)
    if added:
        S["_glossary_pending"] = list(S.get("_glossary_pending") or []) + added
        S["_glossary_added_last"] = {"ep": int(ep), "lines": added}
    return added


def _hanja_terms():
    """v2.27.0 — 설정 자료에서 '한글(漢字)' 용어를 모은다."""
    S = st.session_state
    return collect_hanja_terms(S.get("brief_text"), S.get("martial_bible"), S.get("concept_card"),
                               _glossary_text(), S.get("canon_locks"))


def _prior_text(ep, rating="15금"):
    S = st.session_state
    slot = (S.get("episodes_19") if rating == "19금" else S.get("episodes_15")) or {}
    return "\n".join(str(v) for k, v in slot.items() if str(k).isdigit() and int(k) < int(ep) and v)


_END_OK = set('.!?…"\'”’」』)])*—')


def _looks_cut(text):
    """v2.25.1 — 본문이 문장 중간에서 끊겼는가 (응답 길이 한도에서 잘렸거나 마지막 글자가 문장 끝이 아님)."""
    t = (text or "").rstrip()
    if not t:
        return True
    return st.session_state.get("_last_stop") == "max_tokens" or t[-1] not in _END_OK


def call_claude_opus(prompt, max_tokens=MAX_TOKENS_EPISODE, system=None):
    return call_claude(prompt, max_tokens=max_tokens, model=MODEL_OPUS, system=system)


def call_claude_research(prompt, max_tokens=MAX_TOKENS_STRUCTURE, model=None, max_searches=5):
    """v2.22.0 — 웹 검색 도구를 켠 호출 (Anthropic 서버 도구 web_search_20250305).

    서버가 검색을 돌리다 pause_turn으로 멈추면 그 내용을 이어 붙여 다시 보낸다 (최대 3번).
    Returns: (텍스트, [{"title","url"}], 검색 사용 여부). 검색이 막힌 계정이면 검색 없이 다시 호출한다.
    """
    model = model or MODEL_OPUS
    client = get_client()
    prompt = prompt.replace(CACHE_MARK, "")
    messages = [{"role": "user", "content": prompt}]
    tools = [{"type": "web_search_20250305", "name": "web_search", "max_uses": int(max_searches)}]
    texts, sources, used = [], [], False
    try:
        for _ in range(4):
            kw = dict(model=model, max_tokens=max_tokens, system=SYSTEM_PROMPT, messages=messages, tools=tools)
            effort = MODEL_EFFORT.get(model)
            if effort:
                kw["extra_body"] = {"output_config": {"effort": effort}}
            resp = client.messages.create(**kw)
            _log_usage(model, getattr(resp, "usage", None))
            for b in (resp.content or []):
                bt = getattr(b, "type", "")
                if bt == "text":
                    texts.append(getattr(b, "text", "") or "")
                    for c in (getattr(b, "citations", None) or []):
                        u, t = getattr(c, "url", ""), getattr(c, "title", "")
                        hit = next((x for x in sources if x["url"] == u), None)
                        if hit:
                            hit.pop("unused", None)          # 결과로 받았다가 실제로 인용한 출처
                        elif u:
                            sources.append({"title": t or u, "url": u})
                elif bt == "server_tool_use":
                    used = True
                elif bt == "web_search_tool_result":
                    for r in (getattr(b, "content", None) or []):
                        u, t = getattr(r, "url", ""), getattr(r, "title", "")
                        if u and all(x["url"] != u for x in sources):
                            sources.append({"title": t or u, "url": u, "unused": True})
            if getattr(resp, "stop_reason", "") != "pause_turn":
                break
            messages = messages + [{"role": "assistant", "content": resp.content}]
        cited = [x for x in sources if not x.get("unused")]
        return "".join(texts), (cited or sources[:5]), used
    except Exception as ex:
        msg = str(ex)
        if "web_search" in msg or "tool" in msg.lower():
            st.caption(f"웹 검색을 쓸 수 없어 검색 없이 만듭니다 ({msg[:80]})")
            return call_claude(prompt, max_tokens=max_tokens, model=model), [], False
        raise


def generate_arc_chunked(state_key, outline_key, ep_start, total, outline_prompt_fn,
                         chunk_prompt_fn, from_scratch, label="Arc"):
    """v2.12.3 — Arc 분할 생성 (Core·Extension 공통).

    뼈대 1회 → ARC_CHUNK_SIZE화씩 생성. 구간마다 st.session_state[state_key]에 저장한다.
    구간 응답은 범위 밖·중복을 버리고 앞에서부터 빈틈없이 이어진 회차만 채택한다.
    같은 구간을 두 번 연속 못 받으면 멈춘다 (저장된 회차는 남는다).
    Returns: 저장된 회차 수
    """
    ep_end = ep_start + total - 1
    if from_scratch:
        st.session_state[state_key] = []
        st.session_state[outline_key] = []
    arc = [x for x in (st.session_state.get(state_key) or []) if isinstance(x, dict)]
    outline = st.session_state.get(outline_key) or []
    if not outline:
        with st.spinner(f"① {label} 뼈대 설계 중..."):
            o = safe_json(call_claude_opus(outline_prompt_fn(), max_tokens=MAX_TOKENS_EPISODE))
        outline = [x for x in o if isinstance(x, dict)] if isinstance(o, list) else []
        st.session_state[outline_key] = outline
    outline_txt = "\n".join(
        f"EP{x.get('ep')} [{x.get('act', '')}] {x.get('title', '')} — {x.get('one_line', '')}"
        for x in outline
    )
    prog = st.progress(0.0, text=f"{label} 생성 중...")
    fails = 0
    while len(arc) < total:
        s_ep = ep_start + len(arc)
        e_ep = min(s_ep + ARC_CHUNK_SIZE - 1, ep_end)
        prev, older = arc[-ARC_CHUNK_SIZE:], arc[:-ARC_CHUNK_SIZE]
        prev_txt = "\n".join(
            f"EP{x.get('ep')} {x.get('title', '')} — 클리프행어: {x.get('cliffhanger', '')}" for x in older
        )
        if prev:
            prev_txt += ("\n" if prev_txt else "") + json.dumps(prev, ensure_ascii=False)
        prog.progress(len(arc) / total, text=f"② {label} EP{s_ep}~EP{e_ep} 설계 중...")
        p = safe_json(call_claude_opus(chunk_prompt_fn(s_ep, e_ep, outline_txt, prev_txt),
                                       max_tokens=MAX_TOKENS_ARC))
        got = [x for x in p if isinstance(x, dict)] if isinstance(p, list) else []
        got = sorted([x for x in got if str(x.get("ep", "")).isdigit() and s_ep <= int(x["ep"]) <= e_ep],
                     key=lambda x: int(x["ep"]))
        take, seen = [], set()
        for x in got:
            n = int(x["ep"])
            if n in seen:
                continue
            seen.add(n)
            if n == s_ep + len(take):
                x["ep"] = n
                take.append(x)
            else:
                break
        if not take:
            fails += 1
            if fails >= 2:
                st.error(f"{label} EP{s_ep}~EP{e_ep} 구간을 두 번 연속 받지 못했습니다. "
                         f"지금까지 {len(arc)}화는 저장되어 있습니다. '이어서 생성'을 눌러 주세요.")
                break
            continue
        fails = 0
        arc += take
        st.session_state[state_key] = arc
        autosave_project(f"{label} EP{ep_start}~EP{ep_start + len(arc) - 1}")   # v2.12.5
    prog.progress(min(1.0, len(arc) / total), text=f"{label} {len(arc)}/{total}화")
    if len(arc) >= total:
        st.success(f"✅ {label} {len(arc)}화 생성 완료 (EP{ep_start}~EP{ep_start + len(arc) - 1})")
    return len(arc)


def safe_json(raw, debug=False):
    """JSON 추출 & 파싱 — v2.0 강화판.

    3단계 폴백:
    1단계: 표준 JSON 추출 (마크다운 / trailing comma 처리)
    2단계: 한국어 가이드 문구 제거 (예: "등에서 선택", "중 하나")
    3단계: 잘린 JSON 자동 복구 (닫히지 않은 괄호 보강)

    Args:
        raw: LLM 원본 응답
        debug: True면 실패 시 (None, error_info) 튜플 반환

    Returns:
        파싱된 dict/list 또는 None (debug=True면 (result, info))
    """
    error_info = {"raw_length": len(raw) if raw else 0, "stage_failed": None, "error": None}

    if not raw:
        error_info["stage_failed"] = "empty_input"
        return (None, error_info) if debug else None

    # ── 0단계: 마크다운 코드 블록 제거 ──
    cleaned = re.sub(r"```(?:json)?\s*", "", raw, flags=re.IGNORECASE)
    cleaned = re.sub(r"```\s*$", "", cleaned, flags=re.MULTILINE).strip()

    # ── JSON 블록 추출 헬퍼 (v2.1.7 수정) ──
    # 기존 버그: 항상 "{"를 먼저 탐색해서, 최상위가 배열([...])인 응답에서
    # 배열 안의 첫 번째 객체({...})만 잘라내는 문제가 있었음.
    # → Core Arc(50화 배열)가 dict 하나로 축소되어 "Arc 생성 실패" 발생.
    # 수정: 텍스트에서 먼저 등장하는 괄호 타입을 최상위로 간주하고
    # 그 타입만으로 짝을 맞춰 추출한다.
    def extract_json_block(text):
        positions = [(text.find(c), c) for c in "{["]
        positions = [(p, c) for p, c in positions if p >= 0]
        if not positions:
            return None
        start, top_open = min(positions)
        open_c, close_c = ("[", "]") if top_open == "[" else ("{", "}")
        depth = 0
        in_string = False
        escape = False
        for i in range(start, len(text)):
            ch = text[i]
            if escape:
                escape = False
                continue
            if ch == "\\":
                escape = True
                continue
            if ch == '"':
                in_string = not in_string
                continue
            if in_string:
                continue
            if ch == open_c:
                depth += 1
            elif ch == close_c:
                depth -= 1
                if depth == 0:
                    return text[start:i + 1]
        return None  # 닫는 괄호 없음 → 잘린 응답, 3단계에서 복구

    block = extract_json_block(cleaned)
    if block:
        cleaned = block

    # ── 제어 문자 제거 + trailing comma 정리 ──
    cleaned = "".join(ch for ch in cleaned if ch >= " " or ch in "\n\r\t")
    cleaned = re.sub(r",(\s*[}\]])", r"\1", cleaned)

    # ── 1단계: 표준 파싱 시도 ──
    try:
        return (json.loads(cleaned), error_info) if debug else json.loads(cleaned)
    except json.JSONDecodeError as e1:
        error_info["stage_failed"] = "stage1_standard"
        error_info["error"] = str(e1)

    # ── 2단계: 한국어 가이드 문구 제거 후 재시도 ──
    # 예: "narrative_motifs": ["혈수", "기연" 등에서 선택]
    # → "narrative_motifs": ["혈수", "기연"]
    guide_patterns = [
        r'\s*등에서\s*선택',
        r'\s*중\s*하나',
        r'\s*중\s*1개',
        r'\s*중\s*1[~~-]\d+개',
        r'\s*등\s*가능',
        r'\s*해당되는?\s*것',
        r'\s*해당하는?\s*것',
        r'\s*없으면\s*빈\s*문자열',
        r'\s*없으면\s*[""]"]',
    ]
    cleaned_v2 = cleaned
    for pat in guide_patterns:
        cleaned_v2 = re.sub(pat, '', cleaned_v2)
    # trailing comma 다시 정리
    cleaned_v2 = re.sub(r",(\s*[}\]])", r"\1", cleaned_v2)

    try:
        return (json.loads(cleaned_v2), error_info) if debug else json.loads(cleaned_v2)
    except json.JSONDecodeError as e2:
        error_info["stage_failed"] = "stage2_guide_removal"
        error_info["error"] = str(e2)

    # ── 3단계: 잘린 JSON 자동 복구 (v2.1.7 재설계) ──
    # LLM 응답이 토큰 한도로 중간에서 잘린 경우.
    # 기존 방식의 약점 두 가지를 함께 수정:
    #   1) count("{")로 괄호 수를 세면 문자열 안의 괄호까지 세어 오판
    #   2) rfind(",")로 자르면 문자열 중간에서 잘려 따옴표 짝이 깨짐
    # 새 방식: 문자열 인식 스캔으로 "완결된 요소"의 경계마다 위치를
    # 기록해 두고, 잘림이 감지되면 마지막 완결 요소까지만 남긴 뒤
    # 그 시점의 열린 괄호를 순서대로 닫는다.
    # → 50화 중 31화에서 잘려도 앞의 30화를 온전히 살려낸다.
    start3 = min(
        [p for p in (cleaned_v2.find("{"), cleaned_v2.find("[")) if p >= 0],
        default=-1,
    )
    if start3 < 0:
        error_info["stage_failed"] = "stage3_no_json_start"
        return (None, error_info) if debug else None

    text3 = cleaned_v2[start3:]
    stack = []            # 현재 열려 있는 괄호 스택
    in_str = False
    esc = False
    last_safe = 0         # 마지막 완결 요소의 끝 위치 (exclusive)
    stack_at_safe = []    # 그 시점의 열린 괄호 스택 (복구용)
    for i, ch in enumerate(text3):
        if esc:
            esc = False
            continue
        if ch == "\\":
            esc = True
            continue
        if ch == '"':
            in_str = not in_str
            continue
        if in_str:
            continue
        if ch in "[{":
            stack.append(ch)
        elif ch in "]}":
            if stack:
                stack.pop()
            # 닫는 괄호 직후는 항상 문자열 밖의 안전한 절단 지점
            # (중첩 깊이와 무관하게 기록해야 깊은 곳에서 잘린 경우도 복구 가능)
            last_safe = i + 1
            stack_at_safe = list(stack)
            if not stack:
                break

    if stack:
        # 잘림 발생 — 완결 요소가 하나도 없으면 복구 불가
        if last_safe == 0:
            error_info["stage_failed"] = "stage3_no_complete_element"
            return (None, error_info) if debug else None
        cleaned_v3 = text3[:last_safe].rstrip().rstrip(",")
        for br in reversed(stack_at_safe):
            cleaned_v3 += "]" if br == "[" else "}"
    else:
        cleaned_v3 = text3[:last_safe]

    # trailing comma 정리 후 파싱
    cleaned_v3 = re.sub(r",(\s*[}\]])", r"\1", cleaned_v3)
    try:
        return (json.loads(cleaned_v3), error_info) if debug else json.loads(cleaned_v3)
    except json.JSONDecodeError as e3:
        error_info["stage_failed"] = "stage3_truncation_recovery"
        error_info["error"] = str(e3)

    return (None, error_info) if debug else None


# ══════════════════════════════════════════════
# Session State
# ══════════════════════════════════════════════
defaults = {
    "concept_card": {},
    "core_arc": [],
    "core_arc_summaries": [],
    "extension_arc": [],
    "extension_outline": [],      # v2.12.3
    "core_outline": [],           # v2.12.3
    "bundle_downloaded": [],      # v2.13.0 — 받은 묶음 ("15금:1-5")
    "batch_log": [],              # v2.13.0 — 마지막 몰아쓰기 결과
    "bundle_unit_val": 5,         # v2.13.0
    "batch_active": None,         # v2.13.2 — 진행 중인 몰아쓰기 계획 (세션 전용, 백업 제외)
    "fix_active": None,           # v2.14.0 — 진행 중인 보정 계획 (세션 전용)
    "fix_log": [],                # v2.14.0
    "episode_versions": {},       # v2.14.0 — {ep: [{text, at, reason, rating, chars}]}
    "continuity_ledger": {},      # v2.15.0 — {ep: 연속성 대장 한 회분}
    "core_arc_versions": [],      # v2.16.0 — 구간 재설계 전 Core Arc (최근 5개)
    "rev_active": None,           # v2.16.0 — 진행 중인 구간 재설계 (세션 전용)
    "canon_locks": "",            # v2.15.0 — 작가 설정 잠금 (최우선)
    "minor_names": {},            # v2.17.0 — 단역 이름표 {"1학년 A": "변한결"}
    "canon_glossary": "",         # v2.19.0 — 세계관 사전 (작가 확정본)
    "open_items_custom": "",      # v2.22.0 — 작가가 적은 풀 질문 (한 줄에 하나)
    "open_item_proposals": {},    # v2.22.0 — {항목: {"options","recommend","research_notes","sources","at"}}
    "resolved_items": [],         # v2.22.0 — 채택해 닫은 항목
    "hook_schedule": [],          # v2.23.0 — 떡밥 스케줄 [{"id","question","plant","reveals","pay","how"}]
    "hook_block": 5,              # v2.23.0 — 회수 단위 (5화 / 10화)
    "ledger_active": None,        # v2.15.0 — 대장 일괄 생성 진행 (세션 전용)
    "extension_mode": "bridge",
    "extension_eps": 50,
    "plant_map_core": {},
    "plant_map_extension": {},
    "character_bible": {},
    "episode_plots": {},
    "episodes_19": {},
    "episodes_15": {},
    "episode_summaries": {},
    "quality_reports": {},
    "producer_note": "",
    "style_dna": "",
    "style_strength": "중",
    "brief_text": "",
    # v2.0 자가 검수
    "validation_mode": "auto_until_25",
    "validation_results": {},      # {ep_number: validation_result_dict}
    "post_25_decided": False,      # 26화 이후 모드 결정 여부
    # v2.0 IdeaSeed
    "wuxia_idea_seed_data": None,  # 업로드된 IdeaSeed JSON dict
    # v2.1.4 복원 가드
    "_restored_file_sig": None,    # 마지막으로 복원한 프로젝트 파일 식별자
    # v2.4.0 기획서 재료 그릇
    "martial_bible": {},           # 초식 바이블 (무공·초식·기보·무기)
    "storyline_acts": {},          # 기획서 막 구조 스토리라인
    # v2.7.0 무공 대전
    "codex_pending": None,         # 확장 생성 후 검수 대기 항목
    "codex_pending_faction": "",   # 검수 대기 문파명
    "codex_last_report": "",       # 마지막 병합 리포트
    # v2.10.0 통합 시작 · 버전 추적
    "author_direction": "",        # 작가 방향 메모 — 기획서보다 우선
    "episode_meta": {},            # {ep: {"source": "author"|"engine", ...}}
    "artifact_sigs": {},           # {산출물: 생성 당시 기획서 서명}
    "unified_report": None,        # 통합 시작 결과 요약
    # v2.11.0 정본 기획서 진단 · 채택
    "brief_diagnosis": None,       # {"rows": [...], "overall": str, "brief_sig": str}
    "adoption_block": "",          # 작가가 고른 채택표 → 최우선 지시
    "dev_ver": 0,                  # 서사 장치 편집표 갱신 카운터
    # v2.12.0 기준표 · 기준점 원고
    "standard_results": {},        # {ep: 엔진 본문 기준표 판정}
    "benchmarks": {},              # {ep: {"text", "file", "imported_at"}} — 작가 원고(비교용)
    "benchmark_results": {},       # {ep: 작가 원고 기준표 판정}
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ══════════════════════════════════════════════
# 프로듀서 노트 (전역)
# ══════════════════════════════════════════════
with st.expander("🎬 프로듀서 노트 (전역 적용)", expanded=False):
    st.session_state.producer_note = st.text_area(
        "세션 전체에 적용할 지시사항",
        value=st.session_state.producer_note,
        height=80,
        placeholder="예: 대사 짧고 건조하게. 초식 명명은 대사로 외치게. 문파 귀속 자주 노출.",
        label_visibility="collapsed",
    )


# ══════════════════════════════════════════════
# 프로젝트 Save / Load
# ══════════════════════════════════════════════
PROJECT_KEYS = [
    "concept_card", "core_arc", "core_arc_summaries",
    "extension_arc", "extension_mode", "extension_eps", "extension_outline", "core_outline",
    "plant_map_core", "plant_map_extension", "character_bible",
    "episode_plots", "episodes_19", "episodes_15",
    "episode_summaries", "quality_reports",
    # v2.3.1: 5축 검수 결과도 백업에 포함 — 누락 시 복원 후
    # 25화 누적 대시보드가 초기화됨
    "validation_results",
    # v2.4.0: 기획서에서 추출한 재료 — 누락 시 복원 후 초식 바이블이
    # 사라져 집필 프롬프트에서 A28이 작동하지 않음
    "martial_bible", "storyline_acts",
    "producer_note", "style_dna", "style_strength", "brief_text",
    # v2.10.0: 작가 방향 메모 · 원고 출처 · 기획서 버전 서명
    "author_direction", "episode_meta", "artifact_sigs",
    # v2.11.0: 진단 결과와 채택표
    "brief_diagnosis", "adoption_block",
    "bundle_downloaded", "batch_log",   # v2.13.0
    "episode_versions", "fix_log",      # v2.14.0
    "continuity_ledger", "canon_locks", # v2.15.0
    "core_arc_versions",                # v2.16.0
    "minor_names",                      # v2.17.0
    "canon_glossary",                   # v2.19.0
    "open_items_custom",                # v2.22.0
    "open_item_proposals",
    "resolved_items",
    "hook_schedule",                    # v2.23.0
    "hook_block",
    "rev_start", "rev_end", "rev_notes", "rev_locks",   # v2.23.5
    "api_usage",                                        # v2.24.0 — 구간 재설계 입력도 JSON에 담기
    # v2.12.0: 기준표 판정 · 기준점 원고
    "standard_results", "benchmarks", "benchmark_results",
]


def _normalize_motifs(motifs):
    """
    narrative_motifs를 표시용 문자열 리스트로 정규화한다.

    두 경로가 서로 다른 자료형을 만들어낸다:
      - 아이디어 생성 / 직접 입력 경로 → 배열  ["A", "B", "C"]
      - IdeaSeed 변환 경로            → 딕셔너리 {"primary": "A",
                                                  "secondary": ["B"],
                                                  "tertiary": ["C"]}
    두 형태 모두, 그리고 문자열·None까지 안전하게 리스트로 통일한다.
    """
    if not motifs:
        return []

    # 이미 리스트인 경우 (기존 배열 스키마)
    if isinstance(motifs, list):
        return [str(m) for m in motifs if m]

    # 딕셔너리인 경우 (IdeaSeed 변환 스키마: primary/secondary/tertiary)
    if isinstance(motifs, dict):
        result = []
        primary = motifs.get("primary")
        if primary:
            result.append(str(primary))
        for tier in ("secondary", "tertiary"):
            val = motifs.get(tier)
            if isinstance(val, list):
                result.extend(str(v) for v in val if v)
            elif val:
                result.append(str(val))
        return result

    # 단일 문자열인 경우
    if isinstance(motifs, str):
        return [motifs]

    return []


def _coerce_concept_card(parsed):
    """
    safe_json 결과를 컨셉 카드(dict)로 보정한다.

    LLM이 카드를 [{...}] 처럼 배열로 감싸 내놓거나, safe_json이
    배열을 반환하는 경우가 있다. 컨셉 카드는 항상 dict여야 하므로:
      - dict          → 그대로
      - [dict, ...]   → 첫 dict 원소를 사용
      - 그 외          → None (호출부에서 실패 처리)
    """
    if isinstance(parsed, dict):
        return parsed
    if isinstance(parsed, list):
        for item in parsed:
            if isinstance(item, dict):
                return item
    return None


# ── v2.10.0: 기획서 버전 추적 ──
_ARTIFACT_LABELS = {
    "concept_card": "컨셉 카드", "core_arc": "Core Arc", "character_bible": "캐릭터 바이블",
    "plant_map_core": "떡밥 맵", "storyline_acts": "스토리라인", "martial_bible": "초식 바이블",
}


def _brief_sig():
    """현재 기획서 + 작가 방향 메모의 서명. 둘 다 비면 빈 문자열."""
    import hashlib
    b = st.session_state.get("brief_text") or ""
    d = st.session_state.get("author_direction") or ""
    a = st.session_state.get("adoption_block") or ""      # v2.11.0
    if not (b.strip() or d.strip() or a.strip()):
        return ""
    return hashlib.sha1((b + "\n§\n" + d + "\n§\n" + a).encode("utf-8")).hexdigest()[:10]


def _effective_direction():
    """프롬프트에 들어갈 최우선 지시 = 기획서의 '작가 방향' 섹션 + 추가 메모 + 채택표."""
    _t, _u, _dir_sec = parse_tagged_brief(st.session_state.get("brief_text") or "")
    parts = [x for x in (
        _dir_sec.strip(),
        (st.session_state.get("author_direction") or "").strip(),
        (st.session_state.get("adoption_block") or "").strip(),
    ) if x]
    return "\n\n".join(parts)


def _stamp(name):
    """산출물을 만든 시점의 기획서 서명을 기록한다."""
    sigs = st.session_state.get("artifact_sigs")
    if not isinstance(sigs, dict):
        sigs = {}
    sigs[name] = _brief_sig()
    st.session_state.artifact_sigs = sigs


def _stale_artifacts():
    """(이전 기획서 기준 산출물, 서명 기록 없는 산출물) 라벨 목록."""
    cur = _brief_sig()
    sigs = st.session_state.get("artifact_sigs") or {}
    stale, legacy = [], []
    for k, lb in _ARTIFACT_LABELS.items():
        if not st.session_state.get(k):
            continue
        if k not in sigs:
            legacy.append(lb)
        elif cur and sigs[k] and sigs[k] != cur:
            stale.append(lb)
    return stale, legacy


def _ep_from_filename(name):
    """'아미고_EP002_15금.docx' → 2, '3화.txt' → 3. 못 찾으면 None."""
    m = re.search(r"EP\s*0*(\d{1,3})", name or "", re.I) or re.search(r"(\d{1,3})\s*화", name or "")
    return int(m.group(1)) if m else None


def _canon_episodes():
    """작가 원고로 등록된 회차만 {ep: text}. 등록 기록이 없으면 15금·19금 본문 전체."""
    meta = st.session_state.get("episode_meta") or {}
    pool = dict(st.session_state.get("episodes_15") or {})
    pool.update({k: v for k, v in (st.session_state.get("episodes_19") or {}).items() if v})
    authored = {k: v for k, v in pool.items()
                if (meta.get(k) or meta.get(str(k)) or {}).get("source") == "author"}
    # v2.12.0: 기준점(비교용) 작가 원고도 참고 발췌에 넣는다
    for k, b in (st.session_state.get("benchmarks") or {}).items():
        try:
            k = int(k)
        except (TypeError, ValueError):
            continue
        if isinstance(b, dict) and b.get("text") and k not in authored:
            authored[k] = b["text"]
    return authored or {}


def build_project_snapshot():
    snapshot = {"version": "wuxia-1.0", "saved_at": datetime.now().isoformat()}
    for k in PROJECT_KEYS:
        snapshot[k] = st.session_state.get(k)
    snapshot["canon_glossary"] = _glossary_text()     # v2.29.0 — 엔진이 덧붙인 줄까지 저장
    return snapshot


def _normalize_episode_keys(value):
    """회차 딕셔너리의 키를 정수로 통일한다 (v2.3.1).

    session_state는 정수 키(1)를 쓰지만 JSON 저장·복원을 거치면
    문자열 키("1")로 바뀐다. 변환하지 않으면 복원 후 회차 선택이
    데이터를 찾지 못해 플롯·본문·검수 결과가 사라진 것처럼 보인다.
    (webnovel-engine의 _normalize_keys() 패턴과 동일)
    """
    if not isinstance(value, dict):
        return value
    out = {}
    for k, v in value.items():
        try:
            out[int(k)] = v
        except (TypeError, ValueError):
            out[k] = v  # 회차 키가 아닌 항목은 그대로 보존
    return out


# 회차 번호를 키로 쓰는 세션 항목 (복원 시 정수 변환 대상)
EPISODE_KEYED_KEYS = [
    "episode_plots", "episodes_19", "episodes_15",
    "episode_summaries", "quality_reports", "validation_results",
    "episode_meta",   # v2.10.0
    "standard_results", "benchmarks", "benchmark_results",   # v2.12.0
    "episode_versions",   # v2.14.0
    "continuity_ledger",  # v2.15.0
]


def restore_project_snapshot(data):
    if not isinstance(data, dict):
        return False
    for k in PROJECT_KEYS:
        if k in data:
            val = data[k]
            if k in EPISODE_KEYED_KEYS:
                val = _normalize_episode_keys(val)
            st.session_state[k] = val
    return True


# ──── v2.12.5: 자동 저장 (서버 디스크 · 프로젝트별 최근 10개) ────
# 구간·회차가 끝날 때마다, 그리고 화면이 갱신될 때마다 내용이 바뀌었으면 저장한다.
# 탭이 닫히거나 연결이 끊겨 세션이 사라져도 💾 자동 저장본에서 되살린다.
# 한계: Streamlit Cloud가 앱을 재우거나(장기 미사용) 재부팅하면 디스크가 비워진다.
#       → JSON 내려받기를 가끔 병행한다.
import os as _as_os
import zlib as _as_zlib

AUTOSAVE_DIR = _as_os.path.join(_as_os.path.dirname(_as_os.path.abspath(__file__)), "autosave")
AUTOSAVE_KEEP = 10


def _autosave_title():
    _c = st.session_state.get("concept_card")
    t = _c.get("title", "") if isinstance(_c, dict) else ""
    return re.sub(r"[^\w\-]", "_", t or "untitled")[:60] or "untitled"


def autosave_project(reason=""):
    """프로젝트 상태가 바뀌었으면 autosave/에 저장한다. 실패해도 작업은 멈추지 않는다."""
    try:
        if not (st.session_state.get("concept_card") or st.session_state.get("core_arc")
                or st.session_state.get("episodes_15") or st.session_state.get("episodes_19")):
            return None
        snap = build_project_snapshot()
        body = json.dumps({k: v for k, v in snap.items() if k != "saved_at"},
                          ensure_ascii=False, default=str)
        sig = _as_zlib.crc32(body.encode("utf-8"))
        if st.session_state.get("_autosave_sig") == sig:
            return None
        _as_os.makedirs(AUTOSAVE_DIR, exist_ok=True)
        title = _autosave_title()
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
        snap["_autosave_reason"] = reason
        path = _as_os.path.join(AUTOSAVE_DIR, f"{title}__{stamp}.json")
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(snap, f, ensure_ascii=False, default=str)
        _as_os.replace(tmp, path)
        st.session_state["_autosave_sig"] = sig
        st.session_state["_autosave_last"] = {"at": datetime.now().strftime("%H:%M:%S"), "reason": reason}
        olds = sorted(f for f in _as_os.listdir(AUTOSAVE_DIR)
                      if f.startswith(title + "__") and f.endswith(".json"))
        for f in olds[:-AUTOSAVE_KEEP]:
            try:
                _as_os.remove(_as_os.path.join(AUTOSAVE_DIR, f))
            except OSError:
                pass
        return path
    except Exception:
        return None


def list_autosaves():
    """자동 저장본 목록 — 최신순 [{"file","path","title","at","eps","core","reason"}]."""
    out = []
    try:
        files = [f for f in _as_os.listdir(AUTOSAVE_DIR) if f.endswith(".json")]
    except OSError:
        return out
    for f in files:
        p = _as_os.path.join(AUTOSAVE_DIR, f)
        try:
            with open(p, encoding="utf-8") as fh:
                d = json.load(fh)
        except Exception:
            continue
        cc = d.get("concept_card") if isinstance(d.get("concept_card"), dict) else {}
        out.append({
            "file": f, "path": p,
            "title": cc.get("title") or f.split("__")[0],
            "at": str(d.get("saved_at") or "")[:19].replace("T", " "),
            "eps": len(d.get("episodes_15") or {}) + len(d.get("episodes_19") or {}),
            "core": len(d.get("core_arc") or []),
            "reason": d.get("_autosave_reason") or "",
        })
    return sorted(out, key=lambda x: x["file"].split("__")[-1], reverse=True)


# ──── v2.15.0: 연속성 대장 헬퍼 ────
_HEAD_HASH_RE = re.compile(r"^[ \t]*#{1,6}[ \t]*", re.M)


def _clean_episode_text(t):
    """본문 정리 — 줄 앞 마크다운 제목 기호(#) 제거 + v2.20.0 대사·지문 줄바꿈 원칙 (글자는 그대로, 문단만)."""
    t = _HEAD_HASH_RE.sub("", t or "")
    return format_dialogue_paragraphs(t)[0]


def _char_names():
    S = st.session_state
    blob = json.dumps(S.get("character_bible") or {}, ensure_ascii=False) + json.dumps(
        S.get("concept_card") or {}, ensure_ascii=False)
    return list({n for n in re.findall(r'"name"\s*:\s*"([^"]{2,8})"', blob)})


def _ledger():
    return st.session_state.get("continuity_ledger") or {}


def _slot_of(rating):
    return st.session_state.episodes_19 if rating == "19금" else st.session_state.episodes_15


def _overused(upto_ep, rating):
    slot = _slot_of(rating)
    eps = {k: v for k, v in slot.items() if str(k).isdigit() and int(k) < upto_ep and v}
    if len(eps) < 3:
        return []
    return [r["phrase"] for r in cross_episode_repetition(eps, names=_char_names(), top=20)]


def _prev_ending(ep, rating, n=800):
    t = _slot_of(rating).get(ep - 1) or ""
    return t[-n:] if t else ""


def _continuity_for(ep, rating):
    return build_continuity_block(
        _ledger(), ep, prev_ending=_prev_ending(ep, rating),
        locks=st.session_state.get("canon_locks") or "", overused=_overused(ep, rating),
        minor_names=st.session_state.get("minor_names") or {},
        glossary=_glossary_text(),
        roster_gaps=roster_gaps(_ledger(), _char_names() + list((st.session_state.get("minor_names") or {}).values()),
                                ep - 1),
    ) + ("\n\n" + build_hook_block(st.session_state.get("hook_schedule") or [], ep)
         if st.session_state.get("hook_schedule") else "")


def _resolve_open_items(items, use_search=True):
    """v2.22.0 — 항목마다 안 3개를 받아 open_item_proposals에 저장. 한 항목이 끝날 때마다 자동 저장."""
    S = st.session_state
    cc = S.get("concept_card") or {}
    canon = "\n\n".join(x for x in (
        json.dumps(cc, ensure_ascii=False)[:6000],
        "### 작가 설정 잠금\n" + (S.get("canon_locks") or ""),
        "### 세계관 사전\n" + (S.get("canon_glossary") or "")[:2500]) if x.strip())
    arc = S.get("core_arc") or []
    done_eps = sorted(int(k) for k in (S.get("episodes_15") or {}) if str(k).isdigit())
    state = ledger_state_text(_ledger(), (max(done_eps) + 1) if done_eps else 1) if done_eps else ""
    prog = st.progress(0.0, text="엔진 제안 만드는 중...")
    props = dict(S.get("open_item_proposals") or {})
    for i, it in enumerate(items):
        prog.progress(i / max(1, len(items)), text=f"{i + 1}/{len(items)} — {it[:40]}")
        m = re.search(r"EP\s?(\d+)", it)
        if m:
            e0 = int(m.group(1))
            ctx = [x for x in arc if isinstance(x, dict) and abs(int(x.get("ep") or 0) - e0) <= 3]
        else:
            ctx = [x for x in arc if isinstance(x, dict)][:12]
        arc_txt = "\n".join(f"EP{x.get('ep')} {x.get('title', '')}: {str(x.get('main_scene', ''))[:300]}" for x in ctx)
        prompt = build_resolve_open_item_prompt(it, canon, arc_txt, state, use_search=use_search)
        if use_search:
            raw, srcs, used = call_claude_research(prompt, max_tokens=MAX_TOKENS_STRUCTURE)
        else:
            raw, srcs, used = call_claude_opus(prompt, max_tokens=MAX_TOKENS_STRUCTURE), [], False
        d = safe_json(raw)
        if not (isinstance(d, dict) and d.get("options")) and use_search:
            # v2.23.6 — 검색 응답을 못 읽으면 검색 없이 한 번 더
            prog.progress(i / max(1, len(items)), text=f"{i + 1}/{len(items)} — 다시 시도(검색 없이)")
            raw, srcs, used = call_claude_opus(prompt, max_tokens=MAX_TOKENS_STRUCTURE), [], False
            d = safe_json(raw)
        if isinstance(d, dict) and d.get("options"):
            props[it] = {"options": [o for o in d["options"] if isinstance(o, dict)][:3],
                         "recommend": d.get("recommend", 0), "research_notes": d.get("research_notes") or [],
                         "sources": srcs, "searched": used,
                         "at": datetime.now().strftime("%m-%d %H:%M")}
            S.open_item_proposals = props
            autosave_project("미정 해결 제안")
        else:
            st.warning(f"제안을 읽지 못했습니다: {it[:50]}")
    prog.progress(1.0, text="완료")


def _draft_hook_schedule(total, block):
    """v2.23.0 — 엔진이 떡밥 스케줄 초안을 만든다 (Opus). 작가가 표에서 고친다."""
    S = st.session_state
    arc_txt = "\n".join(f"EP{x.get('ep')} {x.get('title', '')}: {str(x.get('main_scene', ''))[:180]}"
                        for x in (S.get("core_arc") or []) if isinstance(x, dict))
    d = safe_json(call_claude_opus(build_hook_schedule_prompt(S.get("concept_card"), arc_txt, total, block,
                                                              S.get("canon_locks") or ""),
                                   max_tokens=MAX_TOKENS_STRUCTURE))
    rows = normalize_hook_schedule(d if isinstance(d, list) else [])
    if rows:
        S.hook_schedule = rows
        autosave_project("떡밥 스케줄 초안")
    return len(rows)


def _adopt_proposal(item, opt):
    """채택한 안을 작가 설정 잠금에 넣고 항목을 닫는다."""
    S = st.session_state
    line = f"- [확정 · 엔진 제안 채택] {item[:120]} → {opt.get('title', '')}: {str(opt.get('scene', ''))[:400]}"
    if opt.get("needs_new"):
        line += f" (새로 필요: {str(opt['needs_new'])[:200]})"
    S.canon_locks = ((S.get("canon_locks") or "").rstrip() + "\n" + line).strip()
    S.resolved_items = list(S.get("resolved_items") or []) + [item]
    props = dict(S.get("open_item_proposals") or {})
    props.pop(item, None)
    S.open_item_proposals = props
    S["_adopted_log"] = list(S.get("_adopted_log") or []) + [str(opt.get("title", ""))[:40]]
    autosave_project("미정 항목 채택")


def _assign_minor_names():
    """v2.17.0 — 설계(Core·Extension Arc·회차 플롯)에 남은 '1학년 A' 같은 자리표시에 이름을 붙인다.

    이름은 코드가 풀에서 고른다(주요 인물과 겹치지 않게). 이미 붙인 이름은 바꾸지 않는다.
    회차 본문(원고)은 건드리지 않는다. 바뀐 것이 있으면 True.
    """
    S = st.session_state
    targets = {"core_arc": S.get("core_arc") or [], "extension_arc": S.get("extension_arc") or [],
               "episode_plots": S.get("episode_plots") or {}}
    blob = json.dumps(targets, ensure_ascii=False)
    ph = find_name_placeholders(blob)
    if not ph:
        return False
    reg = dict(S.get("minor_names") or {})
    title = (S.get("concept_card") or {}).get("title", "") if isinstance(S.get("concept_card"), dict) else ""
    taken = _char_names() + re.findall(r"[가-힣]{2,4}(?=\s*[:：(])", S.get("canon_locks") or "")
    new_reg = generate_minor_names(ph, taken, existing=reg, seed=title)
    S.minor_names = new_reg
    changed = False
    for k, v in targets.items():
        nv = apply_minor_names(v, new_reg)
        if nv != v:
            if k == "episode_plots":
                S[k] = {int(e) if str(e).isdigit() else e: t for e, t in nv.items()}
            else:
                S[k] = nv
            changed = True
    return changed


def _rename_minor(old_reg, new_reg):
    """작가가 이름표를 고쳤을 때 — 설계 속 옛 이름을 새 이름으로 (원고는 그대로)."""
    S = st.session_state
    pairs = [(old_reg[k], v) for k, v in new_reg.items() if k in old_reg and old_reg[k] and old_reg[k] != v]
    if not pairs:
        return
    def _sub(obj):
        if isinstance(obj, str):
            for a, b in pairs:
                obj = _fix_josa(obj.replace(a, b), [b])
            return obj
        if isinstance(obj, list):
            return [_sub(x) for x in obj]
        if isinstance(obj, dict):
            return {k: _sub(v) for k, v in obj.items()}
        return obj
    for k in ("core_arc", "extension_arc", "episode_plots"):
        S[k] = _sub(S.get(k) or ([] if k != "episode_plots" else {}))


REPLACE_DESIGN_KEYS = ["concept_card", "core_arc", "core_arc_summaries", "extension_arc", "extension_outline",
                       "core_outline", "plant_map_core", "plant_map_extension", "character_bible", "episode_plots",
                       "canon_locks", "canon_glossary", "hook_schedule", "martial_bible", "storyline_acts",
                       "author_direction", "rev_notes", "rev_locks", "minor_names",
                       "brief_text", "brief_diagnosis", "adoption_block"]
REPLACE_TEXT_KEYS = ["episodes_15", "episodes_19", "episode_summaries", "continuity_ledger"]


def _global_replace(old, new, include_text=False, dry=False):
    """v2.23.7 — 작가가 지정한 낱말을 설계(·원고) 전체에서 바꾼다. 작가의 버튼 클릭으로만 실행. 바뀐 곳 수를 키별로 돌려준다."""
    S = st.session_state
    counts = {}
    def _sub(obj, key):
        if isinstance(obj, str):
            n = obj.count(old)
            if n:
                counts[key] = counts.get(key, 0) + n
                return obj if dry else _fix_josa(obj.replace(old, new), [new])
            return obj
        if isinstance(obj, list):
            return [_sub(x, key) for x in obj]
        if isinstance(obj, dict):
            return {k: _sub(v, key) for k, v in obj.items()}
        return obj
    keys = REPLACE_DESIGN_KEYS + (REPLACE_TEXT_KEYS if include_text else [])
    for k in keys:
        if k in S and S.get(k):
            val = _sub(S.get(k), k)
            if not dry:
                S[k] = val
    if not dry and counts:
        autosave_project(f"일괄 바꾸기 {old}→{new}")
    return counts


# 매 실행마다 설계에 남은 자리표시를 확인한다 (없으면 바로 끝난다). 원고 본문은 건드리지 않는다.
try:
    _assign_minor_names()
except Exception:
    pass


def _extract_ledger(ep, text):
    p = safe_json(call_claude(build_ledger_extract_prompt(text, ep), max_tokens=MAX_TOKENS_STRUCTURE))
    if isinstance(p, dict):
        led = dict(_ledger())
        led[ep] = p
        st.session_state.continuity_ledger = led
        _glossary_absorb(ep, p)            # v2.29.0 — 새 용어를 사전에 덧붙인다
        return p
    return None


# ──── v2.13.0: 회차 한 편 파이프라인 (몰아쓰기용) ────
def write_episode_pipeline(ep, target_arc, arc_source, rating, platform, judge=True, fix=False):
    """플롯 → 본문 → 회차 요약 → (기준표 판정) → 자동 저장.

    플롯이 이미 있으면 그대로 쓴다. 본문은 새로 쓴다(이전 본문의 검수·판정은 지운다).
    Returns: {"ep", "status": ok|fail, "chars", "verdict", "fail_ids", "error"}
    """
    S = st.session_state
    cc = S.concept_card
    res = {"ep": ep, "status": "fail", "chars": 0, "verdict": "", "fail_ids": [], "error": ""}
    try:
        # ⓪ 앞 회차(최대 3화) 요약이 비어 있으면 먼저 채운다 — 플롯의 연속성 재료
        _slot0 = S.episodes_19 if rating == "19금" else S.episodes_15
        for p in range(max(1, ep - 3), ep):
            if _slot0.get(p) and not S.episode_summaries.get(p):
                S.episode_summaries[p] = call_claude(
                    build_episode_summary_prompt(_slot0[p], p), max_tokens=MAX_TOKENS_SMALL,
                )
        S["_usage_label"] = f"EP{ep} 몰아쓰기"   # v2.24.0
        # ① 플롯
        if ep not in S.episode_plots:
            ep_arc = next((e for e in target_arc if e.get("ep") == ep), {})
            ep_arc = apply_minor_names(ep_arc, S.get("minor_names") or {})   # v2.17.0
            plant_map = S.plant_map_core if arc_source == "Core Arc" else S.plant_map_extension
            prev = ""
            for p in range(max(1, ep - 3), ep):
                sm = S.episode_summaries.get(p, "")
                if sm:
                    prev += f"\n[EP{p}] {sm}"
            parsed = None
            for _try in range(2):
                parsed = safe_json(call_claude(
                    build_episode_plot_prompt(
                        json.dumps(ep_arc, ensure_ascii=False),
                        json.dumps(plant_map, ensure_ascii=False),
                        ep,
                        json.dumps(cc, ensure_ascii=False),
                        prev_summaries=prev,
                        producer_note=S.producer_note,
                        character_bible=S.character_bible,
                        episode_plots=S.episode_plots,
                        martial_bible=S.martial_bible,
                        storyline_acts=S.storyline_acts,
                        continuity_block=_continuity_for(ep, rating),   # v2.15.0
                    ),
                    max_tokens=MAX_TOKENS_STRUCTURE,
                ))
                if parsed:
                    break
            if not parsed:
                res["error"] = "플롯 생성 실패 (2회)"
                return res
            S.episode_plots[ep] = parsed
        _assign_minor_names()       # v2.17.0 — 플롯에 새 자리표시가 생겼으면 본문 전에 이름을 붙인다
        # ② 본문
        text = ""
        for _try in range(2):
            text = call_claude_opus(
                build_episode_write_prompt(
                    json.dumps(S.episode_plots[ep], ensure_ascii=False),
                    json.dumps(S.character_bible, ensure_ascii=False),
                    S.style_dna,
                    ep,
                    rating=rating,
                    platform=platform,
                    producer_note=S.producer_note,
                    concept_card=cc,
                    profession_blocks=auto_inject_profession_blocks(cc),
                    episode_plots=S.episode_plots,
                    martial_bible=S.martial_bible,
                    continuity_block=_continuity_for(ep, rating),   # v2.15.0
                ),
                max_tokens=MAX_TOKENS_EPISODE,
            ) or ""
            _cut = _looks_cut(text)          # v2.25.1 — 정리 전에 끊김 여부를 본다
            text = _clean_episode_text(text)
            if len(text.strip()) >= 1500 and not _cut:
                break
        if len(text.strip()) < 1500:
            res["error"] = f"본문이 너무 짧음 ({len(text.strip())}자, 2회)"
            return res
        if _cut:
            res["error"] = f"본문이 문장 중간에서 끊김 ({len(text.strip())}자, 2회) — 저장하지 않음. 이 회차만 다시 실행하세요."
            return res
        slot = S.episodes_19 if rating == "19금" else S.episodes_15
        if slot.get(ep):
            _push_version(ep, rating, "다시 쓰기 전")   # v2.16.0: 덮어쓰기 전 원고 보존
        slot[ep] = text
        S.validation_results.pop(ep, None)
        S.standard_results.pop(ep, None)
        res["chars"] = len(text)
        autosave_project(f"EP{ep} 본문 (몰아쓰기)")
        # ③ 회차 요약 — 다음 회차 플롯의 재료
        S.episode_summaries[ep] = call_claude(
            build_episode_summary_prompt(text, ep), max_tokens=MAX_TOKENS_SMALL,
        )
        # ③-2 v2.15.0: 연속성 대장 — 다음 회차의 재료
        _extract_ledger(ep, text)
        # ④ 기준표 판정
        if judge:
            r = _judge_episode(ep, text, platform, rating)
            res["verdict"], res["fail_ids"] = r.get("verdict", ""), r.get("fail_ids") or []
        autosave_project(f"EP{ep} 완료 (몰아쓰기)")
        # ⑤ v2.14.0: 기준 미달이면 보정 1회 (작가가 몰아쓰기에서 체크한 경우만)
        if judge and fix and res.get("verdict") == "기준 미달":
            fx = fix_episode_pipeline(ep, rating, platform)
            res["verdict"] = fx.get("after") or res["verdict"]
            res["fail_ids"] = fx.get("fails_after", res["fail_ids"])
            res["chars"] = fx.get("chars_after") or res["chars"]
            res["fixed"] = " · ".join(fx.get("steps") or [])
        res["status"] = "ok"
        return res
    except Exception as e:
        res["error"] = f"{type(e).__name__}: {str(e)[:200]}"
        return res


# ──── v2.14.0: 기준 미달 보정 ────
def _push_version(ep, rating, reason):
    """보정 전 원고를 버전으로 남긴다 (회차당 최근 5개)."""
    S = st.session_state
    slot = S.episodes_19 if rating == "19금" else S.episodes_15
    if not slot.get(ep):
        return
    vers = dict(S.get("episode_versions") or {})
    lst = list(vers.get(ep) or [])
    lst.append({"text": slot[ep], "at": datetime.now().strftime("%m-%d %H:%M"),
                "reason": reason, "rating": rating, "chars": len(slot[ep])})
    vers[ep] = lst[-5:]
    S.episode_versions = vers


def _judge_episode(ep, text, platform, rating="15금"):
    S = st.session_state
    cc = S.concept_card
    canon = "\n\n".join(x for x in (_effective_direction(), build_world_bible_block(cc),
                                     (S.get("canon_locks") or ""), _glossary_text())
                          if x and x.strip())
    prev_hook = _prev_ending(ep, rating, 1000)          # v2.15.0 C2
    done = ledger_done_text(_ledger(), ep)              # v2.15.0 R1
    state = ledger_state_text(_ledger(), ep)            # v2.19.0 Q1
    _hs = S.get("hook_schedule") or []                  # v2.23.0 H3
    _hk_txt = build_hook_block(_hs, ep) if _hs else ""
    _pay, _rev, _hold, _pl = hooks_for_episode(_hs, ep) if _hs else ([], [], [], [])
    _hk_ids = ({"pay": [h["id"] for h in _pay], "hold": [h["id"] for h in _hold if h not in _pay]}
               if _hk_txt else None)
    r = evaluate_episode_standard(
        text, ep,
        safe_json(call_claude(
            build_standard_check_prompt(text, ep, cc, S.episode_plots.get(ep), canon,
                                        prev_hook=prev_hook, done_text=done, state_text=state,
                                        hook_text=_hk_txt),
            max_tokens=MAX_TOKENS_ANALYSIS, model=MODEL_SONNET,
        )),
        cc, platform, S.episode_plots.get(ep),
        hanja_terms=_hanja_terms(), prior_text=_prior_text(ep, rating),   # v2.27.0
        has_prev_hook=bool(prev_hook), has_ledger=bool(done),
        symbol_rules=parse_symbol_rules(_glossary_text()),
        hook_ids=_hk_ids,
    )
    S.standard_results[ep] = r
    return r


def _k1_violations(res):
    """기준표 결과에서 K1 위반 문장 목록 — v2.14.0 이전 결과는 표 행에서 복원."""
    v = [x for x in (res.get("violations") or []) if isinstance(x, dict) and x.get("quote")]
    if v:
        return v
    for r in res.get("rows") or []:
        if r.get("id") == "K1" and r.get("status") == "미달" and r.get("quote"):
            qs = [q.strip() for q in str(r["quote"]).split(" | ") if q.strip()]
            cs = [c.replace("↔", "").strip() for c in str(r.get("detail") or "").split(" / ")]
            return [{"quote": q, "conflicts_with": cs[i] if i < len(cs) else ""} for i, q in enumerate(qs)]
    return []


def _insert_paragraphs(text, adds):
    """v2.17.1 — [{after, add}]를 원문 일치 문장 뒤 문단 끝에 끼워 넣는다. 끝 15%와 중복 자리는 건너뛴다."""
    if not isinstance(adds, list):
        return text, 0
    tail = int(len(text) * 0.85)
    plan = []
    for a in adds:
        if not isinstance(a, dict):
            continue
        anc, add = str(a.get("after") or "").strip(), str(a.get("add") or "").strip()
        if len(anc) < 8 or len(add) < 40 or text.count(anc) != 1:
            continue
        pos = text.find(anc)
        if pos >= tail:
            continue
        end = text.find("\n", pos + len(anc))
        end = len(text) if end == -1 else end
        if end >= tail or any(p == end for p, _ in plan):
            continue
        plan.append((end, add))
    for end, add in sorted(plan, reverse=True):       # 뒤에서부터 넣어야 위치가 안 밀린다
        text = text[:end] + "\n\n" + add + text[end:]
    return text, len(plan)


def fix_episode_pipeline(ep, rating, platform):
    """기준 미달 회차 보정: (필요 시) 재집필 → 설정 위반 문장 교정 → 무협 분량 보강 → 재판정.

    보정 전 원고는 episode_versions에 남는다.
    Returns: {"ep","status","before","after","steps","chars_before","chars_after","error"}
    """
    S = st.session_state
    cc = S.concept_card
    slot = S.episodes_19 if rating == "19금" else S.episodes_15
    out = {"ep": ep, "status": "fail", "before": "", "after": "", "steps": [],
           "chars_before": 0, "chars_after": 0, "error": ""}
    try:
        text = slot.get(ep) or ""
        if not text:
            out["error"] = "본문 없음"
            return out
        out["chars_before"] = len(text)
        text = _clean_episode_text(text)   # v2.15.0: '#' 제거
        res = S.standard_results.get(ep)
        if not res or res.get("text_sig") != standard_text_sig(text):
            res = _judge_episode(ep, text, platform, rating)
        out["before"] = res.get("verdict", "")
        fails = list(res.get("fail_ids") or [])
        if not fails:
            out.update(status="ok", after=out["before"], chars_after=len(text))
            return out
        _push_version(ep, rating, f"보정 전 ({', '.join(fails)})")
        plen = PLATFORM_LENGTH.get(platform, {"min": 5000, "max": 6000})

        # ① 구조 미달(M1·P1·C1·H1·A1·S1)은 재집필 1회 — v2.17.1: 작가가 켠 경우만 (본문 전체 재출력, 비용 큼)
        struct = [f for f in fails if f not in ("L1", "K1", "R1", "X2", "T1", "Q1", "D1", "F1")]
        if struct and not S.get("fix_redo", False):
            out["steps"].append(f"구조 미달 {', '.join(struct)} — 재집필 안 함 (작가 확인)")
            struct = []
        if struct:
            new = call_claude_opus(
                build_episode_redo_prompt(
                    text, ep, {}, cc, json.dumps(S.character_bible, ensure_ascii=False),
                    prose_scan_report=format_standard_report(res, ep_number=ep, for_redo=True),
                    episode_plots=S.episode_plots, martial_bible=S.martial_bible,
                ),
                max_tokens=MAX_TOKENS_EPISODE,
            ) or ""
            if len(new.strip()) >= max(1500, int(len(text) * 0.8)):
                text = new
                out["steps"].append(f"재집필({', '.join(struct)})")
                res = _judge_episode(ep, text, platform, rating)
            else:
                out["steps"].append(f"재집필 반려 ({len(new.strip()):,}자 — 원래의 80% 미만)")

        # ② 설정 위반 문장만 교정 — 코드가 정확히 치환
        vio = _k1_violations(res) if "K1" in (res.get("fail_ids") or []) else []
        # v2.15.0: 재소개·재시연(R1)과 회차 번호 노출(X2)도 같은 방식으로 그 문장만 고친다
        vio += [v for v in (res.get("r1_violations") or []) if isinstance(v, dict) and v.get("quote")]
        # v2.19.0: 문체 초과(T1)·상태/회상 모순(Q1)·비문(D1)도 그 문장만 고친다
        vio += [v for v in (res.get("more_violations") or []) if isinstance(v, dict) and v.get("quote")]
        if "T1" in (res.get("fail_ids") or []):
            vio += [v for v in (res.get("style_violations") or []) if isinstance(v, dict) and v.get("quote")]
        # v2.17.0: 이름 자리표시('1학년 A')는 이름표로 코드가 바로 바꾼다 (보정 버튼을 눌렀을 때만)
        _mn = S.get("minor_names") or {}
        if _mn:
            _t2 = apply_minor_names(text, _mn)
            if _t2 != text:
                text = _t2
                out["steps"].append("이름 자리표시 → 단역 이름표")
        for lk in scan_meta_leaks(text):
            if lk.startswith("#"):
                continue
            if lk.startswith("이름 자리표시"):
                _ph = lk.split("'")[1] if "'" in lk else lk
                for sent in re.split(r"(?<=[.!?。])\s+", text):
                    if _ph in sent:
                        vio.append({"quote": sent.strip()[:120],
                                    "conflicts_with": f"'{_ph}' 같은 자리표시를 본문에 쓰지 않는다 — 단역 이름표의 이름이나 "
                                                      "'같은 반 여학생' 같은 묘사로 바꾼다"})
                        break
                continue
            for sent in re.split(r"(?<=[.!?。])\s+", text):
                if lk in sent:
                    vio.append({"quote": sent.strip()[:120],
                                "conflicts_with": f"본문에 회차 번호('{lk}')를 쓰지 않는다 — 장면으로 가리킨다"})
                    break
        if vio:
            canon = "\n\n".join(x for x in (_effective_direction(), build_world_bible_block(cc)) if x and x.strip())
            pairs = safe_json(call_claude(build_k1_fix_prompt(text, vio, canon, ep),
                                          max_tokens=MAX_TOKENS_STRUCTURE))
            n_fix = 0
            for p in (pairs if isinstance(pairs, list) else []):
                if not isinstance(p, dict):
                    continue
                old, new_s = str(p.get("old") or ""), str(p.get("new") or "")
                if len(old) >= 6 and text.count(old) == 1:
                    text = text.replace(old, new_s)
                    n_fix += 1
            if n_fix:
                out["steps"].append(f"설정 위반 문장 {n_fix}곳 교정")

        # ③ 분량이 모자라면 무협으로 보강 — 기존 문장·마지막 장면이 남았는지 코드가 확인
        if len(text) < plen["min"]:
            # v2.17.1: 덧붙일 문단만 받아 코드가 끼워 넣는다 (본문 통째 재출력 없음)
            adds = safe_json(call_claude_opus(
                build_length_insert_prompt(text, ep, plen["min"], plen["max"], cc,
                                           martial_bible=S.martial_bible,
                                           episode_plots=S.episode_plots,
                                           character_bible=S.character_bible,
                                           continuity_block=_continuity_for(ep, rating)),
                max_tokens=MAX_TOKENS_STRUCTURE,
            ))
            # v2.31.0 — 덧붙일 문단마다 거름망. 걸린 문단은 버린다 (작가 2차 점검 4절)
            # 새 용어는 떡밥 맵에 회수 계획이 있거나 이미 원고에 나온 것만 허용 (사전·기획서에만 있는 것은 새 용어로 본다)
            _known = "\n".join(str(x or "") for x in (
                json.dumps(S.get("plant_map_core") or {}, ensure_ascii=False), _prior_text(ep, rating), text))
            _kept, _drop = [], []
            for _a in (adds if isinstance(adds, list) else []):
                _why = supplement_issues(str((_a or {}).get("add") or ""), _known) if isinstance(_a, dict) else ["형식 오류"]
                (_drop if _why else _kept).append((_a, _why))
            if _drop:
                out["steps"].append(f"보강 문단 {len(_drop)}개 버림 (" + "; ".join(sorted({w for _, ws in _drop for w in ws}))[:160] + ")")
            adds = [a for a, _ in _kept]
            grown, n_add = _insert_paragraphs(text, adds)
            if n_add and len(grown) > len(text):
                out["steps"].append(f"무협 분량 보강 {len(text):,}→{len(grown):,}자 ({n_add}곳 삽입)")
                text = grown
            else:
                out["steps"].append("분량 보강 — 붙일 자리를 찾지 못해 반려")
        if False:   # v2.14.0 통째 재출력 방식 (보존용, 쓰지 않음)
            ext = call_claude_opus(
                build_length_extend_prompt(text, ep, plen["min"], plen["max"], cc,
                                           martial_bible=S.martial_bible,
                                           episode_plots=S.episode_plots,
                                           character_bible=S.character_bible,
                                           continuity_block=_continuity_for(ep, rating)),
                max_tokens=MAX_TOKENS_EPISODE,
            ) or ""
            paras = [p.strip() for p in text.split("\n") if len(p.strip()) >= 15]
            kept = sum(1 for p in paras if p in ext) / max(1, len(paras))
            last_ok = (not paras) or (paras[-1] in ext[-max(400, len(paras[-1]) + 200):])
            if len(ext) > len(text) and kept >= 0.9 and last_ok:
                out["steps"].append(f"무협 분량 보강 {len(text):,}→{len(ext):,}자")
                text = ext
            else:
                out["steps"].append(f"분량 보강 반려 (기존 문장 보존 {kept:.0%}, 마지막 장면 {'유지' if last_ok else '변경'})")

        # ④ v2.14.2: 상한을 넘으면 덜어 낸다 — 지울 문장 목록만 받고, 코드가 원문 일치 문장만 삭제.
        #    마지막 장면(끝 12%)은 지우지 않는다. 하한 아래로 떨어지면 반려.
        if len(text) > plen["max"]:
            dels = safe_json(call_claude(build_length_trim_prompt(text, ep, plen["max"], plen["min"]),
                                         max_tokens=MAX_TOKENS_STRUCTURE))
            trimmed, n_del = text, 0
            tail_start = int(len(text) * 0.88)
            for d in (dels if isinstance(dels, list) else []):
                d = str(d or "").strip()
                if len(d) < 8 or trimmed.count(d) != 1:
                    continue
                if text.find(d) >= tail_start:
                    continue
                trimmed = trimmed.replace(d, "", 1)
                n_del += 1
            trimmed = re.sub(r"[ \t]+\n", "\n", trimmed)
            trimmed = re.sub(r"\n{3,}", "\n\n", trimmed)
            if n_del and plen["min"] + 200 <= len(trimmed) < len(text):
                out["steps"].append(f"분량 압축 {len(text):,}→{len(trimmed):,}자 ({n_del}문장)")
                text = trimmed
            elif n_del:
                out["steps"].append(f"분량 압축 반려 ({len(trimmed):,}자 — 하한에 너무 가까움)")

        _t2, _nl = format_dialogue_paragraphs(text)      # v2.20.0 — 삽입·교정 뒤에도 줄바꿈 원칙
        if _nl:
            text = _t2
            out["steps"].append(f"대사·지문 줄바꿈 {_nl}문단")
        slot[ep] = text
        S.validation_results.pop(ep, None)
        res = _judge_episode(ep, text, platform, rating)
        out.update(status="ok", after=res.get("verdict", ""), chars_after=len(text),
                   fails_after=res.get("fail_ids") or [])
        autosave_project(f"EP{ep} 보정")
        return out
    except Exception as e:
        out["error"] = f"{type(e).__name__}: {str(e)[:200]}"
        out["chars_after"] = out.get("chars_before", 0)   # v2.14.1: 실패 시 본문은 그대로
        return out


# ──── v2.18.0: 작업 현황판 헬퍼 ────
# [작가 지적] "뭔가 너만 알고. UI가 불편한 건 뭐지?" — 백업이 최신인지, 새로고침하면 무엇이 사라지는지,
# 다음에 무엇을 해야 하는지를 화면이 스스로 말하게 한다.
def _work_sigs():
    """회차 본문·Core Arc의 지문 — 마지막 백업과 비교해 무엇이 바뀌었는지 찾는다."""
    S = st.session_state
    sig = {}
    for rt, key in (("15", "episodes_15"), ("19", "episodes_19")):
        for e, t in (S.get(key) or {}).items():
            if t:
                sig[f"{rt}:{e}"] = _as_zlib.crc32(t.encode("utf-8"))
    sig["core"] = _as_zlib.crc32(json.dumps(S.get("core_arc") or [], ensure_ascii=False).encode("utf-8"))
    return sig


def _mark_backup():
    """백업 JSON을 내려받는 순간 호출 — 이 시점이 '마지막 백업'이 된다."""
    st.session_state["_backup_sigs"] = _work_sigs()
    st.session_state["_backup_at"] = datetime.now().strftime("%H:%M")


def _backup_changes():
    """마지막 백업 이후 바뀐 것 — ['EP12', 'Core Arc'] (백업한 적 없으면 None)."""
    old = st.session_state.get("_backup_sigs")
    if old is None:
        return None
    now = _work_sigs()
    out = []
    eps = sorted({int(k.split(":")[1]) for k in set(now) | set(old)
                  if k != "core" and now.get(k) != old.get(k)})
    out += [f"EP{e}" for e in eps]
    if now.get("core") != old.get("core"):
        out.append("Core Arc")
    return out


def _revised_through():
    """구간 재설계가 어디까지 됐나 — core_arc_versions 기록('EP2~15 재설계 전')에서 끝 회차."""
    ends = []
    for v in st.session_state.get("core_arc_versions") or []:
        m = re.search(r"EP(\d+)~(\d+) 재설계", str((v or {}).get("reason", "")))
        if m:
            ends.append(int(m.group(2)))
    return max(ends) if ends else 0



with st.expander("💾 프로젝트 저장 / 불러오기", expanded=False):
    col_a, col_b = st.columns(2)
    with col_a:
        snapshot = build_project_snapshot()
        snapshot_json = json.dumps(snapshot, ensure_ascii=False, indent=2)
        _cc = st.session_state.concept_card
        title = _cc.get("title", "wuxia_project") if isinstance(_cc, dict) else "wuxia_project"
        safe_title = re.sub(r"[^\w\-]", "_", title)
        st.download_button(
            "📥 현재 프로젝트 저장 (.json)",
            data=snapshot_json.encode("utf-8"),
            file_name=f"{safe_title}_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
            mime="application/json",
            width="stretch",
            on_click=_mark_backup,     # v2.18.0
        )
    with col_b:
        uploaded_project = st.file_uploader(
            "📤 프로젝트 불러오기",
            type=["json"],
            key="project_upload",
            label_visibility="collapsed",
        )
        if uploaded_project is not None:
            # 같은 파일이 rerun마다 재복원되는 것을 막기 위해 파일 식별자로 1회만 처리
            _file_sig = f"{uploaded_project.name}_{uploaded_project.size}"
            if st.session_state.get("_restored_file_sig") != _file_sig:
                try:
                    loaded = json.loads(uploaded_project.read().decode("utf-8"))
                    if restore_project_snapshot(loaded):
                        st.session_state["_restored_file_sig"] = _file_sig
                        _mark_backup()   # v2.18.0 — 불러온 JSON이 곧 마지막 백업
                        st.session_state["_backup_at"] = "불러온 파일"
                        st.success("✅ 프로젝트 복원 완료")
                        st.rerun()
                    else:
                        st.error("❌ 올바르지 않은 프로젝트 파일")
                except Exception as e:
                    st.error(f"❌ 불러오기 실패: {e}")
            else:
                st.success("✅ 프로젝트 복원 완료 (상단 STEP 2 · BUILD-UP 탭으로 이동하세요)")

    # ──── v2.12.5: 자동 저장본 ────
    st.markdown("---")
    st.markdown("##### 🕘 자동 저장본")
    st.caption(
        "Core Arc·Extension 10화 구간, 회차 본문·재집필·검수가 끝날 때마다, 그리고 화면이 갱신될 때 "
        "바뀐 내용이 있으면 자동으로 저장됩니다 (작품별 최근 10개). 앱이 오래 쉬어 잠들거나 재부팅되면 "
        "자동 저장본도 지워지므로, 중요한 단계마다 위 📥 JSON 저장을 함께 해 두세요."
    )
    _as_list = list_autosaves()
    if not _as_list:
        st.caption("아직 자동 저장본이 없습니다.")
    else:
        _as_pick = st.selectbox(
            "자동 저장본",
            list(range(len(_as_list))),
            format_func=lambda i: (f"{_as_list[i]['at']} · {_as_list[i]['title']} · Core {_as_list[i]['core']}화"
                                   f" · 본문 {_as_list[i]['eps']}화"
                                   + (f" · {_as_list[i]['reason']}" if _as_list[i]['reason'] else "")),
            key="autosave_pick",
            label_visibility="collapsed",
        )
        _asc1, _asc2 = st.columns(2)
        with _asc1:
            if st.button("↩ 이 자동 저장본으로 되돌리기", width="stretch", key="autosave_restore"):
                try:
                    with open(_as_list[_as_pick]["path"], encoding="utf-8") as _fh:
                        if restore_project_snapshot(json.load(_fh)):
                            st.session_state["_autosave_sig"] = None
                            st.session_state["_backup_sigs"] = None   # v2.18.0 — 자동 저장본은 백업이 아니다
                            st.session_state["_backup_at"] = None
                            st.success("✅ 자동 저장본 복원 완료")
                            st.rerun()
                except Exception as e:
                    st.error(f"❌ 자동 저장본 불러오기 실패: {e}")
        with _asc2:
            try:
                with open(_as_list[_as_pick]["path"], "rb") as _fh:
                    st.download_button("📥 이 자동 저장본 내려받기 (.json)", data=_fh.read(),
                                       file_name=_as_list[_as_pick]["file"], mime="application/json",
                                       width="stretch", key="autosave_dl")
            except OSError:
                pass

# 세션이 비어 있는데 자동 저장본이 있으면 알려 준다 (탭이 닫혔거나 연결이 끊긴 뒤)
if not st.session_state.get("concept_card") and not st.session_state.get("core_arc"):
    _as_top = list_autosaves()
    if _as_top:
        with st.container(border=True):
            st.warning(f"🕘 이전 작업이 남아 있습니다 — {_as_top[0]['at']} · {_as_top[0]['title']} · "
                       f"Core {_as_top[0]['core']}화 · 본문 {_as_top[0]['eps']}화"
                       + (f" · {_as_top[0]['reason']}" if _as_top[0].get('reason') else ""))
            if st.button("↩ 가장 최근 자동 저장본 불러오기", type="primary", width="stretch",
                         key="autosave_quick_restore"):   # v2.18.0 — 한 번에 되살리기
                try:
                    with open(_as_top[0]["path"], encoding="utf-8") as _fh:
                        if restore_project_snapshot(json.load(_fh)):
                            st.session_state["_autosave_sig"] = None
                            st.session_state["_backup_sigs"] = None
                            st.rerun()
                except Exception as e:
                    st.error(f"❌ 불러오기 실패: {e}")
            st.caption("다른 시점이 필요하면 위 💾 프로젝트 저장 / 불러오기 → 🕘 자동 저장본에서 고릅니다. "
                       "앱이 오래 잠들었다 깨면 자동 저장본도 지워지므로, 그때는 받아 둔 백업 JSON을 불러옵니다.")

# ══════════════════════════════════════════════
# v2.18.0 — 📋 작업 현황판 (화면 맨 위)
# ══════════════════════════════════════════════
def _render_work_board():
    S = st.session_state
    cc = S.get("concept_card")
    if not (cc or S.get("core_arc") or S.get("episodes_15") or S.get("episodes_19")):
        return
    slot_key = "episodes_15" if (S.get("episodes_15") or not S.get("episodes_19")) else "episodes_19"
    rt = "15금" if slot_key == "episodes_15" else "19금"
    slot = {int(k): v for k, v in (S.get(slot_key) or {}).items() if str(k).isdigit() and v}
    done = sorted(slot)
    n_cont = 0
    while (n_cont + 1) in slot:
        n_cont += 1
    std = S.get("standard_results") or {}
    under = [e for e in done if (std.get(e) or std.get(str(e)) or {}).get("verdict") == "기준 미달"]
    core_n = len(S.get("core_arc") or [])
    changes = _backup_changes()
    dirty = changes is None or bool(changes)
    active = []
    for key, label in (("batch_active", "⚡ 몰아쓰기"), ("fix_active", "🛠 보정"),
                       ("ledger_active", "🧾 대장 만들기"), ("rev_active", "🔁 구간 재설계")):
        a = S.get(key)
        if a:
            if key == "batch_active":
                tg = a.get("targets") or []
                dn = a.get("done") or []
                active.append(f"{label} EP{tg[0] if tg else ''}~EP{tg[-1] if tg else ''} ({len(dn)}/{len(tg)}화 완료)")
            elif key == "rev_active":
                active.append(f"{label} EP{a.get('start')}~EP{a.get('end')}")
            else:
                active.append(f"{label} ({len(a.get('done') or [])}/{len(a.get('targets') or [])}화)")

    with st.container(border=True):
        st.markdown("**📋 작업 현황판**")
        c1, c2, c3 = st.columns(3)
        c1.metric(f"원고 ({rt})", f"{len(done)}화" + (f" / {core_n}" if core_n else ""))
        c2.metric("기준 미달", f"{len(under)}화")
        c3.metric("마지막 백업", S.get("_backup_at") or "없음")

        # 백업 상태
        if changes is None:
            st.error("💾 이 세션에서 아직 백업 JSON을 받지 않았습니다. 새로고침하거나 앱이 잠들면 지금 화면의 작업이 사라집니다.")
        elif changes:
            st.error("💾 백업 필요 — 마지막 백업 이후 바뀐 것: " + ", ".join(changes[:12])
                     + (" …" if len(changes) > 12 else ""))
        else:
            st.success(f"💾 백업 최신 ({S.get('_backup_at')}) — 지금 화면과 마지막으로 받은 JSON이 같습니다.")
        _title = re.sub(r"[^\w\-]", "_", (cc or {}).get("title", "wuxia") if isinstance(cc, dict) else "wuxia")[:40]
        b1, b2 = st.columns(2)
        with b1:
            st.download_button(
                "💾 백업 JSON 받기", type="primary" if dirty else "secondary",
                data=json.dumps(build_project_snapshot(), ensure_ascii=False, indent=2).encode("utf-8"),
                file_name=f"{_title}_EP{n_cont:03d}_백업_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
                mime="application/json", width="stretch", key="board_json", on_click=_mark_backup,
            )
        with b2:
            if done:
                if S.get("_board_docx_sig") == _work_sigs().get("core", 0) + sum(
                        v for k, v in _work_sigs().items() if k != "core") and S.get("_board_docx"):
                    st.download_button(
                        f"📄 전체 원고 DOCX 받기 (EP{done[0]}~EP{done[-1]})", data=S["_board_docx"],
                        file_name=f"{_title}_EP{done[0]:03d}-{done[-1]:03d}_{rt}_원고_{datetime.now().strftime('%Y%m%d_%H%M')}.docx",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        width="stretch", key="board_docx_dl",
                    )
                elif st.button(f"📄 전체 원고 DOCX 만들기 (EP{done[0]}~EP{done[-1]})",
                               width="stretch", key="board_docx_make"):
                    try:
                        S["_board_docx"] = build_season_docx(
                            slot, cc, rating="19" if rt == "19금" else "15",
                            platform=(cc or {}).get("target_platform", "문피아") if isinstance(cc, dict) else "문피아",
                        )
                        _ws = _work_sigs()
                        S["_board_docx_sig"] = _ws.get("core", 0) + sum(v for k, v in _ws.items() if k != "core")
                        st.rerun()
                    except Exception as _ex:
                        st.caption(f"DOCX 생성 실패: {_ex}")

        # v2.24.0 — API 사용량 (이 프로젝트 기록)
        _ul = S.get("api_usage") or []
        if _ul:
            _tot = sum(x.get("usd", 0) for x in _ul)
            _today = datetime.now().strftime("%m-%d")
            _td = sum(x.get("usd", 0) for x in _ul if str(x.get("at", "")).startswith(_today))
            with st.expander(f"💵 API 사용 기록 — 오늘 ${_td:.2f} · 누적 ${_tot:.2f} (추정, {len(_ul)}회 호출)", expanded=False):
                st.caption("호출마다 응답에 담긴 실제 토큰 수에 가격표 단가를 곱한 값입니다. 정확한 청구액은 Claude Console Usage에서 확인합니다.")
                st.dataframe([{k: x.get(k) for k in ("at", "label", "model", "in", "cache_read", "out", "search", "usd")}
                              for x in _ul[-60:][::-1]], width="stretch", hide_index=True)

        # 진행 중 작업
        for a in active:
            st.info(f"⏳ 진행 중: {a} — 끊겨도 남은 회차부터 이어 갑니다. 이 창을 닫거나 새로고침하지 마세요.")

        # 다음 할 일
        steps = []
        if S.get("open_item_proposals"):
            steps.append(f"🧩 엔진 제안 {len(S['open_item_proposals'])}건이 기다립니다 — STEP 2 🧩 미정 해결에서 "
                         "질문마다 안 하나를 골라 [안 N 채택] 누르기")
        if dirty:
            steps.append("위 💾 백업 JSON 받기")
        if not cc:
            steps.append("STEP 1에서 컨셉 카드 만들기")
        elif not core_n:
            steps.append("STEP 2에서 Core Arc 50화 설계")
        elif not active:
            _lg = S.get("continuity_ledger") or {}
            _miss = [e for e in done if not (_lg.get(e) or _lg.get(str(e)))]
            if done and _miss:
                steps.append(f"연속성 대장이 없는 회차 {len(_miss)}화 (EP{', EP'.join(str(e) for e in _miss[:6])}"
                             + (" …" if len(_miss) > 6 else "") + ") — STEP 3 🧾 연속성 대장에서 대장 만들기")
            elif done and _lg and not any(isinstance((_lg.get(e) or _lg.get(str(e)) or {}).get("end_state"), dict)
                                          for e in done):
                steps.append("연속성 대장에 v2.19 새 항목(끝 상태·소지품·대사 기록)이 없습니다 — "
                             "🧾 연속성 대장에서 '이미 있는 대장도 다시 만든다'를 켜고 대장 만들기")
            if not S.get("hook_schedule"):
                steps.append("🪝 떡밥 스케줄 만들기 — STEP 2에서 '엔진 초안 만들기' 후 표에서 고치기 (1화 몰빵 · N화마다 회수)")
            else:
                _hiss = hook_schedule_check(S.get("hook_schedule"), core_n or 50, S.get("hook_block") or 5)
                if _hiss:
                    steps.append(f"떡밥 스케줄 점검 {len(_hiss)}건 — " + _hiss[0])
            if done and not (S.get("canon_glossary") or "").strip():
                steps.append("📚 세계관 사전 확정 — 🧾 연속성 대장 칸에서 '대장에서 초안 만들기' 후 ⚠ 항목을 하나로 고치기")
            if under:
                steps.append(f"기준 미달 {len(under)}화 (EP{', EP'.join(str(e) for e in under[:8])}"
                             + (" …" if len(under) > 8 else "")
                             + ") — 직접 고치거나 STEP 3 🛠 기준 미달 보정에서 고를 회차만 보정")
            rv = _revised_through()
            if n_cont < core_n:
                if rv and n_cont >= rv:
                    steps.append(f"EP{n_cont + 1}~EP{min(core_n, n_cont + 5)} 설계는 구간 재설계 전 것입니다 — "
                                 f"STEP 2 Core Arc 🔁 구간 재설계로 새 EP{n_cont} 엔딩에 맞추기")
                steps.append(f"STEP 3 ⚡ 몰아쓰기 — 시작 EP{n_cont + 1}")
            else:
                steps.append("50화 완주 — 📄 전체 원고 DOCX 받기")
        # v2.26.0 — 지금 할 일은 하나만 크게. 나머지는 접어 둔다.
        if steps:
            st.info(f"### 👉 지금 할 일\n**{steps[0]}**")
            if len(steps) > 1:
                with st.expander(f"그다음 할 일 {len(steps) - 1}개", expanded=False):
                    st.markdown("\n".join(f"{i}. {x}" for i, x in enumerate(steps[1:], 2)))

    # 새로고침·창 닫기 경고 — 백업 안 된 변경이 있거나 작업이 돌고 있을 때만
    _need_guard = "true" if (dirty or active) else "false"
    _components.html(
        "<script>try{const w=window.parent;w.__bjDirty=" + _need_guard + ";"
        "if(!w.__bjHooked){w.addEventListener('beforeunload',function(e){if(w.__bjDirty){e.preventDefault();"
        "e.returnValue='';}});w.__bjHooked=true;}}catch(e){}</script>",
        height=0,
    )


_render_work_board()



# ══════════════════════════════════════════════
# 메인 탭 구조 (3단계 파이프라인)
# ══════════════════════════════════════════════
tab1, tab2, tab3 = st.tabs([
    "STEP 1 · CONCEPT",
    "STEP 2 · BUILD-UP",
    "STEP 3 · WRITING",
])


# ══════════════════════════════════════════════
# STEP 1: CONCEPT (컨셉 카드 생성) — v2.0 4탭 구조
# ══════════════════════════════════════════════
with tab1:
    st.markdown('<div class="section-header"><span>CONCEPT · 작품 컨셉 설계</span></div>', unsafe_allow_html=True)

    st.caption(
        "아래 5가지 방식 중 **하나만** 골라 컨셉 카드를 만듭니다. "
        "기획서와 작가 방향 메모, 이미 쓴 원고가 있으면 첫 번째 🧭 통합 시작을 권합니다."
    )

    sub_tabs_1 = st.tabs([
        "🧭 통합 시작 (권장)",  # v2.10.0 신규
        "📄 기획서 업로드",
        "💡 아이디어 생성",
        "✏️ 직접 입력",
        "🌱 IdeaSeed JSON",  # v2.0 신규
    ])

    # ── 서브탭 0: 통합 시작 (v2.11.0 — 정본 기획서 하나 → 진단 → 채택) ──
    # 기획서는 100점짜리가 아니다. 통째로 따르지 않고, 엔진이 요소 단위로
    # 진단한 뒤 작가가 고른 것만 가져간다.
    with sub_tabs_1[0]:
        st.caption(
            "정본 기획서 파일 하나로 시작합니다. 엔진이 기획서를 진단해 **강한 부분은 그대로 가져오고, "
            "약한 부분은 보강 제안과 함께 보여줍니다.** 무엇을 쓸지는 작가가 표에서 고릅니다."
        )
        st.caption(
            "줄 앞에 표시를 붙이면 진단 없이 그대로 따릅니다 — "
            "**[확정]** 그대로 채택 · **[검토]** 작가 결정 · **[미정]** 비워 둠 · **[참고·원고]** 작가 원고 속 장면 (예시 — 더 나은 설계면 바뀔 수 있음). "
            "'작가 방향' 섹션은 자동으로 최우선 지시가 됩니다."
        )
        _u_brief = st.file_uploader(
            "정본 기획서 (DOCX / HWP / PDF / TXT / MD)",
            type=["docx", "hwp", "pdf", "txt", "md"],
            key="u_brief",
        )
        if _u_brief is not None:
            try:
                _new_brief = parse_brief(_u_brief)
                if _new_brief and _new_brief != st.session_state.brief_text:
                    st.session_state.brief_text = _new_brief
                    st.session_state.brief_diagnosis = None
                    st.session_state.adoption_block = ""
            except Exception as _e:
                st.error(f"기획서 읽기 실패: {_e}")

        _brief = st.session_state.brief_text or ""
        if _brief:
            _tg, _untag, _dsec = parse_tagged_brief(_brief)
            _cnt = {k: sum(1 for x in _tg if x["tag"] == k) for k in ("확정", "참고·원고", "검토", "미정")}
            _secs = extract_brief_sections(_brief)
            st.caption(
                f"기획서 {len(_brief):,}자 · 섹션 {len([k for k in _secs if k != 'other'])}개 · "
                f"표시 — 확정 {_cnt['확정']} · 참고 원고 {_cnt['참고·원고']} · 검토 {_cnt['검토']} · 미정 {_cnt['미정']} · "
                f"작가 방향 {'있음' if _dsec.strip() else '없음'}"
            )

        with st.expander("추가 입력 (선택) — 메모 · 작가 원고(기준점) 파일 · 생성 범위", expanded=False):
            st.session_state.author_direction = st.text_area(
                "추가 작가 메모 (기획서의 '작가 방향'에 덧붙일 내용)",
                value=st.session_state.author_direction,
                height=120,
                key="u_direction",
            )
            _u_eps = st.file_uploader(
                "작가 원고 파일 — 기준점 (여러 개 · 파일 이름의 EP001 / 1화로 회차 인식 · 본문으로 들어가지 않고 비교·참고용)",
                type=["docx", "txt", "md"],
                accept_multiple_files=True,
                key="u_eps",
            )
            _u_rating = st.radio("원고 수위", ["15금", "19금"], horizontal=True, key="u_rating")
            _uc1, _uc2, _uc3 = st.columns(3)
            with _uc1:
                _do_concept = st.checkbox("컨셉 카드", value=True, key="u_do_concept")
                _do_martial = st.checkbox("초식 바이블", value=True, key="u_do_martial")
            with _uc2:
                _do_story = st.checkbox("스토리라인", value=True, key="u_do_story")
                _do_world = st.checkbox("세계관 바이블 초안", value=True, key="u_do_world")
            with _uc3:
                _do_device = st.checkbox("서사 장치 초안", value=True, key="u_do_device")

        # ── ① 진단 ──
        if st.button("① 기획서 진단", width="stretch", key="u_diag",
                     disabled=not _brief.strip(),
                     type="primary" if not st.session_state.brief_diagnosis else "secondary"):
            with st.spinner("기획서를 요소 단위로 진단하는 중... (1~2분)"):
                _tg, _untag, _dsec = parse_tagged_brief(_brief)
                _raw = call_claude(build_brief_diagnosis_prompt(_untag, _tg),
                                   max_tokens=MAX_TOKENS_EPISODE)
                _p = safe_json(_raw)
                if isinstance(_p, dict) and isinstance(_p.get("items"), list):
                    st.session_state.brief_diagnosis = {
                        "rows": diagnosis_rows(_p["items"], _tg),
                        "overall": str(_p.get("overall") or ""),
                        "brief_sig": _brief_sig(),
                    }
                    st.rerun()
                else:
                    st.error("진단 실패 — 응답을 JSON으로 해석하지 못했습니다. 다시 눌러 주세요.")

        _diag = st.session_state.brief_diagnosis
        if _diag and _diag.get("rows"):
            import pandas as _pd
            _rows = _diag["rows"]
            _vc = {v: sum(1 for r in _rows if r["verdict"] == v) for v in DIAG_VERDICTS}
            st.markdown(
                f"**진단 결과** — 작가 확정 {_vc['LOCK']} · 강점 {_vc['KEEP']} · 보강 후보 {_vc['IMPROVE']} · "
                f"작가 결정 {_vc['DECIDE']} · 빈칸 {_vc['GAP']}"
            )
            if _diag.get("overall"):
                st.info(_diag["overall"])
            st.caption(
                "**채택** 칸에서 고릅니다. 원문 유지 = 그 원문을 쓴다 · 제안 채택 = 제안 칸의 내용으로 쓴다 "
                "(제안 칸은 직접 고쳐 써도 됩니다) · 보류 = 원문을 따르지 않고 비워 둔다. "
                "기본값은 강점만 '원문 유지', 나머지는 '보류'입니다."
            )
            _show = [r for r in _rows if r["verdict"] != "LOCK"]
            _df = _pd.DataFrame([{
                "영역": r["area"], "요소": r["element"],
                "판정": DIAG_VERDICTS.get(r["verdict"], r["verdict"]),
                "강점": r["strength"], "약점": r["weakness"],
                "제안": r["proposal"], "채택": r["choice"],
            } for r in _show])
            _ed = st.data_editor(
                _df,
                width="stretch",
                hide_index=True,
                key=f"diag_editor_{_diag.get('brief_sig', '')}",
                disabled=["영역", "요소", "판정", "강점", "약점"],
                column_config={
                    "채택": st.column_config.SelectboxColumn("채택", options=DIAG_CHOICES, required=True),
                    "제안": st.column_config.TextColumn("제안 (직접 고쳐 써도 됨)"),
                },
            )
            with st.expander(f"작가 확정 줄 {_vc['LOCK']}개 (진단 없이 그대로 채택)", expanded=False):
                st.markdown("\n".join(f"- ({r['area']}) {r['quote']}" for r in _rows if r["verdict"] == "LOCK"))

            # ── ② 채택해서 시작 ──
            if st.button("② 채택해서 시작", type="primary", width="stretch", key="u_start"):
                _edited = _ed.fillna("").to_dict("records")
                _final = [r for r in _rows if r["verdict"] == "LOCK"]
                for _r, _e in zip(_show, _edited):
                    _r = dict(_r)
                    _r["choice"] = _e.get("채택") or "보류"
                    _r["proposal"] = str(_e.get("제안") or "")
                    _final.append(_r)
                st.session_state.brief_diagnosis["rows"] = _final
                st.session_state.adoption_block = compose_adoption_block(_final)
                _report = {"steps": [], "pending": [], "episodes": []}
                _dir = _effective_direction()

                # 작가 원고 → 기준점 등록 (v2.12.0 — 본문 슬롯에 넣지 않는다)
                _bm = dict(st.session_state.benchmarks or {})
                _next = max([0] + [int(k) for k in _bm.keys() if str(k).isdigit()]) + 1
                for _f in (_u_eps or []):
                    try:
                        _txt = parse_brief(_f)
                    except Exception as _e:
                        st.error(f"{_f.name} 읽기 실패: {_e}")
                        continue
                    _ep = _ep_from_filename(_f.name) or _next
                    _next = max(_next, _ep + 1)
                    _bm[_ep] = {"text": _txt, "file": _f.name,
                                "imported_at": datetime.now().isoformat(timespec="seconds")}
                    st.session_state.benchmark_results.pop(_ep, None)
                    _report["episodes"].append(f"EP{_ep} 기준점 ← {_f.name} ({len(_txt):,}자)")
                st.session_state.benchmarks = _bm
                _canon = build_canon_excerpt(_canon_episodes())

                _cc_old = st.session_state.concept_card or {}
                _cc = dict(_cc_old)
                with st.status("채택한 내용으로 STEP 1 재료를 만드는 중...", expanded=True) as _status:
                    if _do_concept:
                        st.write("① 컨셉 카드 작성 중...")
                        _parsed = _coerce_concept_card(safe_json(call_claude(
                            build_parse_brief_prompt(_brief, _dir, _canon), max_tokens=MAX_TOKENS_STRUCTURE)))
                        if _parsed:
                            for _k in ("world_type", "fantasy_level", "fantasy_peak_level",
                                       "fantasy_peak_from_ep", "world_bible", "mentorship_ledger",
                                       "awakening_graph", "reference_diff"):
                                if _k in _cc_old and _k not in _parsed:
                                    _parsed[_k] = _cc_old[_k]
                            _cc = _parsed
                            _report["steps"].append("✅ 컨셉 카드")
                        else:
                            _report["steps"].append("❌ 컨셉 카드 — JSON 해석 실패 (이전 카드 유지)")
                    _cc["author_direction"] = _dir
                    st.session_state.concept_card = _cc
                    _stamp("concept_card")

                    if _do_martial:
                        st.write("② 초식 바이블 추출 중...")
                        _p = safe_json(call_claude(build_martial_bible_prompt(_brief, _cc),
                                                   max_tokens=MAX_TOKENS_STRUCTURE))
                        if isinstance(_p, dict) and _p:
                            st.session_state.martial_bible = _p
                            _stamp("martial_bible")
                            _report["steps"].append("✅ 초식 바이블")
                        else:
                            _report["steps"].append("❌ 초식 바이블 — 해석 실패")

                    if _do_story:
                        st.write("③ 스토리라인 추출 중...")
                        _p = safe_json(call_claude(build_storyline_extract_prompt(_brief, _cc),
                                                   max_tokens=MAX_TOKENS_STRUCTURE))
                        if isinstance(_p, dict) and _p:
                            st.session_state.storyline_acts = _p
                            _stamp("storyline_acts")
                            _report["steps"].append("✅ 스토리라인")
                        else:
                            _report["steps"].append("❌ 스토리라인 — 해석 실패")

                    if _do_world:
                        st.write("④ 세계관 바이블 초안 작성 중...")
                        _wt = resolve_world_type(_cc)
                        _p = safe_json(call_claude(
                            build_world_bible_prompt(_brief, _cc, _wt, _dir, _canon),
                            max_tokens=MAX_TOKENS_STRUCTURE))
                        if isinstance(_p, dict) and isinstance(_p.get("fields"), dict):
                            _wb = dict(_cc.get("world_bible") or {})
                            _n = 0
                            for _k, _v in _p["fields"].items():
                                if isinstance(_v, str) and _v.strip() and not str(_wb.get(_k) or "").strip():
                                    _wb[_k] = _v.strip()
                                    _n += 1
                            _cc["world_bible"] = _wb
                            _cc.setdefault("world_type", _wt)
                            _wlab = {k: lb for k, lb, _g in WORLD_TYPES[_wt]["bible_fields"]}
                            _report["steps"].append(f"✅ 세계관 바이블 초안 — {_n}칸 채움 ({_wt})")
                            _report["pending"] += [f"세계관: {_wlab.get(x, x)}" for x in (_p.get("pending") or []) if isinstance(x, str)]
                        else:
                            _report["steps"].append("❌ 세계관 바이블 — 해석 실패")

                    if _do_device:
                        st.write("⑤ 서사 장치 초안 작성 중...")
                        _p = safe_json(call_claude(
                            build_narrative_devices_prompt(_brief, _cc, _dir, _canon),
                            max_tokens=MAX_TOKENS_STRUCTURE))
                        if isinstance(_p, dict):
                            _added = []
                            for _k in NARRATIVE_DEVICE_FIELDS:
                                _rr = [r for r in (_p.get(_k) or []) if isinstance(r, dict)
                                       and any(str(v or "").strip() for v in r.values())]
                                if _rr and not _cc.get(_k):
                                    _cc[_k] = _rr
                                    _added.append(f"{NARRATIVE_DEVICE_FIELDS[_k]['label'].split(' — ')[0]} {len(_rr)}행")
                            _report["steps"].append("✅ 서사 장치 — " + (", ".join(_added) or "새로 채운 표 없음 (이미 입력됨)"))
                            _report["pending"] += [f"서사 장치: {x}" for x in (_p.get("pending") or []) if isinstance(x, str)]
                        else:
                            _report["steps"].append("❌ 서사 장치 — 해석 실패")

                    st.session_state.concept_card = _cc
                    _status.update(label="통합 시작 완료", state="complete", expanded=False)
                _held = [r for r in _final if r.get("choice") == "보류" and r["verdict"] != "LOCK"]
                _report["pending"] = [f"보류: ({r['area']}) {r['element']}" for r in _held] + _report["pending"]
                st.session_state.unified_report = _report

        _rep = st.session_state.get("unified_report")
        if _rep:
            st.markdown("##### 통합 시작 결과")
            if _rep.get("episodes"):
                st.markdown("**등록된 기준점 원고** — " + " · ".join(_rep["episodes"]))
            st.markdown("\n".join(f"- {x}" for x in _rep.get("steps", [])))
            if _rep.get("pending"):
                with st.expander(f"작가 결정이 필요한 항목 {len(_rep['pending'])}개", expanded=False):
                    st.markdown("\n".join(f"- {x}" for x in _rep["pending"]))
            st.success(
                "다음 단계 → 상단 **STEP 2 · BUILD-UP**의 ⓪ 세계관 바이블 탭에서 초안을 확인한 뒤 "
                "① Core Arc를 생성하세요. 채택을 바꾸려면 위 표에서 고치고 ②를 다시 누르면 됩니다."
            )

    # ── 서브탭 1: 기획서 업로드 ──
    with sub_tabs_1[1]:
        st.caption("기획서 파일(DOCX/HWP/PDF/TXT/MD)을 업로드하면 컨셉 카드가 자동 생성됩니다.")
        uploaded = st.file_uploader(
            "기획서 파일을 올려주세요",
            type=["docx", "hwp", "pdf", "txt", "md"],
            key="brief_upload",
        )
        if uploaded is not None:
            try:
                brief_text = parse_brief(uploaded)
                st.session_state.brief_text = brief_text

                # 분량 정보 표시
                brief_len = len(brief_text)
                col_info1, col_info2 = st.columns(2)
                with col_info1:
                    st.metric("기획서 분량", f"{brief_len:,}자")
                with col_info2:
                    if brief_len > 12000:
                        st.info(
                            "12,000자 초과 — v2.4.0 섹션 인식 압축으로 분석합니다. "
                            "스토리라인·별첨은 별도 추출 버튼으로 전량 확보합니다."
                        )
                    else:
                        st.success("✅ 분량 적정")

                # ── v2.4.0: 섹션 인식 결과 표시 ──
                _sections = extract_brief_sections(brief_text)
                if _sections:
                    _label = {
                        "overview": "개요", "logline": "로그라인", "intent": "기획의도",
                        "world": "세계관", "character": "캐릭터", "synopsis": "시놉시스",
                        "storyline": "스토리라인", "episodes": "회차 구성",
                        "appendix": "별첨(무공·기보·무기)", "other": "기타",
                    }
                    with st.expander("🧩 인식된 기획서 섹션", expanded=True):
                        _rows = [
                            f"- **{_label.get(k, k)}** — {len(v):,}자"
                            for k, v in _sections.items() if v.strip()
                        ]
                        st.markdown("\n".join(_rows))
                        if "appendix" not in _sections:
                            st.caption(
                                "별첨 섹션이 인식되지 않았습니다. 무공·기보 설정이 "
                                "본문에 섞여 있으면 초식 바이블 추출로 회수됩니다."
                            )

                with st.expander("파싱된 기획서 내용 확인", expanded=False):
                    st.text_area("내용", brief_text, height=200, label_visibility="collapsed")

                if st.button("🔍 기획서 분석 → 컨셉 카드 생성", width="stretch", key="brief_to_concept"):
                    with st.spinner("기획서 분석 중... (긴 기획서는 1~2분 소요)"):
                        raw = call_claude(
                            build_parse_brief_prompt(brief_text),
                            max_tokens=MAX_TOKENS_STRUCTURE,
                        )
                        # debug=True로 상세 진단 정보 받기
                        parsed, debug_info = safe_json(raw, debug=True)
                        if parsed:
                            st.session_state.concept_card = _coerce_concept_card(parsed)
                            _stamp("concept_card")  # v2.10.0 기획서 버전 기록
                            st.success("✅ 컨셉 카드 생성 완료")
                            st.rerun()
                        else:
                            st.error("❌ JSON 파싱 실패")
                            with st.expander("🔍 디버그 정보 (개발자용)", expanded=True):
                                st.write(f"**실패 단계**: {debug_info.get('stage_failed', '?')}")
                                st.write(f"**원본 길이**: {debug_info.get('raw_length', 0):,}자")
                                st.write(f"**오류 메시지**: {debug_info.get('error', '?')}")
                                st.markdown("**LLM 원본 응답 (앞 2000자)**")
                                st.code(raw[:2000] if raw else "(빈 응답)", language="json")
                                if raw and len(raw) > 2000:
                                    st.markdown("**LLM 원본 응답 (끝 1000자)**")
                                    st.code(raw[-1000:], language="json")
                            st.info(
                                "💡 해결 방법:\n"
                                "1. **기획서가 너무 긴 경우**: 핵심 부분만 별도 파일로 줄여서 업로드\n"
                                "2. **결말 정보 누락**: 위 응답이 중간에 잘렸다면 max_tokens 한도 초과 — 짧은 기획서로 재시도\n"
                                "3. **재시도**: 같은 파일 그대로 다시 버튼 클릭 (LLM 응답 변동성 있음)"
                            )

                # ══════════════════════════════════════════
                # v2.4.0: 기획서 재료 추출 (초식 바이블 · 스토리라인)
                # ──────────────────────────────────────────
                # 컨셉 카드 한 번의 호출로 20,000자 기획서 전체를
                # 담을 수 없다. 재료별로 나눠 추출해 각각 저장한다.
                # ══════════════════════════════════════════
                st.markdown("---")
                st.markdown("##### ⚔️ 기획서 재료 추출 (v2.4.0)")
                st.caption(
                    "컨셉 카드가 담지 못하는 무공·초식·기보·무기 설정과 "
                    "막 구조 스토리라인을 별도로 추출해 보관합니다. "
                    "집필 단계에서 자동 주입됩니다."
                )

                col_ex1, col_ex2 = st.columns(2)

                with col_ex1:
                    if st.button("⚔️ 초식 바이블 추출", width="stretch",
                                 key="extract_martial_bible"):
                        with st.spinner("무공·초식·기보 설정 추출 중..."):
                            raw_mb = call_claude(
                                build_martial_bible_prompt(
                                    brief_text, st.session_state.concept_card
                                ),
                                max_tokens=MAX_TOKENS_STRUCTURE,
                            )
                            parsed_mb, dbg_mb = safe_json(raw_mb, debug=True)
                            if parsed_mb:
                                st.session_state.martial_bible = parsed_mb
                                _stamp("martial_bible")  # v2.10.0 기획서 버전 기록
                                st.success("✅ 초식 바이블 추출 완료")
                                st.rerun()
                            else:
                                st.error("❌ 초식 바이블 JSON 파싱 실패")
                                with st.expander("디버그 정보", expanded=True):
                                    st.write(f"실패 단계: {dbg_mb.get('stage_failed', '?')}")
                                    st.code((raw_mb or "")[:1500], language="json")

                with col_ex2:
                    if st.button("📖 스토리라인 추출", width="stretch",
                                 key="extract_storyline"):
                        with st.spinner("막 구조 스토리라인 추출 중..."):
                            raw_sl = call_claude(
                                build_storyline_extract_prompt(
                                    brief_text, st.session_state.concept_card
                                ),
                                max_tokens=MAX_TOKENS_STRUCTURE,
                            )
                            parsed_sl, dbg_sl = safe_json(raw_sl, debug=True)
                            if parsed_sl:
                                st.session_state.storyline_acts = parsed_sl
                                _stamp("storyline_acts")  # v2.10.0 기획서 버전 기록
                                st.success("✅ 스토리라인 추출 완료")
                                st.rerun()
                            else:
                                st.error("❌ 스토리라인 JSON 파싱 실패")
                                with st.expander("디버그 정보", expanded=True):
                                    st.write(f"실패 단계: {dbg_sl.get('stage_failed', '?')}")
                                    st.code((raw_sl or "")[:1500], language="json")

                # ── 추출 결과 표시 ──
                _mb = st.session_state.get("martial_bible") or {}
                if _mb:
                    _n_tax = len(_mb.get("power_taxonomy") or [])
                    _n_fac = len(_mb.get("faction_arts") or [])
                    _n_art = len(_mb.get("artifacts") or [])
                    _n_wp = len(_mb.get("weapons") or [])
                    _n_lock = len(_mb.get("author_locked_terms") or [])
                    _n_arts = sum(
                        len(g.get("arts") or [])
                        for g in (_mb.get("faction_arts") or [])
                        if isinstance(g, dict)
                    )
                    st.success(
                        f"⚔️ 초식 바이블 보유 — 무공 분류 {_n_tax} · "
                        f"유파 {_n_fac}(초식 {_n_arts}) · 기보 {_n_art} · "
                        f"무기 {_n_wp} · 고정 용어 {_n_lock}"
                    )
                    with st.expander("초식 바이블 보기 / 편집", expanded=False):
                        _mb_txt = st.text_area(
                            "martial_bible JSON",
                            value=json.dumps(_mb, ensure_ascii=False, indent=2),
                            height=320,
                            key="martial_bible_edit",
                        )
                        if st.button("💾 초식 바이블 저장", key="save_martial_bible"):
                            try:
                                st.session_state.martial_bible = json.loads(_mb_txt)
                                _stamp("martial_bible")  # v2.10.0 기획서 버전 기록
                                st.success("저장 완료")
                                st.rerun()
                            except Exception as je:
                                st.error(f"JSON 형식 오류: {je}")

                _sl = st.session_state.get("storyline_acts") or {}
                if _sl:
                    _n_acts = len(_sl.get("acts") or [])
                    _n_beats = sum(
                        len(a.get("beats") or [])
                        for a in (_sl.get("acts") or []) if isinstance(a, dict)
                    )
                    _has_open = bool((_sl.get("opening_scene") or {}).get("events"))
                    st.success(
                        f"📖 스토리라인 보유 — {_n_acts}막 · 비트 {_n_beats} · "
                        f"오프닝 장면 {'있음' if _has_open else '없음'}"
                    )
                    with st.expander("스토리라인 보기 / 편집", expanded=False):
                        _sl_txt = st.text_area(
                            "storyline_acts JSON",
                            value=json.dumps(_sl, ensure_ascii=False, indent=2),
                            height=320,
                            key="storyline_edit",
                        )
                        if st.button("💾 스토리라인 저장", key="save_storyline"):
                            try:
                                st.session_state.storyline_acts = json.loads(_sl_txt)
                                _stamp("storyline_acts")  # v2.10.0 기획서 버전 기록
                                st.success("저장 완료")
                                st.rerun()
                            except Exception as je:
                                st.error(f"JSON 형식 오류: {je}")
            except Exception as e:
                st.error(f"파일 읽기 실패: {e}")

    # ── 서브탭 2: 아이디어 생성 ──
    with sub_tabs_1[2]:
        st.caption("자유 형식의 아이디어를 입력하면 자동으로 컨셉 카드가 만들어집니다.")
        idea = st.text_area(
            "작품 아이디어 (자유 형식)",
            height=150,
            placeholder="예: 화산파 속가제자가 마교 호법의 배신으로 죽은 후 10년 전으로 회귀해 복수와 문파 재건을 시작한다. 여주는 당가의 독술 천재...",
            key="idea_input",
        )
        genre_hint = st.text_input(
            "장르 힌트 (선택)",
            placeholder="무협 / 판타지 무협 / 여성향 무협 등",
            key="genre_hint",
        )

        if st.button("💡 아이디어 → 컨셉 카드 생성", width="stretch",
                     disabled=not idea, key="idea_to_concept"):
            with st.spinner("컨셉 카드 설계 중..."):
                matches = match_formulas(idea, top_n=3)
                if matches:
                    with st.expander("공식 매칭 결과", expanded=False):
                        for k, score, label in matches:
                            st.write(f"  • {label} — 점수 {score:.1f}")

                raw = call_claude_opus(
                    build_generate_concept_prompt(idea, genre_hint),
                    max_tokens=MAX_TOKENS_STRUCTURE,
                )
                parsed = safe_json(raw)
                if parsed:
                    st.session_state.concept_card = _coerce_concept_card(parsed)
                    _stamp("concept_card")  # v2.10.0 기획서 버전 기록
                    st.success("✅ 컨셉 카드 생성 완료")
                    st.rerun()
                else:
                    st.error("❌ JSON 파싱 실패")
                    with st.expander("원본 응답"):
                        st.text(raw)

    # ── 서브탭 3: 직접 입력 (JSON 직접 편집) ──
    with sub_tabs_1[3]:
        st.caption("컨셉 카드 JSON을 직접 입력하거나 편집하세요.")
        existing_json = json.dumps(st.session_state.concept_card, ensure_ascii=False, indent=2) if st.session_state.concept_card else "{}"
        manual_json = st.text_area(
            "컨셉 카드 JSON",
            value=existing_json,
            height=400,
            key="manual_concept_json",
        )
        if st.button("💾 직접 입력한 JSON 저장", width="stretch", key="save_manual"):
            try:
                parsed = json.loads(manual_json)
                st.session_state.concept_card = _coerce_concept_card(parsed)
                _stamp("concept_card")  # v2.10.0 기획서 버전 기록
                st.success("✅ 컨셉 카드 저장 완료")
                st.rerun()
            except json.JSONDecodeError as e:
                st.error(f"JSON 파싱 오류: {e}")

    # ── 서브탭 4: IdeaSeed JSON (v2.0 신규) ──
    with sub_tabs_1[4]:
        st.caption(
            "Claude Max 무협 스킬에서 생성한 IdeaSeed JSON을 업로드하면 "
            "v2.0 콘셉트 카드로 자동 변환됩니다."
        )

        # v2.5.0: 재료 손실 경고 (사고 패턴 M)
        st.warning(
            "**기획서 DOCX가 있으면 📄 기획서 업로드 탭을 쓰십시오.**\n\n"
            "IdeaSeed JSON 스키마에는 인물 이름·문파명·초식명·별첨 무공 설정을 "
            "담는 필드가 없습니다(분류 태그와 로그라인·raw_idea 중심 구조). "
            "기획서를 이 경로로 넣으면 고유명사가 통과하지 못하고, "
            "변환 단계에서 빈 필드가 무협 관용구로 채워집니다.\n\n"
            "이 탭은 **기획서가 아직 없고 아이디어 단계일 때** 쓰는 경로입니다."
        )

        col_seed1, col_seed2 = st.columns([3, 1])

        with col_seed1:
            seed_upload = st.file_uploader(
                "IdeaSeed JSON 파일",
                type=["json"],
                key="ideaseed_upload",
            )

            seed_paste = st.text_area(
                "또는 IdeaSeed JSON 직접 붙여넣기",
                height=200,
                placeholder='{\n  "_idea_engine_meta": {...},\n  "title": "...",\n  "raw_idea": "...",\n  ...\n}',
                key="ideaseed_paste",
            )

        with col_seed2:
            st.markdown("**IdeaSeed 분석**")

            if seed_upload is not None:
                try:
                    seed_data = json.loads(seed_upload.read().decode("utf-8"))
                    st.session_state.wuxia_idea_seed_data = seed_data
                except Exception as e:
                    st.error(f"파일 읽기 실패: {e}")
            elif seed_paste.strip():
                try:
                    seed_data = json.loads(seed_paste)
                    st.session_state.wuxia_idea_seed_data = seed_data
                except json.JSONDecodeError:
                    st.warning("JSON 형식 확인 필요")

            seed_data = st.session_state.wuxia_idea_seed_data
            if seed_data:
                meta = seed_data.get("_idea_engine_meta", {})
                st.metric("Hook Score", meta.get("hook_score", "?"))
                st.metric("Verdict", meta.get("verdict", "?"))

                v3_class = seed_data.get("_v3_classification_wuxia", {})
                if v3_class:
                    st.markdown("**무협 분류**")
                    st.caption(f"공식: {v3_class.get('wuxia_formula_main', '?')}")
                    st.caption(f"주인공: {v3_class.get('protagonist_type', '?')}")
                    st.caption(f"톤: {v3_class.get('narrative_tone', '?')}")

        # 미결정 사항 처리
        seed_data = st.session_state.wuxia_idea_seed_data
        pending_resolved = {}
        if seed_data:
            pending = seed_data.get("pending_decisions", [])
            if pending:
                with st.expander(f"📌 작가 결정 필요 사항 ({len(pending)}개)", expanded=True):
                    st.caption("기획서 작성 시 결정되지 않은 사항입니다. 답변 후 변환하면 컨셉 카드에 반영됩니다.")
                    for i, q in enumerate(pending):
                        answer = st.text_input(
                            f"Q{i+1}: {q}",
                            key=f"pending_q_{i}",
                            placeholder="(공란이면 AI가 가장 합리적 기본값 적용)",
                        )
                        if answer:
                            pending_resolved[q] = answer

            # 변환 버튼
            if st.button(
                "🌱 IdeaSeed → 무협 컨셉 카드 변환",
                width="stretch",
                key="seed_to_concept",
                type="primary",
            ):
                with st.spinner("IdeaSeed → 컨셉 카드 변환 중..."):
                    seed_json_str = json.dumps(seed_data, ensure_ascii=False)
                    raw = call_claude_opus(
                        build_wuxia_ideaseed_to_concept_prompt(
                            seed_json_str,
                            pending_decisions_resolved=pending_resolved or None,
                        ),
                        max_tokens=MAX_TOKENS_STRUCTURE,
                    )
                    parsed = safe_json(raw)
                    if parsed:
                        st.session_state.concept_card = _coerce_concept_card(parsed)
                        _stamp("concept_card")  # v2.10.0 기획서 버전 기록
                        st.success("✅ IdeaSeed → 컨셉 카드 변환 완료")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error("❌ JSON 파싱 실패")
                        with st.expander("원본 응답"):
                            st.text(raw[:3000])
        else:
            st.info("위에서 IdeaSeed JSON을 업로드하거나 붙여넣으세요.")

    # ──── 컨셉 카드 표시 & 편집 ────
    if st.session_state.concept_card:
        st.markdown('<div class="sub-tab-header">📄 컨셉 카드</div>', unsafe_allow_html=True)

        cc = st.session_state.concept_card

        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown(f"### {cc.get('title', '(제목 없음)')}")
            st.markdown(f"**로그라인:** {cc.get('logline', '')}")
            st.markdown(f"**장르:** {cc.get('genre', '')}")

            # formula/protagonist 키는 경로별로 이름이 다름:
            #   아이디어·직접입력 경로 → formula_key / protagonist_type
            #   IdeaSeed 변환 경로     → wuxia_formula_main / protagonist_type
            _formula_key = cc.get("formula_key") or cc.get("wuxia_formula_main") or ""
            _ptype_key = cc.get("protagonist_type") or ""
            formula_label = WUXIA_FORMULAS.get(_formula_key, {}).get('label', _formula_key)
            ptype_label = PROTAGONIST_TYPES.get(_ptype_key, {}).get('label', _ptype_key)
            st.markdown(f"**공식:** {formula_label}")
            st.markdown(f"**주인공 유형:** {ptype_label}")

        with col2:
            # 타깃/등급도 경로별 키명 폴백
            _platform = cc.get("target_platform") or cc.get("locked_distribution_priority") or ""
            _rating = cc.get("target_rating") or cc.get("rating") or ""
            st.markdown(f"**타깃 플랫폼:** {_platform}")
            st.markdown(f"**등급:** {_rating}")
            motifs = _normalize_motifs(cc.get("narrative_motifs"))
            if motifs:
                st.markdown(f"**모티프:** {', '.join(motifs[:3])}")

        with st.expander("전체 JSON 보기 / 편집", expanded=False):
            edited = st.text_area(
                "컨셉 카드 JSON",
                value=json.dumps(cc, ensure_ascii=False, indent=2),
                height=400,
                label_visibility="collapsed",
            )
            if st.button("💾 편집 내용 저장"):
                try:
                    st.session_state.concept_card = _coerce_concept_card(json.loads(edited))
                    _stamp("concept_card")  # v2.10.0 기획서 버전 기록
                    st.success("저장 완료")
                    st.rerun()
                except json.JSONDecodeError as e:
                    st.error(f"JSON 오류: {e}")

        # ──── 컨셉 증강 ────
        if st.button("✨ 빈 필드 자동 보강", width="stretch"):
            with st.spinner("보강 중..."):
                raw = call_claude(
                    build_augment_concept_prompt(json.dumps(cc, ensure_ascii=False)),
                    max_tokens=MAX_TOKENS_STRUCTURE,
                )
                parsed = safe_json(raw)
                augmented = _coerce_concept_card(parsed)
                if augmented:
                    # v2.10.0: 원래 비어 있던 인물 이름 칸은 보강 결과에서 다시 비운다
                    #   (이름 창작 이중 차단 — 원칙 M)
                    for _role in ("protagonist", "female_lead", "male_lead", "villain", "mentor"):
                        _o = cc.get(_role) if isinstance(cc.get(_role), dict) else {}
                        _a = augmented.get(_role)
                        if isinstance(_a, dict) and not str(_o.get("name") or "").strip():
                            _a["name"] = ""
                    _orig_names = {str(c.get("name") or "").strip()
                                   for c in (cc.get("key_supporting_chars") or []) if isinstance(c, dict)}
                    if isinstance(augmented.get("key_supporting_chars"), list):
                        augmented["key_supporting_chars"] = [
                            c for c in augmented["key_supporting_chars"]
                            if isinstance(c, dict) and str(c.get("name") or "").strip() in _orig_names
                        ]
                    for _k in ("author_direction", "world_type", "fantasy_level", "fantasy_peak_level",
                               "fantasy_peak_from_ep", "world_bible", "mentorship_ledger",
                               "awakening_graph", "reference_diff"):
                        if _k in cc and _k not in augmented:
                            augmented[_k] = cc[_k]
                    st.session_state.concept_card = augmented
                    _stamp("concept_card")  # v2.10.0 기획서 버전 기록
                    st.success("보강 완료")
                    st.rerun()
                else:
                    # 보강 실패 — 기존 카드를 보존하고 알림만
                    st.error("보강 결과를 해석하지 못했습니다. 기존 카드를 유지합니다. 다시 시도해 주세요.")

        # ──── 다음 단계 안내 ────
        st.markdown("---")

        # 필수 값 점검 (경로별 키명 폴백 반영)
        _missing = []
        if not (cc.get("formula_key") or cc.get("wuxia_formula_main")):
            _missing.append("공식")
        if not (cc.get("target_platform") or cc.get("locked_distribution_priority")):
            _missing.append("타깃 플랫폼")
        if not (cc.get("target_rating") or cc.get("rating")):
            _missing.append("등급")

        if _missing:
            st.warning(
                "다음 항목이 비어 있습니다: **"
                + ", ".join(_missing)
                + "**\n\n"
                "위 **전체 JSON 보기 / 편집**에서 직접 채우거나, **빈 필드 자동 보강**을 사용할 수 있습니다. "
                "이 값들은 STEP 2 Core Arc 설계에 쓰이므로 채워두시길 권장합니다."
            )
        else:
            st.success("컨셉 카드가 준비되었습니다. 위 상단 **STEP 2 · BUILD-UP** 탭으로 이동해 Core Arc 설계를 시작하세요.")

        st.info(
            "다음 단계 → 상단 **STEP 2 · BUILD-UP** 탭을 클릭하면 "
            "Core Arc 50화 비트 · 떡밥 맵 · 캐릭터 바이블을 설계합니다."
        )


# ══════════════════════════════════════════════
# STEP 2: BUILD-UP (Arc + Plant Map + Character Bible)
# ══════════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-header"><span>BUILD-UP · 서사 구조 설계</span></div>', unsafe_allow_html=True)

    if not st.session_state.concept_card:
        st.warning("먼저 STEP 1에서 컨셉 카드를 생성해주세요.")
    else:
        st.caption(
            "⓪ 세계관 바이블을 먼저 확정한 뒤 ①②③을 순서대로 생성하면 "
            "STEP 3 집필로 넘어갈 수 있습니다. Extension Arc와 무공 대전은 선택 사항입니다."
        )

        # v2.10.0: 기획서가 바뀐 뒤 이전 기획서로 만든 산출물이 남아 있으면 경고
        _stale, _legacy = _stale_artifacts()
        if _stale:
            st.warning(
                "⚠️ 기획서 또는 작가 방향 메모가 바뀐 뒤 갱신되지 않은 산출물: **"
                + " · ".join(_stale) + "** — 이전 기획서 기준입니다. 다시 생성을 권장합니다."
            )
        if _legacy:
            st.caption("버전 기록이 없는 산출물(v2.10.0 이전 생성): " + " · ".join(_legacy))

        # ──── v2.22.0: 🧩 미정 해결 — 엔진이 구체적 방법을 찾아 제안 ────
        _open = collect_open_items(st.session_state.concept_card, st.session_state.core_arc,
                                   st.session_state.get("resolved_items"))
        _props = st.session_state.get("open_item_proposals") or {}
        with st.expander(f"🧩 미정 해결 — 엔진 제안 (검색·창작) · 미정 {len(_open)}건 · 제안 대기 {len(_props)}건",
                         expanded=bool(_props)):
            st.caption("설계에 남은 '미정·작가 결정'과 작가님이 적은 질문을 엔진이 풉니다. 항목마다 서로 다른 장면형 안 3개를 "
                       "만들고, 필요하면 웹 검색으로 실제 무술·경기 규칙·무협 관습을 참고합니다. 채택한 안만 작가 설정 잠금에 "
                       "들어가 이후 Core Arc 재설계와 집필을 묶습니다. 항목당 1~2분.")
            st.text_area("작가가 묻는 항목 (한 줄에 하나)", key="open_items_custom", height=90,
                         placeholder="교내 선발대회 준결승에서 지훈이 주미를 치지 않고 이기는 구체적 방법\n"
                                     "천하대회 본선에 나올 다른 학교 대표 4~6명 (학교·무공·약점)")
            _custom = [x.strip(" -·") for x in (st.session_state.get("open_items_custom") or "").splitlines() if x.strip()]
            _done_q = set(st.session_state.get("resolved_items") or []) | set(_props)
            _skipped = [x for x in _custom if x in _done_q]
            _custom = [x for x in _custom if x not in _done_q]
            if _skipped:
                st.caption(f"이미 채택했거나 제안을 받은 질문 {len(_skipped)}개는 다시 보내지 않습니다. 칸에서 지우셔도 됩니다.")
            if len(_custom) > 5:
                st.warning(f"한 번에 5개까지 풉니다. 적힌 {len(_custom)}개 중 앞 5개만 보냅니다. 나머지는 다음 차례에 넣어 주십시오.")
            _custom = _custom[:5]
            st.caption("적은 질문은 자동으로 포함됩니다. 입력 뒤 칸 바깥을 한 번 클릭하면 아래 버튼 숫자가 바뀝니다.")
            _room = 5 - len(_custom)
            _found = []
            if _open and _room > 0:
                _found = st.multiselect(f"설계에서 찾은 미정 항목 추가 (선택, 최대 {_room}개)",
                                        [f"[{o['src']}] {o['text']}" for o in _open],
                                        max_selections=_room, key="open_pick_found")
            _pick = _custom + list(_found)[:_room]
            _srch = st.checkbox("웹 검색으로 참고 자료 찾기", value=True, key="open_search")
            if st.button(f"🧩 {len(_pick)}건 제안 받기", type="primary", disabled=not _pick, key="open_go"):
                _resolve_open_items(_pick, use_search=_srch)
                st.rerun()
            # v2.23.3 — 지금 할 일 안내
            _adopted_now = st.session_state.get("_adopted_log") or []
            if _props:
                st.info(f"**지금 할 일 — 질문 {len(_props)}개가 남았습니다.**\n\n"
                        "1. 질문마다 안 1·2·3을 읽습니다. ⭐ 표시가 엔진 추천입니다.\n"
                        "2. 마음에 드는 안 아래의 **[안 N 채택]** 버튼을 누릅니다. 질문당 하나만 고릅니다.\n"
                        "3. 고를 안이 없으면 **[다시 제안]**(새 안 3개) 또는 **[이 항목 버리기]**를 누릅니다.\n\n"
                        "채택하면 그 질문은 목록에서 사라지고, 고른 안은 STEP 3 → 🧾 연속성 대장 · 연재 점검 → '작가 설정 잠금' 칸에 한 줄로 자동으로 들어갑니다. 직접 옮겨 적으실 필요가 없습니다.")
            elif _adopted_now:
                st.success(f"**채택 {len(_adopted_now)}개 완료.** 작가 설정 잠금에 들어갔습니다: "
                           + " / ".join(_adopted_now[-5:])
                           + "\n\n**다음 할 일:** 남은 질문이 있으면 위 칸을 비우고 다음 질문을 붙여 넣어 다시 받습니다. "
                             "없으면 아래 🪝 떡밥 스케줄로 넘어갑니다.")
            for _qi, (_it, _pv) in enumerate(list(_props.items()), 1):
                st.markdown(f"---\n**질문 {_qi}/{len(_props)} · {_it}**  ·  {_pv.get('at', '')}" + ("  ·  🔎 검색 사용" if _pv.get("searched") else ""))
                if _it in (st.session_state.get("resolved_items") or []):
                    st.warning("✅ 이 질문은 이미 안 하나를 채택했습니다. 또 채택하면 잠금에 한 줄이 더 들어갑니다. "
                               "필요 없으면 맨 아래 [이 항목 버리기]를 누르십시오.")
                _opts = _pv.get("options") or []
                for _j, _o in enumerate(_opts):
                    _rec = " ⭐ 엔진 추천" if _j == _pv.get("recommend", 0) else ""
                    st.markdown(f"**안 {_j + 1}. {_o.get('title', '')}**{_rec}\n\n{_o.get('scene', '')}\n\n"
                                f"- 맞는 이유: {_o.get('why_fits', '')}\n- 독자 쾌감: {_o.get('payoff', '')}\n"
                                f"- 약점: {_o.get('risks', '')}" + (f"\n- 새로 필요: {_o['needs_new']}" if _o.get("needs_new") else ""))
                    if st.button(f"안 {_j + 1} 채택 → 작가 설정 잠금", key=f"adopt_{abs(hash(_it)) % 10**8}_{_j}"):
                        _adopt_proposal(_it, _o)
                        st.rerun()
                if _pv.get("research_notes"):
                    st.caption("검색 참고: " + " / ".join(str(x) for x in _pv["research_notes"][:5]))
                if _pv.get("sources"):
                    st.caption("출처: " + " · ".join(f"[{x['title'][:40]}]({x['url']})" for x in _pv["sources"][:6]))
                _c1, _c2 = st.columns(2)
                if _c1.button("다시 제안", key=f"redo_{abs(hash(_it)) % 10**8}"):
                    _resolve_open_items([_it], use_search=_srch)
                    st.rerun()
                if _c2.button("이 항목 버리기", key=f"drop_{abs(hash(_it)) % 10**8}"):
                    _pp = dict(_props); _pp.pop(_it, None)
                    st.session_state.open_item_proposals = _pp
                    st.rerun()
        # ──── v2.23.7: 🔤 낱말 일괄 바꾸기 ────
        with st.expander("🔤 낱말 일괄 바꾸기 — 대회 이름·인물 이름 등을 설계·원고 전체에서", expanded=False):
            st.caption("컨셉 카드·Core Arc·떡밥 맵·캐릭터 바이블·회차 플롯·작가 설정 잠금·세계관 사전·떡밥 스케줄에서 바꿉니다. "
                       "원고 본문까지 바꾸려면 아래 칸을 켭니다(바꾸기 전 원고는 되돌릴 수 없으니 백업 JSON을 먼저 받으세요).")
            _rc1, _rc2 = st.columns(2)
            _r_old = _rc1.text_input("바꿀 낱말", key="gr_old", placeholder="천하무림뽐내기대회")
            _r_new = _rc2.text_input("새 낱말", key="gr_new", placeholder="천하무림대전")
            _r_txt = st.checkbox("원고 본문·회차 요약·연속성 대장도 바꾼다", key="gr_text")
            if _r_old and _r_new and _r_old != _r_new:
                _cnt = _global_replace(_r_old, _r_new, include_text=_r_txt, dry=True)
                st.caption("찾은 곳: " + (", ".join(f"{k} {v}" for k, v in _cnt.items()) if _cnt else "없음"))
                if st.button(f"🔤 '{_r_old}' → '{_r_new}' 바꾸기", key="gr_go", disabled=not _cnt):
                    _done = _global_replace(_r_old, _r_new, include_text=_r_txt)
                    st.session_state["_gr_msg"] = f"✅ {sum(_done.values())}곳을 바꿨습니다: " + ", ".join(f"{k} {v}" for k, v in _done.items())
                    st.rerun()
            if st.session_state.get("_gr_msg"):
                st.success(st.session_state["_gr_msg"])
        # ──── v2.23.0: 🪝 떡밥 스케줄 ────
        _hs_now = normalize_hook_schedule(st.session_state.get("hook_schedule") or [])
        _core_n = len(st.session_state.core_arc or []) or 50
        with st.expander(f"🪝 떡밥 스케줄 — 1화 몰빵 · N화마다 회수 · {len(_hs_now)}개", expanded=False):
            st.caption("1화에 떡밥을 몰아 던지고, 정한 단위(5화·10화)마다 회수나 중간 공개를 하나 이상 둡니다. "
                       "이 표가 Core Arc 설계·구간 재설계·회차 집필·기준표 H3에 모두 들어갑니다. "
                       "중간 공개는 '13:규칙 공개; 30:일부 정체'처럼 적습니다.")
            _hb = st.radio("회수 단위", [5, 10], horizontal=True, key="hook_block",
                           format_func=lambda x: f"{x}화마다")
            if st.button("🪄 엔진 초안 만들기 (작품 설정·Core Arc에서 떡밥을 뽑아 배분)", key="hook_draft",
                         disabled=bool(_hs_now) and not st.session_state.get("hook_draft_over")):
                with st.spinner("떡밥 스케줄 초안을 만드는 중..."):
                    _n = _draft_hook_schedule(_core_n, _hb)
                st.success(f"떡밥 {_n}개 초안을 만들었습니다. 표에서 고쳐 주세요.") if _n else st.error("초안을 읽지 못했습니다.")
                st.rerun()
            if _hs_now:
                st.checkbox("이미 있는 표를 엔진 초안으로 덮어쓰기 허용", key="hook_draft_over")
            # v2.23.1 — 붙여넣기로 불러오기: 한 줄에 하나 'id | 질문 | 설치 | 중간 공개 | 회수 | 회수 방식'
            with st.popover("📋 표 붙여넣기로 불러오기"):
                st.caption("한 줄에 하나: `id | 질문 | 설치 | 중간 공개 | 회수 | 회수 방식` — 중간 공개는 '5:내용; 17:내용'. "
                           "불러오면 지금 표를 바꿉니다.")
                _paste = st.text_area("붙여 넣기", key="hook_paste", height=160, label_visibility="collapsed")
                if st.button("불러오기", key="hook_paste_go", disabled=not (_paste or "").strip()):
                    _rows_p = []
                    for _ln in (_paste or "").splitlines():
                        _c = [x.strip() for x in _ln.split("|")]
                        if len(_c) >= 5 and _c[1]:
                            _rows_p.append({"id": _c[0], "question": _c[1], "plant": _c[2], "reveals_text": _c[3],
                                            "pay": _c[4], "how": _c[5] if len(_c) > 5 else ""})
                    _norm = normalize_hook_schedule(_rows_p)
                    if _norm:
                        st.session_state.hook_schedule = _norm
                        autosave_project("떡밥 스케줄 붙여넣기")
                        st.rerun()
                    else:
                        st.error("읽을 수 있는 줄이 없습니다. '|'로 6칸을 나눠 주세요.")
            _rows = [{"id": h["id"], "질문": h["question"], "설치": h["plant"],
                      "중간 공개": "; ".join(f"{r['ep']}:{r['what']}" for r in h["reveals"]),
                      "회수": h["pay"], "회수 방식": h["how"]} for h in _hs_now] or \
                    [{"id": "H1", "질문": "", "설치": 1, "중간 공개": "", "회수": 0, "회수 방식": ""}]
            _ed = st.data_editor(_rows, num_rows="dynamic", width="stretch", key=f"hook_editor_{len(_hs_now)}",
                                 column_config={"설치": st.column_config.NumberColumn(min_value=1, step=1),
                                                "회수": st.column_config.NumberColumn(min_value=0, step=1)})
            if st.button("💾 떡밥 스케줄 저장", key="hook_save"):
                st.session_state.hook_schedule = normalize_hook_schedule(
                    [{"id": r.get("id"), "question": r.get("질문"), "plant": r.get("설치"),
                      "reveals_text": r.get("중간 공개"), "pay": r.get("회수"), "how": r.get("회수 방식")}
                     for r in (_ed if isinstance(_ed, list) else _ed.to_dict("records"))])
                autosave_project("떡밥 스케줄 저장")
                st.rerun()
            if _hs_now:
                _iss = hook_schedule_check(_hs_now, _core_n, _hb)
                if _iss:
                    st.warning("점검: " + " · ".join(_iss[:10]))
                else:
                    st.success(f"점검 통과 — 1화 떡밥 {len([h for h in _hs_now if h['plant'] == 1])}개, "
                               f"모든 {_hb}화 구간에 회수·공개가 있습니다.")
                _tl = []
                for _a in range(1, _core_n + 1, _hb):
                    _b = min(_a + _hb - 1, _core_n)
                    _ev = [f"{e}화 {h['id']}{'(회수)' if e == h['pay'] else '(공개)'}"
                           for h in _hs_now for e in sorted({h["pay"], *[r["ep"] for r in h["reveals"]]}) if e and _a <= e <= _b]
                    _tl.append({"구간": f"EP{_a}~{_b}", "회수·공개": " · ".join(_ev) or "—"})
                st.dataframe(_tl, hide_index=True, width="stretch")

        _uns_all = find_unsourced_characters(
            st.session_state.character_bible, st.session_state.concept_card,
            (st.session_state.brief_text or "") + "\n" + (st.session_state.author_direction or ""),
        )
        if _uns_all:
            st.warning(
                "⚠️ 기획서·작가 방향에 없는 인물: "
                + ", ".join(f"{u['name']}({u['where']} · {u['role']})" for u in _uns_all)
                + " — 엔진이 빈 칸을 채우려고 지어낸 인물일 수 있습니다."
            )

        world_tab, build_tab1, build_tab2, build_tab3, build_tab4, build_tab5 = st.tabs([
            "⓪ 세계관 바이블 (권장)",
            "① Core Arc (50화 · 필수)",
            "Extension Arc (선택)",
            "② Plant & Payoff Map",
            "③ Character Bible",
            "⚔️ 무공 대전 (선택)",
        ])

        # ──── ⓪ 세계관 바이블 · 세계 유형 · 판타지 수위 (v2.9.0) ────
        with world_tab:
            st.markdown('<div class="sub-tab-header">세계관 바이블 · 세계 유형 · 판타지 수위</div>', unsafe_allow_html=True)
            _cc = st.session_state.concept_card
            st.caption(
                "세계 유형과 판타지 수위는 Core Arc · 회차 플롯 · 본문 집필 · 장르 밀도 검수 "
                "기준을 함께 바꿉니다. Core Arc를 만들기 전에 확정하는 것을 권장합니다."
            )

            _wt_keys = list(WORLD_TYPES.keys())
            _cur_wt = resolve_world_type(_cc)
            _sel_wt = st.selectbox(
                "세계 유형",
                _wt_keys,
                index=_wt_keys.index(_cur_wt),
                format_func=lambda k: f"{WORLD_TYPES[k]['label']} — {WORLD_TYPES[k]['description']}",
                key="wb_world_type",
            )
            if not _cc.get("world_type"):
                st.caption(
                    f"아직 저장된 세계 유형이 없어 공식({_cc.get('formula_key', '미정')}) "
                    f"기본값으로 해석 중입니다. 아래에서 저장하면 확정됩니다."
                )
            if _cc.get("world_type") and _sel_wt != _cc.get("world_type") and st.session_state.core_arc:
                st.warning("Core Arc가 이미 있습니다. 세계 유형을 바꾸면 Core Arc 재생성을 권장합니다.")

            _allowed = WORLD_TYPES[_sel_wt]["allowed_fantasy_levels"]
            _cur_lv = resolve_fantasy_level(dict(_cc, world_type=_sel_wt), 0)
            if _cur_lv not in _allowed:
                _cur_lv = WORLD_TYPES[_sel_wt]["default_fantasy_level"]
            _lv = st.radio(
                "판타지 수위 (기본)",
                _allowed,
                index=_allowed.index(_cur_lv),
                format_func=lambda v: FANTASY_LEVELS[v]["label"],
                horizontal=True,
                key=f"wb_level_{_sel_wt}",
            )
            st.caption(f"허용: {FANTASY_LEVELS[_lv]['allowed']}")

            _has_peak = (_cc.get("fantasy_peak_level") not in (None, "")
                         and bool(_cc.get("fantasy_peak_from_ep")))
            _higher = [v for v in _allowed if v > _lv]
            _peak_lv, _peak_from = None, None
            if _higher:
                _use_peak = st.checkbox(
                    "클라이맥스 구간 수위를 따로 둔다 (예: 후반부만 초월 허용)",
                    value=_has_peak, key=f"wb_use_peak_{_sel_wt}",
                )
                if _use_peak:
                    _pc1, _pc2 = st.columns(2)
                    with _pc1:
                        _pv = _cc.get("fantasy_peak_level")
                        _peak_lv = st.selectbox(
                            "클라이맥스 수위", _higher,
                            index=_higher.index(_pv) if _pv in _higher else len(_higher) - 1,
                            format_func=lambda v: FANTASY_LEVELS[v]["label"],
                            key=f"wb_peak_lv_{_sel_wt}",
                        )
                    with _pc2:
                        _peak_from = st.number_input(
                            "클라이맥스 시작 회차", 1, 300,
                            int(_cc.get("fantasy_peak_from_ep") or 40),
                            key=f"wb_peak_from_{_sel_wt}",
                        )
            else:
                st.caption("이 세계 유형의 최고 수위입니다. 클라이맥스 구간 설정이 필요 없습니다.")

            st.markdown("---")
            _bible = dict(_cc.get("world_bible") or {})
            _fields = WORLD_TYPES[_sel_wt]["bible_fields"]
            for _k, _lb, _g in _fields:
                _wkey = f"wb_f_{_sel_wt}_{_k}"
                if _wkey not in st.session_state:
                    st.session_state[_wkey] = str(_bible.get(_k) or "")

            if st.button(
                "📄 기획서에서 빈 칸 초안 채우기 (Sonnet · 빈 칸만)",
                width="stretch",
                disabled=not st.session_state.brief_text,
                key="wb_draft_btn",
            ):
                with st.spinner("기획서에서 세계관 항목 추출 중..."):
                    _raw = call_claude(
                        build_world_bible_prompt(st.session_state.brief_text, _cc, _sel_wt),
                        max_tokens=MAX_TOKENS_STRUCTURE,
                    )
                    _parsed = safe_json(_raw)
                    if isinstance(_parsed, dict) and isinstance(_parsed.get("fields"), dict):
                        _added = []
                        for _k, _lb, _g in _fields:
                            _v = _parsed["fields"].get(_k)
                            _wkey = f"wb_f_{_sel_wt}_{_k}"
                            if isinstance(_v, str) and _v.strip() and not st.session_state.get(_wkey, "").strip():
                                st.session_state[_wkey] = _v.strip()
                                _added.append(_lb)
                        st.success(
                            f"초안 {len(_added)}개 항목을 채웠습니다. 내용을 확인한 뒤 "
                            f"아래 '세계관 바이블 저장'을 눌러야 반영됩니다."
                        )
                        st.rerun()
                    else:
                        st.error("초안 생성 실패 — 응답을 JSON으로 해석하지 못했습니다. 다시 시도해 주세요.")
            if not st.session_state.brief_text:
                st.caption("기획서가 업로드되지 않아 자동 초안은 쓸 수 없습니다. 직접 입력해 주세요.")

            _filled_now = sum(1 for _k, _lb, _g in _fields
                              if st.session_state.get(f"wb_f_{_sel_wt}_{_k}", "").strip())
            st.markdown(f"**바이블 필드 {_filled_now}/{len(_fields)} 입력됨** · 빈 칸은 집필 시 '미정 — 새로 정하지 말 것'으로 전달됩니다.")
            for _k, _lb, _g in _fields:
                st.text_area(
                    _lb,
                    key=f"wb_f_{_sel_wt}_{_k}",
                    height=90,
                    placeholder=_g,
                    help=_g,
                )

            if st.button("💾 세계관 바이블 저장", type="primary", width="stretch", key="wb_save_btn"):
                _new = {_k: st.session_state.get(f"wb_f_{_sel_wt}_{_k}", "").strip() for _k, _lb, _g in _fields}
                _merged = dict(_cc.get("world_bible") or {})
                _merged.update(_new)   # 다른 세계 유형에서 입력한 필드는 보존
                _cc["world_bible"] = _merged
                _cc["world_type"] = _sel_wt
                _cc["fantasy_level"] = int(_lv)
                if _peak_lv is not None and _peak_from:
                    _cc["fantasy_peak_level"] = int(_peak_lv)
                    _cc["fantasy_peak_from_ep"] = int(_peak_from)
                else:
                    _cc.pop("fantasy_peak_level", None)
                    _cc.pop("fantasy_peak_from_ep", None)
                # 경지 체계는 기존 세계관·무공 대전 칸이 비어 있을 때만 옮겨 적는다
                _ls = _new.get("level_system", "")
                if _ls:
                    _ws = _cc.get("world_setting")
                    if isinstance(_ws, dict) and not str(_ws.get("martial_level_system") or "").strip():
                        _ws["martial_level_system"] = _ls
                    _mb = st.session_state.martial_bible
                    if isinstance(_mb, dict) and not str(_mb.get("martial_level_system") or "").strip():
                        _mb["martial_level_system"] = _ls
                st.session_state.concept_card = _cc
                st.success(
                    f"✅ 저장 완료 — {WORLD_TYPES[_sel_wt]['label']} · 수위 {_lv} · "
                    f"바이블 {sum(1 for v in _new.values() if v)}/{len(_fields)}"
                )

            # ──── v2.10.0: 서사 장치 3종 ────
            st.markdown("---")
            st.markdown("##### 📐 서사 장치 — 사사 대장 · 그릇 각성 · 레퍼런스 차별")
            st.caption(
                "여러 스승에게 배우는 주인공, 원래 지닌 힘이 한 겹씩 드러나는 구조, 닮은 작품과의 "
                "거리를 관리합니다. 표에 적은 내용이 Core Arc·플롯·본문 프롬프트에 들어가고, "
                "STEP 3에서 예정보다 이른 사용·노출을 검사합니다. 비워 두면 해당 지시와 검사가 꺼집니다."
            )
            import pandas as _pd
            _dv = st.session_state.get("dev_ver", 0)
            _dev_edit = {}
            for _dk, _spec in NARRATIVE_DEVICE_FIELDS.items():
                _cols = [c for c, _l in _spec["columns"]]
                _rows = []
                for _r in (_cc.get(_dk) or []):
                    if isinstance(_r, dict):
                        _rows.append({
                            c: (", ".join(str(x) for x in _r.get(c)) if isinstance(_r.get(c), list)
                                else str(_r.get(c) or ""))
                            for c in _cols
                        })
                st.markdown(f"**{_spec['label']}**")
                _dev_edit[_dk] = st.data_editor(
                    _pd.DataFrame(_rows, columns=_cols),
                    num_rows="dynamic",
                    width="stretch",
                    key=f"dev_{_dk}_{_dv}",
                    column_config={c: st.column_config.TextColumn(lb) for c, lb in _spec["columns"]},
                )

            _dc1, _dc2 = st.columns(2)
            with _dc1:
                if st.button("📄 기획서·작가 메모에서 초안 (빈 표만)", width="stretch",
                             key="dev_draft_btn",
                             disabled=not (st.session_state.brief_text or st.session_state.author_direction)):
                    with st.spinner("서사 장치 초안 추출 중..."):
                        _p = safe_json(call_claude(
                            build_narrative_devices_prompt(
                                st.session_state.brief_text, _cc,
                                _effective_direction(),
                                build_canon_excerpt(_canon_episodes()),
                            ),
                            max_tokens=MAX_TOKENS_STRUCTURE,
                        ))
                        if isinstance(_p, dict):
                            _n_added = 0
                            for _dk in NARRATIVE_DEVICE_FIELDS:
                                _rows = [r for r in (_p.get(_dk) or []) if isinstance(r, dict)
                                         and any(str(v or "").strip() for v in r.values())]
                                if _rows and not _cc.get(_dk):
                                    _cc[_dk] = _rows
                                    _n_added += 1
                            st.session_state.concept_card = _cc
                            st.session_state["dev_pending"] = [x for x in (_p.get("pending") or []) if isinstance(x, str)]
                            st.session_state.dev_ver = _dv + 1
                            st.success(f"초안으로 빈 표 {_n_added}개를 채웠습니다. 이미 입력된 표는 덮어쓰지 않습니다.")
                            st.rerun()
                        else:
                            st.error("초안 생성 실패 — 응답을 JSON으로 해석하지 못했습니다.")
            with _dc2:
                if st.button("💾 서사 장치 저장", type="primary", width="stretch", key="dev_save_btn"):
                    for _dk, _df in _dev_edit.items():
                        _recs = []
                        for _r in _df.fillna("").to_dict("records"):
                            _r = {k: str(v).strip() for k, v in _r.items()}
                            if not any(_r.values()):
                                continue
                            if "keywords" in _r:
                                _r["keywords"] = [k.strip() for k in _r["keywords"].replace("，", ",").split(",") if k.strip()]
                            _recs.append(_r)
                        _cc[_dk] = _recs
                    st.session_state.concept_card = _cc
                    st.session_state.dev_ver = _dv + 1
                    st.success("✅ 서사 장치 저장 완료")
                    st.rerun()
            if st.session_state.get("dev_pending"):
                with st.expander(f"서사 장치 — 작가 결정이 필요한 항목 {len(st.session_state['dev_pending'])}개", expanded=False):
                    st.markdown("\n".join(f"- {x}" for x in st.session_state["dev_pending"]))

            with st.expander("집필 프롬프트에 전달되는 세계관·수위·서사 장치 블록 미리보기", expanded=False):
                st.markdown(build_world_bible_block(_cc))
                st.markdown(build_fantasy_level_block(_cc, 1))
                st.markdown(build_narrative_device_block(_cc, 0) or "(서사 장치 없음)")

        # ──── Core Arc ────
        with build_tab1:
            st.markdown('<div class="sub-tab-header">Core Arc · 50화 비트 설계</div>', unsafe_allow_html=True)

            core_eps = st.number_input("Core Arc 회차 수", 30, 100, 50, 5)

            col_s1, col_s2 = st.columns(2)
            with col_s1:
                st.session_state.style_dna = st.text_area(
                    "작가 스타일 DNA (선택)",
                    value=st.session_state.style_dna,
                    height=80,
                    placeholder="예: 지문 건조, 대사 간결, 한자 병기 최소...",
                )
            with col_s2:
                st.session_state.style_strength = st.select_slider(
                    "스타일 반영 강도",
                    options=["약", "중", "강"],
                    value=st.session_state.style_strength,
                )

            # ──── v2.12.3: Core Arc도 뼈대 → 10화씩 분할 생성 ────
            st.caption(
                f"EP1~EP{core_eps}을 {ARC_CHUNK_SIZE}화씩 나눠 만듭니다 (Opus). 구간이 끝날 때마다 "
                "저장되므로 중간에 끊겨도 '이어서 생성'으로 계속할 수 있습니다."
            )
            _core_done = len([x for x in (st.session_state.core_arc or []) if isinstance(x, dict)])

            def _core_generate(from_scratch):
                _cc = st.session_state.concept_card
                # v2.26.1 — 작가 설정 잠금을 설계에 최우선으로 넣는다. '구성부터 다시'면 예전 원고는 참고하지 않는다.
                _locks = (st.session_state.get("canon_locks") or "").strip()
                _pn = (st.session_state.producer_note or "")
                if _locks:
                    _pn = (_pn + "\n\n[작가 확정 사항 — 최우선. 기획서·예전 원고와 다르면 이쪽을 따른다]\n" + _locks).strip()
                _fresh = bool(st.session_state.get("core_fresh", True))
                _common = dict(
                    core_eps=core_eps,
                    producer_note=_pn,
                    storyline_acts=st.session_state.storyline_acts,
                    martial_bible=st.session_state.martial_bible,
                    canon_excerpt="" if _fresh else build_canon_excerpt(_canon_episodes()),  # v2.10.0
                    hook_text=hook_schedule_text(st.session_state.get("hook_schedule") or []),  # v2.23.0
                )
                _n = generate_arc_chunked(
                    "core_arc", "core_outline", 1, core_eps,
                    lambda: build_core_arc_outline_prompt(_cc, **_common),
                    lambda a, b, o, p: build_core_arc_prompt(
                        _cc, style_dna=st.session_state.style_dna,
                        style_strength=st.session_state.style_strength,
                        mode="chunk", outline_text=o, prev_eps_text=p,
                        ep_start=a, ep_end=b, **_common),
                    from_scratch, label="Core Arc",
                )
                if _n:
                    _stamp("core_arc")  # v2.10.0 기획서 버전 기록

            st.checkbox("구성부터 다시 — 예전 원고를 참고하지 않고, 작가 설정 잠금과 떡밥 스케줄만 따라 설계한다",
                        value=True, key="core_fresh")
            with st.expander("이 설계가 따를 작가 설정 잠금 보기", expanded=False):
                st.text((st.session_state.get("canon_locks") or "(없음)"))
            _cb1, _cb2 = st.columns(2)
            with _cb1:
                if st.button("🎬 Core Arc 새로 생성", width="stretch", key="core_new"):
                    _core_generate(from_scratch=True)
            with _cb2:
                _core_resume = 0 < _core_done < core_eps
                if st.button(
                    f"▶ 이어서 생성 (EP{_core_done + 1}부터)" if _core_resume else "▶ 이어서 생성",
                    width="stretch", key="core_resume", disabled=not _core_resume,
                ):
                    _core_generate(from_scratch=False)

            # ──── v2.16.0: 🔁 구간 재설계 ────
            if st.session_state.core_arc:
                with st.expander("🔁 구간 재설계 — 일부 회차만 리뷰·메모를 반영해 다시 짜기", expanded=False):
                    st.caption(
                        "지정한 구간만 다시 설계합니다. 구간 앞 회차의 클리프행어를 이어받고, 구간 다음 회차로 "
                        "자연스럽게 이어지게 짭니다. 재설계한 회차의 기존 회차 플롯은 지워지고(본문은 남음), "
                        "이전 Core Arc는 버전으로 남습니다. 본문을 새 설계로 다시 쓰려면 ⚡ 몰아쓰기에서 "
                        "'이미 본문이 있는 회차는 건너뛴다'를 끄고 돌리세요 (기존 본문은 버전으로 남습니다)."
                    )
                    _rc1, _rc2 = st.columns(2)
                    with _rc1:
                        _rv_s = st.number_input("시작 회차", min_value=1, max_value=len(st.session_state.core_arc),
                                                key="rev_start", **({} if "rev_start" in st.session_state else {"value": min(2, len(st.session_state.core_arc))}))
                    with _rc2:
                        _rv_e = st.number_input("끝 회차", min_value=int(_rv_s), max_value=len(st.session_state.core_arc),
                                                key="rev_end", **({} if "rev_end" in st.session_state else {"value": min(15, len(st.session_state.core_arc))}))
                    _rv_notes = st.text_area("반영할 리뷰·작가 메모 (붙여 넣기)", key="rev_notes", height=180,
                                             placeholder="예) EP2·3 시연을 하나로 합친다. EP5 다연 재등장 삭제. EP7·8 백동수 장면 하나로. "
                                                         "이름 쓰기는 한 번. EP12 관통의 후속을 EP13에. 선발대회 1차전을 당겨 온다…")
                    _rv_locks = st.text_area("반드시 유지할 비트 (순서·내용 고정)", key="rev_locks", height=110,
                                             placeholder="예) 결핍 사다리 순서: EP6 막기는 되는데 치기가 안 됨 → EP7 받아도 아무것도 안 됨 → … "
                                                         "/ EP1 전체 / EP6 허수아비 시퀀스")
                    _rvact = st.session_state.get("rev_active")
                    if st.button(f"🔁 EP{int(_rv_s)}~EP{int(_rv_e)} 재설계", type="primary", width="stretch",
                                 key="rev_go", disabled=bool(_rvact)):
                        _vers = list(st.session_state.get("core_arc_versions") or [])
                        _vers.append({"at": datetime.now().strftime("%m-%d %H:%M"),
                                      "reason": f"EP{int(_rv_s)}~{int(_rv_e)} 재설계 전",
                                      "arc": json.loads(json.dumps(st.session_state.core_arc, ensure_ascii=False))})
                        st.session_state.core_arc_versions = _vers[-5:]
                        st.session_state.rev_active = {"start": int(_rv_s), "end": int(_rv_e), "next": int(_rv_s),
                                                       "notes": _rv_notes, "locks": _rv_locks}
                        _rvact = st.session_state.rev_active
                    if _rvact:
                        _arc = st.session_state.core_arc
                        _byep = {int(x.get("ep")): x for x in _arc if isinstance(x, dict) and str(x.get("ep", "")).isdigit()}
                        _old_rng = "\n".join(
                            f"EP{e} {_byep[e].get('title', '')} — {_byep[e].get('main_scene', '')} / 훅: {_byep[e].get('cliffhanger', '')}"
                            for e in range(_rvact["start"], _rvact["end"] + 1) if e in _byep)
                        _next_txt = "\n".join(
                            f"EP{e} {_byep[e].get('title', '')} — {_byep[e].get('main_scene', '')}"
                            for e in range(_rvact["end"] + 1, _rvact["end"] + 3) if e in _byep)
                        _outline = "\n".join(f"EP{x.get('ep')} {x.get('title', '')} — {x.get('main_scene', '')[:80]}"
                                              for x in _arc if isinstance(x, dict))
                        _cc = st.session_state.concept_card
                        _rv_prog = st.progress(0.0, text="구간 재설계 중")
                        _total = _rvact["end"] - _rvact["start"] + 1
                        while _rvact["next"] <= _rvact["end"]:
                            _a = _rvact["next"]
                            _b = min(_a + ARC_CHUNK_SIZE - 1, _rvact["end"])
                            _rv_prog.progress((_a - _rvact["start"]) / _total, text=f"EP{_a}~EP{_b} 재설계 중")
                            _prev = [_byep[e] for e in range(max(1, _a - 5), _a) if e in _byep]
                            _blk = build_arc_revision_block(_rvact["start"], _rvact["end"], _rvact["notes"],
                                                            _rvact["locks"], _next_txt, _old_rng)
                            _p = safe_json(call_claude_opus(
                                build_core_arc_prompt(
                                    _cc, core_eps=len(_arc), producer_note=st.session_state.producer_note,
                                    style_dna=st.session_state.style_dna,
                                    style_strength=st.session_state.style_strength,
                                    storyline_acts=st.session_state.storyline_acts,
                                    martial_bible=st.session_state.martial_bible,
                                    canon_excerpt=build_canon_excerpt(_canon_episodes()),
                                    mode="chunk", outline_text=_outline,
                                    prev_eps_text=json.dumps(_prev, ensure_ascii=False),
                                    ep_start=_a, ep_end=_b, revision_block=_blk,
                                    hook_text=hook_schedule_text(st.session_state.get("hook_schedule") or []),
                                ),
                                max_tokens=MAX_TOKENS_ARC,
                            ))
                            _got = {int(x["ep"]): x for x in (_p if isinstance(_p, list) else [])
                                    if isinstance(x, dict) and str(x.get("ep", "")).isdigit() and _a <= int(x["ep"]) <= _b}
                            if len(_got) < (_b - _a + 1):
                                st.error(f"EP{_a}~EP{_b} 재설계 응답이 불완전합니다 ({len(_got)}/{_b - _a + 1}화). "
                                         "이전 Core Arc는 버전으로 남아 있습니다. 다시 누르면 이 구간부터 이어 갑니다.")
                                st.session_state.rev_active = None
                                st.stop()
                            for e, x in _got.items():
                                _byep[e] = x
                                st.session_state.episode_plots.pop(e, None)   # 새 설계로 플롯을 다시 짜게
                            st.session_state.core_arc = [_byep[e] for e in sorted(_byep)]
                            _rvact["next"] = _b + 1
                            st.session_state.rev_active = _rvact
                            autosave_project(f"Core Arc EP{_a}~{_b} 재설계")
                        st.session_state.rev_active = None
                        _stamp("core_arc")
                        st.success(f"✅ EP{_rvact['start']}~EP{_rvact['end']} 재설계 완료")
                    _cav = st.session_state.get("core_arc_versions") or []
                    if _cav:
                        _cvi = st.selectbox("이전 Core Arc 버전", list(range(len(_cav)))[::-1],
                                            format_func=lambda i: f"{_cav[i]['at']} · {_cav[i]['reason']}",
                                            key="arc_ver_pick")
                        if st.button("↩ 이 Core Arc 버전으로 되돌리기", key="arc_ver_back"):
                            st.session_state.core_arc = _cav[_cvi]["arc"]
                            st.success("✅ Core Arc를 되돌렸습니다 (회차 플롯은 필요하면 다시 생성하세요).")
                            st.rerun()

            if st.session_state.core_arc:
                st.markdown(f"**총 {len(st.session_state.core_arc)}화 설계 완료**")
                for ep_data in st.session_state.core_arc:
                    with st.expander(
                        f"EP {ep_data.get('ep', '?')} · {ep_data.get('title', '')}",
                        expanded=False,
                    ):
                        st.markdown(f"**비트:** {ep_data.get('beat_label', '')}")
                        st.markdown(f"**메인 씬:** {ep_data.get('main_scene', '')}")
                        st.markdown(f"**주인공 진행:** {ep_data.get('protagonist_beat', '')}")
                        st.markdown(f"**클리프행어:** {ep_data.get('cliffhanger', '')}")
                        plants = ep_data.get("plant_seeds", [])
                        if plants:
                            st.markdown(f"**떡밥 배치:** {', '.join(plants)}")
                        payoffs = ep_data.get("payoff_recall", [])
                        if payoffs:
                            st.markdown(f"**떡밥 회수:** {', '.join(payoffs)}")

        # ──── Extension Arc ────
        with build_tab2:
            st.markdown('<div class="sub-tab-header">Extension Arc · 확장 시즌</div>', unsafe_allow_html=True)

            if not st.session_state.core_arc:
                st.info("Core Arc 생성 후 이용 가능합니다.")
            else:
                st.session_state.extension_mode = st.radio(
                    "확장 모드",
                    ["bridge", "jump"],
                    format_func=lambda x: "Bridge (Core 직결 후속)" if x == "bridge" else "Jump (시간 점프)",
                    horizontal=True,
                )
                st.session_state.extension_eps = st.number_input(
                    "Extension 회차 수", 30, 100, st.session_state.extension_eps, 5,
                )

                # ──── v2.12.3: 뼈대 → 10화씩 분할 생성 · 구간마다 저장 · 이어서 생성 ────
                _ext_start = len(st.session_state.core_arc) + 1
                _ext_total = int(st.session_state.extension_eps)
                _ext_end = _ext_start + _ext_total - 1
                _ext_have = [e for e in (st.session_state.extension_arc or []) if isinstance(e, dict)]
                _ext_done = len(_ext_have)
                st.caption(
                    f"EP{_ext_start}~EP{_ext_end}을 {EXTENSION_CHUNK_SIZE}화씩 나눠 만듭니다. "
                    "구간이 끝날 때마다 저장되므로 중간에 끊겨도 '이어서 생성'으로 계속할 수 있습니다."
                )

                def _ext_generate(from_scratch):
                    core_arc_text = json.dumps(st.session_state.core_arc, ensure_ascii=False)
                    _cc = st.session_state.concept_card
                    _mode = st.session_state.extension_mode
                    _pn = st.session_state.producer_note
                    generate_arc_chunked(
                        "extension_arc", "extension_outline", _ext_start, _ext_total,
                        lambda: build_extension_outline_prompt(
                            _cc, core_arc_text, _mode, _ext_total, _ext_start, _pn),
                        lambda a, b, o, p: build_extension_arc_prompt(
                            _cc, core_arc_text, extension_mode=_mode, extension_eps=_ext_total,
                            producer_note=_pn, outline_text=o, prev_eps_text=p,
                            ep_start=a, ep_end=b),
                        from_scratch, label="Extension",
                    )

                _eb1, _eb2 = st.columns(2)
                with _eb1:
                    if st.button("🌿 Extension Arc 새로 생성", width="stretch", key="ext_new"):
                        _ext_generate(from_scratch=True)
                with _eb2:
                    _can_resume = 0 < _ext_done < _ext_total
                    if st.button(
                        f"▶ 이어서 생성 (EP{_ext_start + _ext_done}부터)" if _can_resume else "▶ 이어서 생성",
                        width="stretch", key="ext_resume", disabled=not _can_resume,
                    ):
                        _ext_generate(from_scratch=False)

                if st.session_state.extension_arc:
                    st.markdown(f"**Extension {len(st.session_state.extension_arc)}화 생성됨**")
                    with st.expander("전체 보기"):
                        st.json(st.session_state.extension_arc)

        # ──── Plant & Payoff Map ────
        with build_tab3:
            st.markdown('<div class="sub-tab-header">Plant & Payoff Map · 떡밥 설계</div>', unsafe_allow_html=True)

            if not st.session_state.core_arc:
                st.info("Core Arc 생성 후 이용 가능합니다.")
            else:
                arc_choice = st.radio(
                    "대상 Arc",
                    ["Core Arc", "Extension Arc"],
                    horizontal=True,
                    disabled=not st.session_state.extension_arc,
                )

                if st.button("🌱 떡밥 맵 생성", width="stretch"):
                    target_arc = st.session_state.core_arc if arc_choice == "Core Arc" else st.session_state.extension_arc
                    arc_type = "core" if arc_choice == "Core Arc" else "extension"
                    arc_text = json.dumps(target_arc, ensure_ascii=False)
                    chars = json.dumps(
                        st.session_state.character_bible or st.session_state.concept_card,
                        ensure_ascii=False,
                    )

                    with st.spinner("떡밥 맵 작성 중..."):
                        raw = call_claude(
                            build_plant_payoff_prompt(arc_text, chars, arc_type),
                            max_tokens=MAX_TOKENS_STRUCTURE,
                        )
                        parsed = safe_json(raw)
                        if parsed:
                            if arc_type == "core":
                                st.session_state.plant_map_core = parsed
                                _stamp("plant_map_core")  # v2.10.0 기획서 버전 기록
                            else:
                                st.session_state.plant_map_extension = parsed
                            st.success("✅ 떡밥 맵 생성 완료")
                        else:
                            st.error("❌ 생성 실패")

                current_map = (
                    st.session_state.plant_map_core if arc_choice == "Core Arc"
                    else st.session_state.plant_map_extension
                )
                if current_map:
                    plants = current_map.get("plants", [])
                    payoffs = current_map.get("payoffs", [])
                    orphans = current_map.get("orphan_plants", [])

                    col_p1, col_p2 = st.columns(2)
                    with col_p1:
                        st.markdown(f"**떡밥 {len(plants)}개**")
                        for p in plants[:10]:
                            st.markdown(f"  • [EP{p.get('ep')}] {p.get('description', '')[:50]}")
                    with col_p2:
                        st.markdown(f"**회수 {len(payoffs)}개**")
                        for y in payoffs[:10]:
                            st.markdown(f"  • [EP{y.get('ep')}] {y.get('description', '')[:50]}")

                    if orphans:
                        st.warning(f"⚠️ 회수 안 된 떡밥: {', '.join(orphans)}")

        # ──── Character Bible ────
        with build_tab4:
            st.markdown('<div class="sub-tab-header">Character Bible · 캐릭터 상세</div>', unsafe_allow_html=True)

            if st.button("👥 캐릭터 바이블 생성", width="stretch"):
                with st.spinner("캐릭터 바이블 작성 중..."):
                    # 자동 직업 블록 주입
                    profession_blocks = auto_inject_profession_blocks(st.session_state.concept_card)

                    raw = call_claude_opus(
                        build_character_bible_prompt(
                            json.dumps(st.session_state.concept_card, ensure_ascii=False),
                            profession_blocks=profession_blocks,
                        ),
                        max_tokens=MAX_TOKENS_ARC,
                    )
                    parsed = safe_json(raw)
                    if parsed:
                        st.session_state.character_bible = parsed
                        _stamp("character_bible")  # v2.10.0 기획서 버전 기록
                        st.success("✅ 캐릭터 바이블 생성 완료")
                        _uns = find_unsourced_characters(
                            parsed, st.session_state.concept_card,
                            (st.session_state.brief_text or "") + "\n" + (st.session_state.author_direction or ""),
                        )
                        if _uns:
                            st.warning(
                                "⚠️ 기획서·작가 방향에 없는 인물이 바이블에 들어갔습니다: "
                                + ", ".join(f"{u['name']}({u['role']})" for u in _uns)
                                + " — 엔진이 지어낸 인물일 수 있습니다. 확인 후 삭제하거나 작가 방향 메모에 추가해 주세요."
                            )
                    else:
                        st.error("❌ 생성 실패")

            if st.session_state.character_bible:
                cb = st.session_state.character_bible
                for role_key, role_data in cb.items():
                    if not role_data:
                        continue
                    if isinstance(role_data, list):
                        for i, c in enumerate(role_data):
                            with st.expander(f"{role_key} {i+1}: {c.get('이름', c.get('name', ''))}", expanded=False):
                                st.json(c)
                    else:
                        with st.expander(f"{role_key}: {role_data.get('이름', role_data.get('name', ''))}", expanded=False):
                            st.json(role_data)

        # ──── 무공 대전 (v2.7.0 신규) ────
        with build_tab5:
            st.markdown('<div class="sub-tab-header">⚔️ 무공 대전 · Martial Codex</div>',
                        unsafe_allow_html=True)
            st.caption(
                "기획서 1회 추출로 확정된 바이블은 50화를 버티지 못합니다. "
                "문파별로 무공 체계를 확장해 집필 재료를 확보하고, "
                "완성된 대전은 작품 제안서 별첨 문서로 출력합니다."
            )

            _mb = st.session_state.martial_bible or {}
            if not _mb:
                st.warning(
                    "초식 바이블이 없습니다. STEP 1에서 기획서 업로드 후 "
                    "초식 바이블 추출을 먼저 실행해 주십시오."
                )
            else:
                # ── 현황 ──
                _fa = [g for g in (_mb.get("faction_arts") or []) if isinstance(g, dict)]
                _all = [a for g in _fa for a in (g.get("arts") or [])
                        if isinstance(a, dict) and a.get("name")]
                _tier_stat = {}
                for _a in _all:
                    _t = str(_a.get("tier") or "미분류").strip()
                    _tier_stat[_t] = _tier_stat.get(_t, 0) + 1

                c1, c2, c3 = st.columns(3)
                c1.metric("수록 무공", f"{len(_all)}종")
                c2.metric("수록 문파", f"{len(_fa)}문파")
                c3.metric("목표", "50~70종")
                if _tier_stat:
                    st.caption("등급 분포 · " + " / ".join(
                        f"{k} {v}종" for k, v in _tier_stat.items()))

                st.markdown("---")

                # ── 바이블 정화 ──
                with st.expander("🧹 바이블 정화 (서술문 격리)", expanded=False):
                    st.caption(
                        "기획서 추출 과정에서 서술 문장이 초식명으로 등재되는 경우가 "
                        "있습니다. 삭제하지 않고 `_rejected`로 격리합니다."
                    )
                    if st.button("정화 실행", width="stretch"):
                        _res = sanitize_martial_bible(_mb)
                        st.session_state.martial_bible = _res["bible"]
                        st.markdown(_res["report"])
                        if _res["rejected"]:
                            st.rerun()

                # ── 문파별 확장 ──
                st.markdown("#### 문파별 확장")
                _fac_names = [str(g.get("faction") or "").strip()
                              for g in _fa if str(g.get("faction") or "").strip()]
                _fac_input = st.text_input(
                    "확장할 문파 (바이블에 없는 문파를 새로 만들 수도 있습니다)",
                    value=_fac_names[0] if _fac_names else "",
                    placeholder="예: 무당파",
                )
                _cnt = st.slider("생성 종수", 6, 16, 12, 1,
                                 help="한 번에 12종이 토큰 안정권입니다. "
                                      "60종을 한 번에 만들면 응답이 잘립니다.")

                _quota_txt = " / ".join(
                    f"{k} {v['quota_per_faction']}" for k, v in MARTIAL_CODEX_TIERS.items())
                st.caption(f"등급 정원 (문파당) · {_quota_txt}")

                if st.button("⚔️ 무공 확장 생성", width="stretch",
                             disabled=not _fac_input.strip()):
                    with st.spinner(f"{_fac_input} 무공 체계 설계 중..."):
                        _existing = []
                        for _g in _fa:
                            for _a in (_g.get("arts") or []):
                                if isinstance(_a, dict) and _a.get("name"):
                                    _existing.append(_a["name"])
                        _existing += [str(t) for t in (_mb.get("author_locked_terms") or [])]

                        _raw = call_claude(
                            build_martial_codex_expansion_prompt(
                                _mb,
                                st.session_state.concept_card,
                                _fac_input.strip(),
                                target_count=_cnt,
                                existing_names=_existing,
                                storyline_acts=st.session_state.storyline_acts,
                            ),
                            max_tokens=MAX_TOKENS_STRUCTURE,
                        )
                        _parsed = safe_json(_raw)
                        if _parsed and _parsed.get("arts"):
                            st.session_state.codex_pending = _parsed
                            st.session_state.codex_pending_faction = _fac_input.strip()
                            st.success(f"{len(_parsed['arts'])}종 생성 — 아래에서 검수 후 병합하십시오.")
                        else:
                            st.error("생성 실패. 응답을 확인해 주십시오.")
                            with st.expander("원본 응답"):
                                st.code(_raw[:3000])

                # ── 검수 및 병합 ──
                _pending = st.session_state.get("codex_pending")
                if _pending and _pending.get("arts"):
                    _pf = st.session_state.get("codex_pending_faction", "")
                    st.markdown("---")
                    st.markdown(f"#### 검수 대기 — {_pf} {len(_pending['arts'])}종")
                    if _pending.get("faction_philosophy"):
                        st.info("문파 철학 · " + str(_pending["faction_philosophy"]))

                    for _i, _e in enumerate(_pending["arts"]):
                        _nm = _e.get("name", "?")
                        _tr = _e.get("tier", "")
                        with st.expander(f"{_nm}  [{_tr}]  {_e.get('name_en','')}",
                                         expanded=False):
                            st.json(_e)

                    st.caption(
                        "병합 시 등록 게이트 7종(관용명·중복·필수필드·한자충돌·정원·"
                        "이름형식·출처태그)이 적용됩니다. 병합 직전 바이블은 자동 보존됩니다."
                    )
                    cm1, cm2 = st.columns(2)
                    with cm1:
                        if st.button("✅ 바이블에 병합", width="stretch"):
                            _r = merge_martial_codex(
                                st.session_state.martial_bible,
                                _pending["arts"], _pf)
                            # 문파 철학 보존
                            if _pending.get("faction_philosophy"):
                                for _g in _r["bible"].get("faction_arts") or []:
                                    if str(_g.get("faction", "")).strip() == _pf:
                                        _g["faction_philosophy"] = _pending["faction_philosophy"]
                            st.session_state.martial_bible = _r["bible"]
                            st.session_state.codex_last_report = \
                                format_codex_merge_report(_r, _pf)
                            st.session_state.codex_pending = None
                            st.rerun()
                    with cm2:
                        if st.button("✖️ 폐기", width="stretch"):
                            st.session_state.codex_pending = None
                            st.rerun()

                if st.session_state.get("codex_last_report"):
                    st.markdown("---")
                    st.markdown(st.session_state.codex_last_report)

                # ── 별첨 문서 출력 ──
                st.markdown("---")
                st.markdown("#### 별첨 문서 출력")
                st.caption(
                    "작품 제안서에 첨부하는 완성 설정집입니다. "
                    "표지 · 무공 체계 개관 · 경지 서열 · 문파별 장 · "
                    "기보 · 무기 · 금기 · 용어 색인(한글·한자·영문) 구성입니다."
                )
                _wt = (st.session_state.concept_card or {}).get("title", "작품")
                try:
                    _docx = build_martial_codex_docx(
                        st.session_state.martial_bible,
                        st.session_state.concept_card,
                    )
                    st.download_button(
                        "📕 무공 대전 DOCX 다운로드",
                        data=_docx,
                        file_name=f"{_wt}_무공대전_{datetime.now().strftime('%Y%m%d_%H%M')}.docx",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        width="stretch",
                    )
                except Exception as _ex:
                    st.error(f"문서 생성 실패: {_ex}")

                with st.expander("현재 무공 대전 JSON", expanded=False):
                    st.json(st.session_state.martial_bible)


# ══════════════════════════════════════════════
# STEP 3: WRITING (회차 집필)
# ══════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-header"><span>WRITING · 회차 집필</span></div>', unsafe_allow_html=True)

    if not st.session_state.core_arc:
        st.warning("먼저 STEP 2에서 Core Arc를 생성해주세요.")
    else:
        st.caption(
            "회차 · 플랫폼 · 등급을 먼저 고른 뒤, "
            "아래 ① 버튼부터 순서대로 진행합니다."
        )

        arc_source = st.radio(
            "집필 대상 Arc",
            ["Core Arc", "Extension Arc"],
            horizontal=True,
            disabled=not st.session_state.extension_arc,
        )
        target_arc = (
            st.session_state.core_arc if arc_source == "Core Arc"
            else st.session_state.extension_arc
        )

        # 회차 선택
        ep_options = [ep.get("ep") for ep in target_arc if ep.get("ep")]
        if not ep_options:
            st.error("Arc에 회차 정보가 없습니다.")
        else:
            selected_ep = st.selectbox(
                "집필할 회차",
                ep_options,
                format_func=lambda e: f"EP {e}: " + next(
                    (ep.get("title", "") for ep in target_arc if ep.get("ep") == e), ""
                ),
            )

            # v2.12.1: 문피아 기본값 고정, 네이버 등은 선택. 컨셉 카드 타깃이 기본값을 바꾸지 않는다
            _plat_opts = ["문피아"] + [k for k in PLATFORM_LENGTH if k != "문피아"]
            platform = st.selectbox(
                "플랫폼 (분량 기준)",
                _plat_opts,
                index=0,
                key="write_platform",
                format_func=lambda k: (f"{k} — {PLATFORM_LENGTH[k]['min']:,}~{PLATFORM_LENGTH[k]['max']:,}자"
                                       + (" (기본)" if k == "문피아" else "")),
            )
            _cc_plat = str(st.session_state.concept_card.get("target_platform") or "")
            if _cc_plat and _cc_plat != platform:
                st.caption(f"컨셉 카드 타깃 플랫폼은 {_cc_plat}입니다. 분량 기준과 기준표 L1은 위에서 고른 플랫폼을 따릅니다.")
            rating = st.radio(
                "등급",
                ["15금", "19금"],
                horizontal=True,
                index=1 if st.session_state.concept_card.get("target_rating") == "19금" else 0,
            )

            # ──── v2.13.0: ⚡ 몰아쓰기 · 📦 묶음 저장 ────
            _slot_now = st.session_state.episodes_19 if rating == "19금" else st.session_state.episodes_15
            _done_eps = sorted(int(k) for k, v in (_slot_now or {}).items() if v and str(k).isdigit())
            _bundle_unit_now = int(st.session_state.get("bundle_unit_val", 5))
            _done_set = set(_done_eps)
            _complete_blocks = [
                (b, b + _bundle_unit_now - 1) for b in range(1, (max(ep_options) if ep_options else 0) + 1, _bundle_unit_now)
                if all(e in _done_set for e in range(b, b + _bundle_unit_now) if e in ep_options)
                and any(e in ep_options for e in range(b, b + _bundle_unit_now))
            ]
            _got = set(st.session_state.get("bundle_downloaded") or [])
            _pending_blocks = [blk for blk in _complete_blocks
                               if f"{rating}:{blk[0]}-{blk[1]}" not in _got]
            if _pending_blocks:
                _pb = _pending_blocks[-1]
                st.warning(f"📦 EP{_pb[0]}~EP{_pb[1]} 묶음이 완성됐습니다. STEP 3 맨 아래 📦 마무리 · 원고 저장에서 원고 DOCX와 백업 JSON을 받아 두세요.")

            # ──── v2.19.0: 📥 수정 원고 일괄 불러오기 ────
            with st.expander("📥 수정 원고 일괄 불러오기 — 작가가 고친 여러 회차 DOCX를 본문으로", expanded=False):
                st.caption("'EP12. 제목' 또는 '12화' 제목 줄로 회차를 나눕니다. 등록하면 기존 엔진 원고는 회차마다 버전으로 남고, "
                           "그 회차의 요약·기준표·연속성 대장은 지워집니다 — 등록 뒤 🧾 연속성 대장에서 '대장 만들기'를 누르면 "
                           "고친 원고 기준으로 다시 뽑혀 다음 회차가 고친 원고를 이어받습니다.")
                _bulk = st.file_uploader("수정 원고 (여러 개 가능)", type=["docx", "txt", "md"],
                                         accept_multiple_files=True, key="bulk_import")
                _parsed = {}
                for _f in (_bulk or []):
                    try:
                        _parsed.update({k: v for k, v in split_episodes(parse_brief(_f)).items() if k not in _parsed})
                    except Exception as _ex:
                        st.error(f"{_f.name}: 읽기 실패 — {_ex}")
                if _bulk and not _parsed:
                    st.warning("회차 제목('EP12. 제목' 또는 '12화')을 찾지 못했습니다.")
                if _parsed:
                    _cur = st.session_state.episodes_19 if rating == "19금" else st.session_state.episodes_15
                    st.dataframe([{"회차": f"EP{e}", "수정 원고": f"{len(t):,}자",
                                   "현재 본문": f"{len(_cur.get(e) or ''):,}자" if _cur.get(e) else "없음"}
                                  for e, t in sorted(_parsed.items())], hide_index=True, width="stretch")
                    _bulk_fmt = st.checkbox("등록하면서 대사·지문 줄바꿈 원칙 적용 (글자는 그대로, 문단만 나눔)",
                                            value=True, key="bulk_import_fmt")
                    if st.button(f"EP{min(_parsed)}~EP{max(_parsed)} {len(_parsed)}화를 본문으로 등록 ({rating})",
                                 type="primary", key="bulk_import_go"):
                        _slot_k = "episodes_19" if rating == "19금" else "episodes_15"
                        _led = dict(st.session_state.get("continuity_ledger") or {})
                        _m = dict(st.session_state.episode_meta or {})
                        for _e, _t in sorted(_parsed.items()):
                            _push_version(_e, rating, "작가 수정 원고 등록 전")
                            st.session_state[_slot_k][_e] = format_dialogue_paragraphs(_t)[0] if _bulk_fmt else _t
                            _m[_e] = {"source": "author", "file": "일괄 불러오기",
                                      "imported_at": datetime.now().isoformat(timespec="seconds")}
                            for _k in ("episode_summaries", "validation_results", "standard_results"):
                                st.session_state[_k].pop(_e, None)
                            _led.pop(_e, None); _led.pop(str(_e), None)
                        st.session_state.episode_meta = _m
                        st.session_state.continuity_ledger = _led
                        autosave_project("수정 원고 일괄 등록")
                        st.success(f"✅ {len(_parsed)}화 등록. 🧾 연속성 대장에서 '대장 만들기'를 눌러 주세요.")
                        st.rerun()

            # ──── v2.15.0: 🧾 연속성 대장 · 연재 점검 ────
            _led_now = _ledger()
            _led_have = [e for e in _done_eps if (_led_now.get(e) or _led_now.get(str(e)))]
            with st.expander(f"🧾 연속성 대장 · 연재 점검 — 대장 {len(_led_have)}/{len(_done_eps)}화", expanded=False):
                st.caption(
                    "회차마다 본문에서 장면·소개·시연·훅·설정 정의·말투·호칭·설명한 세계관을 뽑아 둡니다. "
                    "다음 회차를 쓸 때 앞 화 마지막 장면 원문과 함께 플롯·본문·분량 보강에 들어가, "
                    "같은 장면을 다시 쓰거나 훅을 버리거나 설정이 흔들리는 것을 막습니다. "
                    "몰아쓰기·⑥ 회차 요약 때 자동으로 갱신됩니다."
                )
                st.text_area(
                    "작가 설정 잠금 — 최우선 (대장보다 앞섭니다)",
                    key="canon_locks", height=150,
                    placeholder=(
                        "예)\n- 아미자: 마디가 이어진 연결형. 한 마디만 풀어 박는 것은 고급 기술.\n"
                        "- 창미보: 창끝을 두고 꼬리가 먼저 도는 회피.\n"
                        "- 지훈↔준후: 처음부터 반말 단짝. 지훈↔시호: 존댓말, 시호가 먼저 말끝을 놓는 장면부터 반말.\n"
                        "- 지훈 시점에서 신유선 호칭은 '이사장님'.\n- 장웨이의 소림 첫 수업은 한 번만."
                    ),
                )
                # v2.20.0 — 대사·지문 줄바꿈 일괄 정리
                _lay_n = {e: len(dialogue_layout_issues(_slot_now[e], 999)) for e in _done_eps if _slot_now.get(e)}
                _lay_bad = {e: n for e, n in _lay_n.items() if n}
                if _lay_bad:
                    st.markdown(f"**↵ 대사·지문 줄바꿈** — 원칙을 어긴 문단: "
                                + ", ".join(f"EP{e} {n}곳" for e, n in list(_lay_bad.items())[:15]))
                    if st.button(f"↵ {len(_lay_bad)}화 줄바꿈 정리 (글자는 그대로, 문단만 나눔 · 정리 전 원고는 버전 보관)",
                                 key="layout_fix_all"):
                        _sk = "episodes_19" if rating == "19금" else "episodes_15"
                        for _e in _lay_bad:
                            _push_version(_e, rating, "줄바꿈 정리 전")
                            st.session_state[_sk][_e] = format_dialogue_paragraphs(st.session_state[_sk][_e])[0]
                        autosave_project("대사·지문 줄바꿈 정리")
                        st.rerun()
                # v2.19.0 — 📚 세계관 사전 (B1·C5)
                st.markdown("**📚 세계관 사전** — 무공·무기·고유명사의 정의와 한자 표기, 호칭, 상징 오브젝트의 반응 조건. "
                            "여기 적은 확정본이 매 회차 집필·판정에 들어갑니다. "
                            "상징 오브젝트는 `@상징 구슬 | 조건: 물리적 타격을 흡수할 때만 반응 | 회차당 2` 형식으로 적습니다.")
                _glossary_flush()      # v2.29.0 — 엔진이 덧붙인 줄을 칸에 옮긴다 (입력 칸을 그리기 전)
                _gl_last = st.session_state.get("_glossary_added_last")
                if _gl_last and _gl_last.get("lines"):
                    with st.expander(f"엔진이 EP{_gl_last['ep']}에서 사전에 덧붙인 {len(_gl_last['lines'])}줄 — 틀리면 아래 칸에서 고치세요"):
                        st.code("\n".join(_gl_last["lines"]), language=None)
                _gl_c1, _gl_c2 = st.columns([3, 1])
                with _gl_c2:
                    if (st.session_state.get("canon_glossary") or "").strip():
                        _gl_title = re.sub(r'[\\/:*?"<>|]', "", str((st.session_state.concept_card or {}).get("title") or "작품")).strip() or "작품"
                        st.download_button(
                            "📚 용어사전 DOCX", key="glossary_docx", width="stretch",
                            data=build_glossary_docx(st.session_state.get("canon_glossary") or "", _gl_title,
                                                     datetime.now().strftime("%Y.%m.%d %H:%M")),
                            file_name=f"{_gl_title}_용어사전_{datetime.now().strftime('%Y%m%d_%H%M')}.docx",
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
                    if st.button("대장에서 초안 만들기", key="glossary_draft", width="stretch",
                                 disabled=not _ledger()):
                        _draft = build_glossary_draft(_ledger(), st.session_state.concept_card)
                        if not (st.session_state.get("canon_glossary") or "").strip():
                            st.session_state["canon_glossary"] = _draft
                            st.rerun()
                        else:
                            st.session_state["_glossary_draft_view"] = _draft
                with _gl_c1:
                    st.text_area("세계관 사전 (작가 확정본)", key="canon_glossary", height=200,
                                 label_visibility="collapsed",
                                 placeholder="- 아미자: 마디가 이어진 연결형 (阿美刺)\n- 창미보: 창끝을 두고 꼬리가 먼저 도는 회피\n"
                                             "- 무당제일고: 武當\n@상징 구슬 | 조건: 물리적 타격을 흡수할 때만 반응 | 회차당 2")
                if st.session_state.get("_glossary_draft_view"):
                    with st.expander("대장에서 뽑은 초안 (이미 적은 사전이 있어 덮어쓰지 않았습니다 — 필요한 줄만 옮기세요)"):
                        st.code(st.session_state["_glossary_draft_view"], language=None)
                # v2.17.0 — 단역 이름표
                _mn = st.session_state.get("minor_names") or {}
                if _mn:
                    st.markdown("**🏷 단역 이름표** — 설계에 이름이 없던 단역에 엔진이 붙인 이름입니다. "
                                "고쳐서 적용하면 설계 속 이름도 바뀝니다. 이미 쓴 원고는 바뀌지 않습니다.")
                    _mn_txt = st.text_area("단역 이름표", value="\n".join(f"{k} = {v}" for k, v in _mn.items()),
                                           height=110, key=f"minor_names_edit_{len(_mn)}",
                                           label_visibility="collapsed")
                    if st.button("🏷 이름표 적용", key="minor_names_apply"):
                        _new = parse_minor_names_text(_mn_txt)
                        _dups = [v for v in _new.values() if list(_new.values()).count(v) > 1]
                        if _dups:
                            st.error(f"같은 이름이 둘 이상 있습니다: {', '.join(sorted(set(_dups)))}")
                        else:
                            _rename_minor(_mn, _new)
                            st.session_state.minor_names = {**_mn, **_new}
                            st.success("이름표를 적용했습니다.")
                            st.rerun()
                _lc1, _lc2 = st.columns(2)
                with _lc1:
                    _l_all = st.checkbox("이미 있는 대장도 다시 만든다", value=False, key="ledger_redo_all")
                _l_targets = _done_eps if _l_all else [e for e in _done_eps if e not in _led_have]
                _lact = st.session_state.get("ledger_active")
                with _lc2:
                    if st.button(f"🧾 대장 만들기 ({len(_l_targets)}화)", width="stretch",
                                 key="ledger_go", disabled=not _l_targets or bool(_lact)):
                        st.session_state.ledger_active = {"targets": list(_l_targets), "done": [], "rating": rating}
                        _lact = st.session_state.ledger_active
                if _lact:
                    _l_slot = _slot_of(_lact["rating"])
                    _l_prog = st.progress(0.0, text="연속성 대장 만드는 중")
                    for _e in [x for x in _lact["targets"] if x not in _lact["done"]]:
                        _l_prog.progress(len(_lact["done"]) / max(1, len(_lact["targets"])),
                                         text=f"EP{_e} 대장 추출 중 ({len(_lact['done']) + 1}/{len(_lact['targets'])})")
                        if _l_slot.get(_e):
                            _extract_ledger(_e, _l_slot[_e])
                        _lact["done"].append(_e)
                        st.session_state.ledger_active = _lact
                    st.session_state.ledger_active = None
                    autosave_project("연속성 대장")
                    st.rerun()

                _texts_now = {e: _slot_now[e] for e in _done_eps}
                if _texts_now:
                    _rep = cross_episode_repetition(_texts_now, names=_char_names(), top=20)
                    _hv = hanja_variants(_texts_now)
                    _meta = {e: scan_meta_leaks(t) for e, t in _texts_now.items() if scan_meta_leaks(t)}
                    _sc = series_check(_ledger())
                    st.markdown("**연재 점검 (5화 단위)**")
                    if not _sc:
                        st.caption("대장이 5화 이상 쌓이면 표시됩니다.")
                    for _w in _sc:
                        st.markdown(f"- {_w['range']}: " + (" · ".join(_w["flags"]) if _w["flags"] else "✅ 문제 없음"))
                    st.markdown("**반복 표현 — 여러 회차에 걸쳐 되풀이 (다음 회차 금지어로 넘어감)**")
                    st.markdown("\n".join(f"- {r['phrase']} — {r['count']}회 · EP{', '.join(str(x) for x in r['eps'])}"
                                           for r in _rep) or "- 없음")
                    if _hv:
                        st.markdown("**한자 표기 불일치**")
                        st.markdown("\n".join(f"- {w}: " + " / ".join(f"{h} (EP{', '.join(str(x) for x in es)})"
                                                                        for h, es in v.items())
                                               for w, v in _hv.items()))
                    if _meta:
                        st.markdown("**메타 노출 — 본문 속 회차 번호·# 기호 (🛠 보정에서 자동 정리)**")
                        st.markdown("\n".join(f"- EP{e}: {', '.join(v)}" for e, v in _meta.items()))
                    # v2.19.0 — 문체 표 (T1·T2) · 등장 공백 (E1)
                    _srules = parse_symbol_rules(st.session_state.get("canon_glossary") or "")
                    _skeys = ["contrast", "meaning", "summary", "foreshadow", "expo_para", "triple", "first", "simile", "daesin",
                              "ppun", "negsent", "issda_win", "issda_total", "yeot_win", "she", "he", "bunyeok",
                              "dago_run", "neg_run", "dupsent"]   # v2.31.0
                    _rows = []
                    for _e in _done_eps:
                        _scn = style_scan(_texts_now[_e], _srules,
                                          "\n".join(_texts_now[_x] for _x in _done_eps if _x < _e))   # v2.31.0 앞 회차 반복
                        _r = {"회차": f"EP{_e}"}
                        for _k in _skeys:
                            _n = _scn["counts"].get(_k, 0)
                            _r[STYLE_LABELS[_k][:12]] = f"{_n}⚠" if _k in _scn["over"] else str(_n)
                        for _sr in _srules:
                            _kk = f"symbol:{_sr['name']}"
                            _r[_sr["name"]] = f"{_scn['counts'].get(_kk, 0)}⚠" if _kk in _scn["over"] else str(_scn["counts"].get(_kk, 0))
                        _rows.append(_r)
                    if _rows:
                        st.markdown("**문체 점검 — AI 말투 패턴 (⚠ = 회차당 상한 초과, 🛠 보정에서 그 문장만 교정)**")
                        st.dataframe(_rows, hide_index=True, width="stretch")
                    _gaps = roster_gaps(_ledger(), _char_names() + list((st.session_state.get("minor_names") or {}).values()),
                                        max(_done_eps) if _done_eps else 0)
                    if _gaps:
                        st.markdown("**오래 안 나온 이름 있는 인물 (4화 이상)** — 다음 회차 연속성 블록에 들어갑니다")
                        st.markdown("\n".join(f"- {n}: EP{e} 이후 안 나옴" for n, e in _gaps))
                    _nx = (max(_done_eps) + 1) if _done_eps else 1
                    with st.expander(f"EP{_nx}을 쓸 때 들어갈 연속성 블록 미리보기", expanded=False):
                        st.markdown(_continuity_for(_nx, rating) or "(대장이 없습니다)")

            with st.expander("⚡ 몰아쓰기 — 여러 회차를 연속으로 집필", expanded=False):
                st.caption(
                    "회차마다 ① 플롯 → ② 본문 → ⑥ 회차 요약 → 📏 기준표 판정을 차례로 실행하고, "
                    "한 화가 끝날 때마다 자동 저장합니다. 회차당 6분 안팎이 걸립니다. "
                    "중간에 멈추려면 오른쪽 위 Stop을 누르세요 — 끝난 회차까지는 남아 있습니다. "
                    "재집필(REDO)은 자동으로 하지 않습니다. 끝나면 기준 미달 회차를 표로 보여 줍니다."
                )
                _missing = [e for e in ep_options if e not in _done_set]
                _bc1, _bc2 = st.columns(2)
                with _bc1:
                    _b_start = st.number_input(
                        "시작 회차", min_value=int(ep_options[0]), max_value=int(ep_options[-1]),
                        value=int(_missing[0] if _missing else ep_options[-1]), step=1, key="batch_start",
                    )
                with _bc2:
                    _b_count = st.selectbox("회차 수", ["5화", "10화", "20화", "끝까지", "끝 회차 지정"],
                                            key="batch_count")
                _b_end = None
                if _b_count == "끝 회차 지정":
                    _b_end = st.number_input(
                        "끝 회차 (이 회차까지 쓰고 멈춘다)", min_value=int(_b_start), max_value=int(ep_options[-1]),
                        value=int(min(_b_start + 4, ep_options[-1])), step=1, key="batch_end",
                    )
                _b_skip = st.checkbox("이미 본문이 있는 회차는 건너뛴다", value=True, key="batch_skip")
                _b_judge = st.checkbox("회차마다 📏 기준표 판정", value=True, key="batch_judge")
                _b_fix = st.checkbox("기준 미달이면 🛠 보정 1회 (위반 문장 교정·무협 분량 보강)",
                                     value=False, key="batch_fix", disabled=not _b_judge)
                st.checkbox("구조 미달(P1·M1·C2 등)은 본문 전체 재집필 — 비용 큼, 기본 끔", value=False, key="fix_redo",
                            help="끄면 구조 미달은 표에만 남기고 작가가 직접 고칩니다. 문장 교정과 분량 보강은 고칠 곳만 손댑니다.")
                _b_n = None if _b_count in ("끝까지", "끝 회차 지정") else int(_b_count.replace("화", ""))
                _b_targets = [e for e in ep_options if e >= _b_start and (_b_end is None or e <= _b_end)]
                if _b_skip:
                    _b_targets = [e for e in _b_targets if e not in _done_set]
                if _b_n:
                    _b_targets = _b_targets[:_b_n]
                if _b_targets:
                    st.caption(f"대상: EP{_b_targets[0]}~EP{_b_targets[-1]} · {len(_b_targets)}화 · "
                               f"{rating} · {platform} · 예상 {len(_b_targets) * 6}분 안팎")
                else:
                    st.caption("집필할 회차가 없습니다.")
                # v2.13.2: 몰아쓰기 계획을 세션에 남겨, 연결이 끊겨 화면이 다시 실행돼도 남은 회차부터 이어 간다
                _bact = st.session_state.get("batch_active")
                if _bact and st.button("⏹ 몰아쓰기 중지 (끝난 회차는 남습니다)", width="stretch",
                                       key="batch_stop"):
                    st.session_state.batch_active = None
                    _bact = None
                    st.rerun()
                if st.button("⚡ 몰아쓰기 시작", type="primary", width="stretch",
                             key="batch_go", disabled=not _b_targets or bool(_bact)):
                    st.session_state.batch_active = {
                        "targets": list(_b_targets), "done": [], "rating": rating, "platform": platform,
                        "judge": bool(_b_judge), "arc": arc_source, "fix": bool(_b_judge and _b_fix),
                    }
                    st.session_state.batch_log = []
                    _bact = st.session_state.batch_active
                if _bact:
                    _b_rating, _b_plat = _bact["rating"], _bact["platform"]
                    _b_arc = (st.session_state.core_arc if _bact["arc"] == "Core Arc"
                              else st.session_state.extension_arc)
                    _b_all = _bact["targets"]
                    _b_remain = [e for e in _b_all if e not in _bact["done"]]
                    if _bact["done"]:
                        st.info(f"⚡ 몰아쓰기 이어서 진행 중 — EP{_b_remain[0] if _b_remain else '-'}부터 "
                                f"({len(_bact['done'])}/{len(_b_all)}화 완료). 연결이 끊겨도 남은 회차부터 이어 갑니다.")
                    _b_prog = st.progress(len(_bact["done"]) / max(1, len(_b_all)), text="몰아쓰기 진행 중")
                    _b_log = list(st.session_state.get("batch_log") or [])
                    _b_failed = False
                    for _e in _b_remain:
                        _k = len(_bact["done"]) + 1
                        _b_prog.progress((_k - 1) / len(_b_all),
                                         text=f"EP{_e} 집필 중 ({_k}/{len(_b_all)}) — 플롯 → 본문 → 요약 → 기준표")
                        _r = write_episode_pipeline(_e, _b_arc, _bact["arc"], _b_rating, _b_plat,
                                                    judge=_bact["judge"], fix=_bact.get("fix", False))
                        _b_log = [x for x in _b_log if x.get("ep") != _e] + [_r]
                        st.session_state.batch_log = _b_log
                        if _r["status"] != "ok":
                            st.error(f"EP{_e}에서 멈췄습니다 — {_r['error']}. 그 앞 회차까지는 저장되어 있습니다.")
                            _b_failed = True
                            break
                        _bact["done"].append(_e)
                        st.session_state.batch_active = _bact
                    st.session_state.batch_active = None
                    _b_prog.progress(1.0, text=f"몰아쓰기 끝 — {len(_bact['done'])}/{len(_b_all)}화 완료")
                    if not _b_failed:
                        st.rerun()
                _blog = st.session_state.get("batch_log") or []
                if _blog:
                    st.markdown("**마지막 몰아쓰기 결과**")
                    _rows = ["| 회차 | 결과 | 글자 수 | 기준표 | 미달·누락 |", "|---|---|---|---|---|"]
                    for _r in _blog:
                        _rows.append(f"| EP{_r['ep']} | {'완료' if _r['status'] == 'ok' else '실패'} | "
                                     f"{_r['chars']:,} | {_r['verdict'] or '—'} | "
                                     f"{', '.join(_r['fail_ids']) or (_r['error'] if _r['status'] != 'ok' else '—')} |")
                    st.markdown("\n".join(_rows))


            # ──── v2.14.0: 🛠 기준 미달 보정 ────
            _std_all = st.session_state.standard_results or {}
            _under = [e for e in sorted(_done_eps)
                      if (_std_all.get(e) or {}).get("verdict") == "기준 미달"]
            with st.expander(f"🛠 기준 미달 보정 — 미달 {len(_under)}화", expanded=False):
                st.caption(
                    "v2.17.1 절약형: 구조 미달 재집필은 몰아쓰기 칸의 체크박스를 켰을 때만 합니다. "
                    "미달 회차를 차례로 보정합니다: (구조 미달 재집필) → 설정 위반(K1)은 "
                    "판정관이 짚은 문장만 교정 → 분량 부족(L1)은 초식 시전 · 싸움 장면 · 세계관 설명으로 보강 "
                    "(기존 문장은 지우지 않음) → 분량 초과는 되풀이 서술·감상만 덜어 냄 → 다시 판정. 보정 전 원고는 회차별로 5개까지 남아 기준표 칸에서 "
                    "되돌릴 수 있습니다. 회차당 3~6분."
                )
                # v2.14.3: 미달 목록이 바뀌면 선택을 새 미달 목록으로 맞춘다 (default 변동으로 선택이 비던 버그)
                # v2.18.0: 처음에는 비워 둔다 — 한 화만 고칠 때 전부 지울 필요가 없게. 전체는 버튼으로.
                if st.session_state.get("_fix_pick_sig") != tuple(_under) or any(
                        x not in _done_eps for x in (st.session_state.get("fix_pick") or [])):
                    st.session_state["fix_pick"] = [x for x in (st.session_state.get("fix_pick") or [])
                                                    if x in _done_eps]
                    st.session_state["_fix_pick_sig"] = tuple(_under)

                def _fix_pick_all(_u=tuple(_under)):
                    st.session_state["fix_pick"] = list(_u)

                st.button(f"미달 {len(_under)}화 전체 선택", key="fix_pick_all", on_click=_fix_pick_all,
                          disabled=not _under)
                _fx_pick = st.multiselect("보정할 회차", _done_eps, key="fix_pick",
                                          format_func=lambda e: f"EP{e} " + ",".join((_std_all.get(e) or {}).get("fail_ids") or []))
                _fact = st.session_state.get("fix_active")
                if _fact and st.button("⏹ 보정 중지", key="fix_stop", width="stretch"):
                    st.session_state.fix_active = None
                    _fact = None
                    st.rerun()
                if st.button(f"🛠 선택한 {len(_fx_pick)}화 보정", type="primary", width="stretch",
                             key="fix_go", disabled=not _fx_pick or bool(_fact)):
                    st.session_state.fix_active = {"targets": list(_fx_pick), "done": [],
                                                   "rating": rating, "platform": platform}
                    st.session_state.fix_log = []
                    _fact = st.session_state.fix_active
                if _fact:
                    _f_all = _fact["targets"]
                    _f_prog = st.progress(len(_fact["done"]) / max(1, len(_f_all)), text="보정 진행 중")
                    _f_log = list(st.session_state.get("fix_log") or [])
                    for _e in [x for x in _f_all if x not in _fact["done"]]:
                        _k = len(_fact["done"]) + 1
                        _f_prog.progress((_k - 1) / len(_f_all), text=f"EP{_e} 보정 중 ({_k}/{len(_f_all)})")
                        _r = fix_episode_pipeline(_e, _fact["rating"], _fact["platform"])
                        _f_log = [x for x in _f_log if x.get("ep") != _e] + [_r]
                        st.session_state.fix_log = _f_log
                        if _r["status"] != "ok":
                            # v2.14.1: 실패하면 거기서 멈춘다 (API 잔액 부족 등에서 13화를 헛돌지 않게)
                            st.session_state.fix_active = None
                            st.error(f"EP{_e} 보정에서 멈췄습니다 — {_r['error']}. 본문은 바뀌지 않았습니다.")
                            st.stop()
                        _fact["done"].append(_e)
                        st.session_state.fix_active = _fact
                    st.session_state.fix_active = None
                    st.rerun()
                _flog = st.session_state.get("fix_log") or []
                if _flog:
                    st.markdown("**마지막 보정 결과**")
                    _rows = ["| 회차 | 전 | 후 | 글자 수 | 한 일 | 남은 미달 |", "|---|---|---|---|---|---|"]
                    for _r in _flog:
                        _rows.append(f"| EP{_r['ep']} | {_r.get('before') or '—'} | {_r.get('after') or ('실패' if _r['status'] != 'ok' else '—')} | "
                                     f"{_r.get('chars_before', 0):,}→{_r.get('chars_after', 0):,} | "
                                     f"{' · '.join(_r.get('steps') or []) or (_r.get('error') or '—')} | "
                                     f"{', '.join(_r.get('fails_after') or []) or '—'} |")
                    st.markdown("\n".join(_rows))

            # ──── v2.10.0: 작가 원고 불러오기 ────
            _meta_ep = (st.session_state.episode_meta or {}).get(selected_ep) or {}
            _bm_ep = (st.session_state.benchmarks or {}).get(selected_ep) or {}
            _imp_label = f"📥 EP{selected_ep} 작가 원고 불러오기 (DOCX/TXT/MD)"
            if _bm_ep:
                _imp_label += f" — 기준점 있음 ({_bm_ep.get('file', '')})"
            elif _meta_ep.get("source") == "author":
                _imp_label += f" — 현재 본문이 작가 원고 ({_meta_ep.get('file', '')})"
            with st.expander(_imp_label, expanded=False):
                st.caption(
                    "**기준점으로 등록(권장)** — 엔진 본문은 그대로 두고, 작가 원고를 📏 기준표에서 "
                    "엔진 본문과 나란히 판정하는 비교 자료로만 씁니다. "
                    "**본문으로 등록** — 작가 원고가 이 회차 본문이 됩니다 (요약·검수 결과 초기화)."
                )
                _imp = st.file_uploader("원고 파일", type=["docx", "txt", "md"],
                                        key=f"ep_import_{selected_ep}")
                if _imp is not None and st.button(f"EP{selected_ep} 기준점으로 등록 (비교용)",
                                                  type="primary", key=f"ep_bench_btn_{selected_ep}"):
                    _t = parse_brief(_imp)
                    _bm = dict(st.session_state.benchmarks or {})
                    _bm[selected_ep] = {"text": _t, "file": _imp.name,
                                        "imported_at": datetime.now().isoformat(timespec="seconds")}
                    st.session_state.benchmarks = _bm
                    st.session_state.benchmark_results.pop(selected_ep, None)
                    st.success(f"✅ EP{selected_ep} 기준점 등록 ({len(_t):,}자). 📏 기준표에서 비교할 수 있습니다.")
                    st.rerun()
                if _imp is not None and st.button(f"EP{selected_ep} 본문으로 등록 ({rating})",
                                                  key=f"ep_import_btn_{selected_ep}"):
                    _t = parse_brief(_imp)
                    _slot = "episodes_19" if rating == "19금" else "episodes_15"
                    st.session_state[_slot][selected_ep] = _t
                    _m = dict(st.session_state.episode_meta or {})
                    _m[selected_ep] = {"source": "author", "file": _imp.name,
                                       "imported_at": datetime.now().isoformat(timespec="seconds")}
                    st.session_state.episode_meta = _m
                    st.session_state.episode_summaries.pop(selected_ep, None)
                    st.session_state.validation_results.pop(selected_ep, None)
                    st.session_state.standard_results.pop(selected_ep, None)
                    st.success(f"✅ EP{selected_ep} 작가 원고 등록 ({len(_t):,}자). ⑥ 회차 요약을 다시 만들어 주세요.")
                    st.rerun()

            # ──── 진행 순서 안내 (v2.7.1 — 첫 사용자 기준 직관화) ────
            # 버튼이 화면 여러 곳에 흩어져 있어 처음 쓰는 사람이 다음에
            # 무엇을 눌러야 할지 알 수 없었다. 번호 + 완료 체크로 고정한다.
            _p_plot = selected_ep in st.session_state.episode_plots
            _p_text = bool(
                st.session_state.episodes_19.get(selected_ep)
                or st.session_state.episodes_15.get(selected_ep)
            )
            _p_val = selected_ep in st.session_state.validation_results
            _p_summ = bool(st.session_state.episode_summaries.get(selected_ep))

            def _mark(done):
                return "✅" if done else "⬜"

            st.info(
                f"**EP{selected_ep} 진행 순서** — 번호대로 누르면 한 회차가 완성됩니다.\n\n"
                f"{_mark(_p_plot)} ① 플롯 생성  →  "
                f"{_mark(_p_text)} ② 본문 집필  →  "
                f"{_mark(_p_val)} ③ 규칙 검수 · ④ LLM 검수  →  "
                f"⑤ 재집필 (검수가 REDO일 때만 나타납니다)  →  "
                f"{_mark(_p_summ)} ⑥ 회차 요약  →  ⑦ DOCX 다운로드"
            )

            # ──── 플롯 생성 ────
            col_w1, col_w2 = st.columns(2)
            with col_w1:
                if st.button(
                    f"① EP{selected_ep} 플롯 생성",
                    width="stretch",
                    type="primary" if not _p_plot else "secondary",
                ):
                    with st.spinner("플롯 설계 중..."):
                        ep_arc = next(
                            (ep for ep in target_arc if ep.get("ep") == selected_ep), {}
                        )
                        plant_map = (
                            st.session_state.plant_map_core if arc_source == "Core Arc"
                            else st.session_state.plant_map_extension
                        )
                        prev_summaries = ""
                        for prev_ep in range(max(1, selected_ep - 3), selected_ep):
                            summ = st.session_state.episode_summaries.get(prev_ep, "")
                            if summ:
                                prev_summaries += f"\n[EP{prev_ep}] {summ}"

                        raw = call_claude(
                            build_episode_plot_prompt(
                                json.dumps(ep_arc, ensure_ascii=False),
                                json.dumps(plant_map, ensure_ascii=False),
                                selected_ep,
                                json.dumps(st.session_state.concept_card, ensure_ascii=False),
                                prev_summaries=prev_summaries,
                                producer_note=st.session_state.producer_note,
                                character_bible=st.session_state.character_bible,
                                episode_plots=st.session_state.episode_plots,
                                martial_bible=st.session_state.martial_bible,
                                storyline_acts=st.session_state.storyline_acts,
                                continuity_block=_continuity_for(selected_ep, rating),   # v2.15.0
                            ),
                            max_tokens=MAX_TOKENS_STRUCTURE,
                        )
                        parsed = safe_json(raw)
                        if parsed:
                            st.session_state.episode_plots[selected_ep] = parsed
                            st.success(f"✅ EP{selected_ep} 플롯 완성")
                            st.rerun()
                        else:
                            st.error("❌ 플롯 생성 실패")

            with col_w2:
                plot_ready = selected_ep in st.session_state.episode_plots
                if not plot_ready:
                    st.caption("① 플롯 생성을 먼저 실행해주세요.")
                if st.button(
                    f"② EP{selected_ep} 본문 집필",
                    width="stretch",
                    disabled=not plot_ready,
                    type="primary" if (_p_plot and not _p_text) else "secondary",
                ):
                    with st.spinner(f"EP{selected_ep} 집필 중... (Opus 사용)"):
                        profession_blocks = auto_inject_profession_blocks(st.session_state.concept_card)
                        episode_text = call_claude_opus(
                            build_episode_write_prompt(
                                json.dumps(st.session_state.episode_plots[selected_ep], ensure_ascii=False),
                                json.dumps(st.session_state.character_bible, ensure_ascii=False),
                                st.session_state.style_dna,
                                selected_ep,
                                rating=rating,
                                platform=platform,
                                producer_note=st.session_state.producer_note,
                                concept_card=st.session_state.concept_card,
                                profession_blocks=profession_blocks,
                                episode_plots=st.session_state.episode_plots,
                                martial_bible=st.session_state.martial_bible,
                                continuity_block=_continuity_for(selected_ep, rating),   # v2.15.0
                            ),
                            max_tokens=MAX_TOKENS_EPISODE,
                        )
                        episode_text = _clean_episode_text(episode_text)
                        if rating == "19금":
                            st.session_state.episodes_19[selected_ep] = episode_text
                        else:
                            st.session_state.episodes_15[selected_ep] = episode_text
                        autosave_project(f"EP{selected_ep} 본문")   # v2.12.5
                        st.success(f"✅ EP{selected_ep} 본문 완성 ({len(episode_text)}자)")
                        st.rerun()

            # ──── 플롯 표시 ────
            if selected_ep in st.session_state.episode_plots:
                with st.expander(f"① EP{selected_ep} 플롯 (생성 결과)", expanded=False):
                    st.json(st.session_state.episode_plots[selected_ep])

            # ──── 본문 표시 ────
            ep19 = st.session_state.episodes_19.get(selected_ep)
            ep15 = st.session_state.episodes_15.get(selected_ep)
            current_ep = ep19 if rating == "19금" else ep15

            if current_ep:
                st.markdown(f'<div class="sub-tab-header">② EP{selected_ep} 본문 ({rating})</div>',
                            unsafe_allow_html=True)

                # 본문 표시
                st.text_area(
                    "본문",
                    value=current_ep,
                    height=500,
                    label_visibility="collapsed",
                )

                # ──── v2.0 자가 검수 시스템 ────
                st.markdown('<div class="sub-tab-header">🔬 ③④ 자가 검수 (5축 종합)</div>', unsafe_allow_html=True)

                # 검수 모드 결정
                col_v1, col_v2 = st.columns([2, 1])
                with col_v1:
                    val_mode = st.selectbox(
                        "검수 모드",
                        list(VALIDATION_MODES.keys()),
                        format_func=lambda k: VALIDATION_MODES[k]["name"],
                        index=list(VALIDATION_MODES.keys()).index(st.session_state.validation_mode)
                            if st.session_state.validation_mode in VALIDATION_MODES else 0,
                        key=f"val_mode_select_{selected_ep}",
                    )
                    if val_mode != st.session_state.validation_mode:
                        st.session_state.validation_mode = val_mode

                    st.caption(VALIDATION_MODES[val_mode]["description"])

                with col_v2:
                    transitions = detect_transition_episodes(
                        st.session_state.concept_card,
                        len(target_arc) if target_arc else 50,
                    )
                    st.markdown("**전환점 회차**")
                    st.caption(", ".join([f"EP{t}" for t in transitions]))

                # 현재 회차 자동 검수 여부
                mode_decision = get_validation_mode_for_episode(
                    selected_ep,
                    val_mode,
                    st.session_state.concept_card,
                    len(target_arc) if target_arc else 50,
                )
                if mode_decision["is_transition"]:
                    st.info(f"⚠️ EP{selected_ep}는 마음 흐름 전환점입니다. 자동 검수 권장.")
                if mode_decision["should_auto"]:
                    st.success(f"🤖 자동 검수 권장: {mode_decision['reason']}")
                else:
                    st.caption(f"ℹ️ {mode_decision['reason']}")

                # 검수 실행 버튼
                col_v3, col_v4 = st.columns(2)
                with col_v3:
                    if st.button(
                        "③ 규칙 기반 자가 검수 (즉시 · 무료)",
                        width="stretch",
                        key=f"rule_validate_{selected_ep}",
                    ):
                        with st.spinner("5축 규칙 기반 검수 중..."):
                            result = compute_episode_validation_score(
                                st.session_state.concept_card,
                                st.session_state.character_bible,
                                current_ep,
                                ep_number=selected_ep,
                                total_eps=len(target_arc) if target_arc else 50,
                            )
                            st.session_state.validation_results[selected_ep] = result
                            autosave_project(f"EP{selected_ep} 검수")   # v2.12.5
                            st.success(f"✅ 검수 완료: {result['overall']}점 ({result['grade']})")
                            st.rerun()

                with col_v4:
                    if st.button(
                        "④ LLM 깊이 검수 (Sonnet · 1~2분)",
                        width="stretch",
                        key=f"llm_validate_{selected_ep}",
                    ):
                        with st.spinner("LLM 깊이 검수 중... (1~2분)"):
                            # 먼저 규칙 기반 사전 검수
                            rule_result = compute_episode_validation_score(
                                st.session_state.concept_card,
                                st.session_state.character_bible,
                                current_ep,
                                ep_number=selected_ep,
                                total_eps=len(target_arc) if target_arc else 50,
                            )
                            # LLM 검수 호출
                            prev_summ = st.session_state.episode_summaries.get(selected_ep - 1, "")
                            raw = call_claude(
                                build_validation_prompt(
                                    current_ep,
                                    selected_ep,
                                    st.session_state.concept_card,
                                    json.dumps(st.session_state.character_bible, ensure_ascii=False),
                                    rule_validation_result=rule_result.get("axes", {}).get("MATERIAL_USAGE", {}).get("details"),
                                    total_eps=len(target_arc) if target_arc else 50,
                                    prev_summary=prev_summ,
                                ),
                                max_tokens=MAX_TOKENS_ANALYSIS,
                            )
                            llm_result = safe_json(raw)
                            if llm_result:
                                # 규칙 결과와 LLM 결과 병합 — LLM 결과를 우선
                                st.session_state.validation_results[selected_ep] = {
                                    "axes": llm_result.get("axes", rule_result.get("axes", {})),
                                    "overall": llm_result.get("weighted_overall", rule_result.get("overall", 0)),
                                    "grade": llm_result.get("grade", rule_result.get("grade", "?")),
                                    "verdict": llm_result.get("verdict", rule_result.get("verdict", "?")),
                                    "verdict_text": llm_result.get("verdict", ""),
                                    "key_strengths": llm_result.get("key_strengths", []),
                                    "key_weaknesses": llm_result.get("key_weaknesses", []),
                                    "concrete_fixes": llm_result.get("concrete_fixes", []),
                                    "transition_quality": llm_result.get("transition_quality", ""),
                                    "_source": "LLM",
                                }
                                st.success(f"✅ LLM 검수 완료: {llm_result.get('weighted_overall', '?')}점")
                                st.rerun()
                            else:
                                st.error("❌ LLM 검수 결과 파싱 실패")

                # ──── 문체 스캐너 (v2.2.0 — 정적 검출, API 미사용) ────
                prose_scan = scan_prose_style(current_ep, st.session_state.character_bible)
                scan_label = (
                    "🧹 문체 스캐너 — ✅ 통과"
                    if prose_scan["clean"]
                    else f"🧹 문체 스캐너 — ⚠️ {len(prose_scan['violations'])}개 패턴 검출"
                )
                with st.expander(scan_label, expanded=False):
                    st.markdown(format_prose_scan_report(prose_scan, ep_number=selected_ep))

                # ──── 무협 장르 밀도 검사 (v2.6.0 — 정적 검출, API 미사용) ────
                # 도입 4화에서 장르 신호가 부족하면 문장이 좋아도 독자가
                # 남지 않는다. 다른 어떤 검사보다 먼저 보여야 하는 지표다.
                density_scan = scan_wuxia_density(
                    current_ep,
                    ep_number=selected_ep,
                    martial_bible=st.session_state.martial_bible,
                    concept_card=st.session_state.concept_card,   # v2.9.0 수위별 쿼터
                )
                _d_grade = density_scan.get("grade", "?")
                _d_icon = {"PASS": "✅", "WARN": "⚠️", "FAIL": "🚨"}.get(_d_grade, "•")
                d_label = (
                    f"🥋 무협 장르 밀도 — {_d_icon} {_d_grade} "
                    f"(쿼터 {density_scan.get('achieved', 0)}/{density_scan.get('total', 7)})"
                )
                with st.expander(d_label, expanded=(_d_grade != "PASS")):
                    if density_scan.get("is_opening"):
                        st.caption(
                            "EP1~EP4는 독자가 장르를 판정하는 구간입니다. "
                            "강화 임계값(A29)을 적용합니다."
                        )
                    st.markdown(
                        format_wuxia_density_report(density_scan, ep_number=selected_ep)
                    )

                # ──── 세계 유형 · 판타지 수위 정합 (v2.9.0 — A33, 정적 검출) ────
                world_scan = scan_world_consistency(
                    current_ep, st.session_state.concept_card, ep_number=selected_ep,
                )
                w_label = (
                    "🌐 세계 정합 — ✅ 통과"
                    if world_scan["clean"]
                    else "🌐 세계 정합 — ⚠️ " + " / ".join(world_scan["flags"])
                )
                with st.expander(w_label, expanded=not world_scan["clean"]):
                    st.markdown(format_world_consistency_report(world_scan, ep_number=selected_ep))

                # ──── 서사 장치 연속성 (v2.10.0 — 사사 대장·그릇 각성, 정적 검출) ────
                dev_scan = scan_device_continuity(
                    current_ep, st.session_state.concept_card, ep_number=selected_ep,
                )
                if dev_scan.get("has_devices"):
                    _dv_label = (
                        "📐 서사 장치 연속성 — ✅ 통과" if dev_scan["clean"]
                        else "📐 서사 장치 연속성 — ⚠️ " + " / ".join(dev_scan["flags"])
                    )
                    with st.expander(_dv_label, expanded=not dev_scan["clean"]):
                        st.markdown(format_device_continuity_report(dev_scan, ep_number=selected_ep))

                # ──── 📏 최고의 무협 기준표 (v2.12.0 — 객관 판정, 점수 없음) ────
                _std_res = (st.session_state.standard_results or {}).get(selected_ep)
                _std_stale = bool(_std_res) and _std_res.get("text_sig") != standard_text_sig(current_ep)
                _bm_now = (st.session_state.benchmarks or {}).get(selected_ep) or {}
                _bm_res = (st.session_state.benchmark_results or {}).get(selected_ep)
                if not _std_res:
                    _std_label = "📏 최고의 무협 기준표 — 아직 판정 안 함"
                elif _std_stale:
                    _std_label = "📏 최고의 무협 기준표 — ⚠️ 본문이 바뀜, 다시 판정 필요"
                elif _std_res["verdict"] == "기준 충족":
                    _std_label = "📏 최고의 무협 기준표 — ✅ 기준 충족"
                else:
                    _std_label = (f"📏 최고의 무협 기준표 — ⚠️ {_std_res['verdict']} "
                                  f"({', '.join(_std_res.get('fail_ids') or [])})")
                with st.expander(_std_label, expanded=bool(_std_res) and _std_res["verdict"] != "기준 충족"):
                    st.caption(
                        "점수를 매기지 않습니다. 항목마다 충족 / 미달 / 누락만 판정합니다. "
                        "판정관(Sonnet)은 본문 문장을 그대로 인용하고, 엔진이 그 문장이 본문에 실제로 "
                        "있는지·위치가 맞는지 대조합니다. 필수 항목이 하나라도 미달·누락이면 기준 미달입니다."
                    )
                    _canon_txt = "\n\n".join(x for x in (
                        _effective_direction(),
                        build_world_bible_block(st.session_state.concept_card),
                    ) if x and x.strip())
                    _plot_now = st.session_state.episode_plots.get(selected_ep)

                    def _run_standard(_text):
                        _ph = _prev_ending(selected_ep, rating, 1000)       # v2.15.0
                        _dn = ledger_done_text(_ledger(), selected_ep)      # v2.15.0
                        _raw = call_claude(
                            build_standard_check_prompt(
                                _text, selected_ep, st.session_state.concept_card,
                                _plot_now, _canon_txt, prev_hook=_ph, done_text=_dn,
                            ),
                            max_tokens=MAX_TOKENS_ANALYSIS,
                            model=MODEL_SONNET,
                        )
                        return evaluate_episode_standard(
                            _text, selected_ep, safe_json(_raw),
                            st.session_state.concept_card, platform, _plot_now,
                            has_prev_hook=bool(_ph), has_ledger=bool(_dn),
                            hanja_terms=_hanja_terms(), prior_text=_prior_text(selected_ep, rating),   # v2.27.0
                        )

                    _sc1, _sc2 = st.columns(2)
                    with _sc1:
                        if st.button(f"📏 EP{selected_ep} 엔진 본문 판정", key=f"std_btn_{selected_ep}",
                                     width="stretch"):
                            with st.spinner("기준표 판정 중..."):
                                st.session_state.standard_results[selected_ep] = _run_standard(current_ep)
                            st.rerun()
                    with _sc2:
                        if st.button(f"📏 EP{selected_ep} 작가 원고(기준점) 판정", key=f"bm_btn_{selected_ep}",
                                     width="stretch", disabled=not _bm_now.get("text")):
                            with st.spinner("기준점 원고 판정 중..."):
                                st.session_state.benchmark_results[selected_ep] = _run_standard(_bm_now["text"])
                            st.rerun()
                    if not _bm_now:
                        st.caption("작가 원고를 위 📥 칸에서 '기준점으로 등록'하면 같은 기준으로 나란히 비교합니다.")

                    if _std_res and _bm_res:
                        _bm_map = {r["id"]: r for r in _bm_res.get("rows", [])}
                        _cmp = ["| 항목 | 구분 | 엔진 본문 | 작가 원고 |", "|---|---|---|---|"]
                        _behind = []
                        for _r in _std_res.get("rows", []):
                            _b = _bm_map.get(_r["id"], {})
                            _cmp.append(f"| {_r['id']} {_r['name']} | {_r['need']} | {_r['status']} | {_b.get('status', '—')} |")
                            if _b.get("status") == "충족" and _r["status"] in ("미달", "누락"):
                                _behind.append(f"{_r['id']} {_r['name']}")
                        st.markdown(f"**기준점 비교** — 엔진 {_std_res['verdict']} · 작가 원고 {_bm_res['verdict']}")
                        st.markdown("\n".join(_cmp))
                        if _behind:
                            st.warning("작가 원고는 충족했는데 엔진 본문이 못 미친 항목: " + ", ".join(_behind))
                        elif _std_res["verdict"] == "기준 충족":
                            st.success("엔진 본문이 작가 원고가 충족한 항목을 모두 충족했습니다.")
                    if _std_res:
                        st.markdown(format_standard_report(_std_res, ep_number=selected_ep))
                    if _bm_res:
                        with st.expander("작가 원고(기준점) 판정 상세", expanded=False):
                            st.markdown(format_standard_report(_bm_res, ep_number=selected_ep))

                    # v2.14.0: 이 회차 보정 · 보정 전 버전으로 되돌리기
                    _vc1, _vc2 = st.columns(2)
                    with _vc1:
                        if _std_res and _std_res.get("verdict") == "기준 미달" and not _std_stale:
                            if st.button(f"🛠 EP{selected_ep} 보정", key=f"fix_one_{selected_ep}",
                                         width="stretch"):
                                with st.spinner("보정 중 (재집필 · 위반 문장 교정 · 무협 분량 보강 · 재판정)..."):
                                    _fx = fix_episode_pipeline(selected_ep, rating, platform)
                                st.session_state.fix_log = [_fx]
                                st.rerun()
                    _vers = (st.session_state.episode_versions or {}).get(selected_ep) or []
                    with _vc2:
                        if _vers:
                            _vi = st.selectbox(
                                "보정 전 버전", list(range(len(_vers)))[::-1],
                                format_func=lambda i: f"{_vers[i]['at']} · {_vers[i]['chars']:,}자 · {_vers[i]['reason']}",
                                key=f"ver_pick_{selected_ep}", label_visibility="collapsed",
                            )
                            if st.button("↩ 이 버전으로 되돌리기", key=f"ver_back_{selected_ep}",
                                         width="stretch"):
                                _push_version(selected_ep, rating, "되돌리기 전")
                                _slot_v = st.session_state.episodes_19 if rating == "19금" else st.session_state.episodes_15
                                _slot_v[selected_ep] = _vers[_vi]["text"]
                                st.session_state.standard_results.pop(selected_ep, None)
                                autosave_project(f"EP{selected_ep} 되돌리기")
                                st.rerun()
                    _fl1 = [x for x in (st.session_state.get("fix_log") or []) if x.get("ep") == selected_ep]
                    if _fl1:
                        st.caption(f"마지막 보정: {_fl1[-1].get('before')} → {_fl1[-1].get('after')} · "
                                   f"{' · '.join(_fl1[-1].get('steps') or []) or _fl1[-1].get('error', '')}")

                # ──── 초식 일관성 검사 (v2.5.0 — 정적 검출, API 미사용) ────
                martial_scan = scan_martial_consistency(
                    current_ep,
                    st.session_state.martial_bible,
                    ep_number=selected_ep,
                )
                if martial_scan["clean"]:
                    m_label = "⚔️ 초식 일관성 — ✅ 통과"
                elif martial_scan["generic_hits"]:
                    m_label = (
                        f"⚔️ 초식 일관성 — 🚨 관용명 "
                        f"{len(martial_scan['generic_hits'])}종 검출 (A28 위반)"
                    )
                else:
                    m_label = (
                        f"⚔️ 초식 일관성 — ⚠️ {len(martial_scan['flags'])}건 경보"
                    )
                # A28 위반과 초식 0회는 조기 경보가 필요하므로 자동 펼침
                _m_expand = bool(martial_scan["generic_hits"]) or (
                    martial_scan["has_bible"] and martial_scan["art_mentions"] == 0
                )
                with st.expander(m_label, expanded=_m_expand):
                    if martial_scan["bible_used"]:
                        st.caption(
                            "이 회차에 등장한 작가 설정 초식: "
                            + ", ".join(
                                f"{u['term']}×{u['count']}"
                                for u in martial_scan["bible_used"][:10]
                            )
                        )
                    st.markdown(format_martial_scan_report(martial_scan, ep_number=selected_ep))

                # ──── 1020 타깃·장르 진단 (v2.3.0 — 정적 검출, API 미사용) ────
                _is_youth = is_youth_target(st.session_state.concept_card)
                youth_diag = diagnose_youth_target(
                    current_ep,
                    st.session_state.character_bible,
                    is_youth=_is_youth,
                    ep_number=selected_ep,
                )
                diag_label = (
                    "🎯 1020 타깃·장르 진단 — ✅ 통과"
                    if youth_diag["clean"]
                    else f"🎯 1020 타깃·장르 진단 — ⚠️ {len(youth_diag['issues'])}개 미달"
                )
                with st.expander(diag_label, expanded=(not youth_diag["clean"] and selected_ep <= 2)):
                    if not _is_youth:
                        st.caption("1020 타깃 공식(F4 학원·F3 시스템)이 아니므로 A25 기준은 적용하지 않습니다.")
                    st.markdown(format_youth_diagnosis_report(youth_diag, ep_number=selected_ep))

                # 검수 결과 표시
                if selected_ep in st.session_state.validation_results:
                    val_result = st.session_state.validation_results[selected_ep]
                    overall = val_result.get("overall", 0)
                    verdict = val_result.get("verdict", "?")
                    grade = val_result.get("grade", "?")

                    # 메트릭
                    col_m1, col_m2, col_m3 = st.columns(3)
                    with col_m1:
                        emoji = "🟢" if overall >= 75 else ("🟡" if overall >= 65 else "🔴")
                        st.metric(f"{emoji} 종합 점수", f"{overall}/100")
                    with col_m2:
                        st.metric("등급", grade)
                    with col_m3:
                        verdict_color = {"PASS": "🟢", "WARN": "🟡", "REDO": "🔴"}.get(verdict, "")
                        st.metric("판정", f"{verdict_color} {verdict}")

                    # 마크다운 리포트
                    with st.expander("📊 5축 세부 리포트", expanded=(verdict == "REDO")):
                        report = generate_material_usage_report(val_result, ep_number=selected_ep)
                        st.markdown(report)

                    # LLM 검수의 추가 정보
                    if val_result.get("_source") == "LLM":
                        if val_result.get("key_strengths"):
                            st.markdown("**💪 강점**")
                            for s in val_result["key_strengths"]:
                                st.markdown(f"- {s}")
                        if val_result.get("concrete_fixes"):
                            st.markdown("**🛠 구체적 수정 제안**")
                            for f in val_result["concrete_fixes"]:
                                st.markdown(f"- {f}")

                    # 재집필 버튼
                    if verdict == "REDO":
                        st.warning("⚠️ 재집필 권장 등급입니다.")
                        if st.button(
                            "⑤ 약점 보완 재집필 실행",
                            width="stretch",
                            key=f"redo_{selected_ep}",
                            type="primary",
                        ):
                            with st.spinner("약점 보완 재집필 중... (Opus 사용)"):
                                # v2.2.0: 문체 스캐너 검출 결과를 REDO 프롬프트에 주입
                                # v2.3.0: 1020 타깃·장르 진단 결과도 함께 주입
                                # v2.6.0: 장르 밀도 검출 결과를 최우선으로 주입
                                #   — 도입 4화의 장르 소실이 REDO의 1순위 교정 대상
                                redo_density = scan_wuxia_density(
                                    current_ep,
                                    ep_number=selected_ep,
                                    martial_bible=st.session_state.martial_bible,
                                    concept_card=st.session_state.concept_card,
                                )
                                redo_scan = scan_prose_style(current_ep, st.session_state.character_bible)
                                redo_parts = []
                                if redo_density.get("grade") != "PASS":
                                    redo_parts.append(
                                        format_wuxia_density_report(
                                            redo_density, ep_number=selected_ep
                                        )
                                    )
                                if not redo_scan["clean"]:
                                    redo_parts.append(
                                        format_prose_scan_report(redo_scan, ep_number=selected_ep)
                                    )
                                # v2.9.0: 세계 정합(A33) 검출 결과도 함께 주입
                                redo_world = scan_world_consistency(
                                    current_ep, st.session_state.concept_card, ep_number=selected_ep,
                                )
                                if not redo_world["clean"]:
                                    redo_parts.append(
                                        format_world_consistency_report(redo_world, ep_number=selected_ep)
                                    )
                                # v2.10.0: 서사 장치 연속성 검출 결과도 주입
                                redo_dev = scan_device_continuity(
                                    current_ep, st.session_state.concept_card, ep_number=selected_ep,
                                )
                                if redo_dev.get("has_devices") and not redo_dev["clean"]:
                                    redo_parts.append(
                                        format_device_continuity_report(redo_dev, ep_number=selected_ep)
                                    )
                                # v2.5.0: 초식 일관성 검출 결과도 함께 주입
                                redo_martial = scan_martial_consistency(
                                    current_ep,
                                    st.session_state.martial_bible,
                                    ep_number=selected_ep,
                                )
                                if not redo_martial["clean"]:
                                    redo_parts.append(
                                        format_martial_scan_report(
                                            redo_martial, ep_number=selected_ep
                                        )
                                    )
                                redo_diag = diagnose_youth_target(
                                    current_ep,
                                    st.session_state.character_bible,
                                    is_youth=is_youth_target(st.session_state.concept_card),
                                    ep_number=selected_ep,
                                )
                                if not redo_diag["clean"]:
                                    redo_parts.append(
                                        format_youth_diagnosis_report(redo_diag, ep_number=selected_ep)
                                    )
                                # v2.12.0: 기준표 미달·누락 항목 주입 (본문이 판정 후 그대로일 때만)
                                _std_r = (st.session_state.standard_results or {}).get(selected_ep)
                                if _std_r and _std_r.get("text_sig") == standard_text_sig(current_ep):
                                    _std_txt = format_standard_report(_std_r, ep_number=selected_ep, for_redo=True)
                                    if _std_txt:
                                        redo_parts.append(_std_txt)
                                redo_scan_report = "\n\n".join(redo_parts)
                                redo_text = call_claude_opus(
                                    build_episode_redo_prompt(
                                        current_ep,
                                        selected_ep,
                                        val_result,
                                        st.session_state.concept_card,
                                        json.dumps(st.session_state.character_bible, ensure_ascii=False),
                                        prose_scan_report=redo_scan_report,
                                        episode_plots=st.session_state.episode_plots,
                                        martial_bible=st.session_state.martial_bible,
                                    ),
                                    max_tokens=MAX_TOKENS_EPISODE,
                                )
                                if rating == "19금":
                                    st.session_state.episodes_19[selected_ep] = redo_text
                                else:
                                    st.session_state.episodes_15[selected_ep] = redo_text
                                autosave_project(f"EP{selected_ep} 재집필")   # v2.12.5
                                # 검수 결과 초기화 (재검수 유도)
                                if selected_ep in st.session_state.validation_results:
                                    del st.session_state.validation_results[selected_ep]
                                st.success(f"✅ EP{selected_ep} 재집필 완료 ({len(redo_text)}자)")
                                st.rerun()

                # 25화 누적 대시보드 (val_count >= 5 시점부터 표시)
                val_count = len(st.session_state.validation_results)
                if val_count >= 5:
                    with st.expander(
                        f"📈 누적 검수 대시보드 ({val_count}/25화)",
                        expanded=(val_count >= 25 and not st.session_state.post_25_decided),
                    ):
                        history = list(st.session_state.validation_results.values())
                        summary = summarize_cumulative_25(history, total_eps=len(target_arc) if target_arc else 50)

                        col_d1, col_d2, col_d3 = st.columns(3)
                        with col_d1:
                            st.metric("검수 회차 수", summary["n_episodes"])
                        with col_d2:
                            st.metric("평균 종합 점수", f"{summary['avg_overall']:.1f}")
                        with col_d3:
                            cum_pass = VALIDATION_THRESHOLDS["cumulative_pass"]
                            status = "✅ 통과" if summary["avg_overall"] >= cum_pass else "⚠️ 미달"
                            st.metric("누적 합격선", f"{cum_pass}/{status}")

                        st.markdown("**축별 평균 점수**")
                        for axis, avg in summary["axis_avgs"].items():
                            weight = WUXIA_VALIDATION_WEIGHTS.get(axis, 0)
                            emoji = "🟢" if avg >= 75 else ("🟡" if avg >= 65 else "🔴")
                            st.markdown(f"- {emoji} {axis} (가중치 {int(weight*100)}%): **{avg:.1f}점**")

                        if summary["frequent_missing"]:
                            st.markdown("**자주 누락되는 재료**")
                            for m, cnt in summary["frequent_missing"]:
                                st.caption(f"- {m} ({cnt}회 누락)")

                        st.markdown("**📋 권장 사항**")
                        st.info(summary["recommendation"])

                        # 26화 이후 모드 결정 (25화 도달 후)
                        if val_count >= 25 and not st.session_state.post_25_decided:
                            st.markdown("---")
                            st.markdown("### 🎯 26화 이후 검수 모드 결정")
                            col_post1, col_post2, col_post3 = st.columns(3)
                            with col_post1:
                                if st.button("🤖 전체 자동 모드", width="stretch", key="post25_auto"):
                                    st.session_state.validation_mode = "all_auto"
                                    st.session_state.post_25_decided = True
                                    st.success("✅ 전체 자동 검수 모드로 전환")
                                    st.rerun()
                            with col_post2:
                                if st.button("⚡ 전환점만 자동", width="stretch", key="post25_trans"):
                                    st.session_state.validation_mode = "transition_only"
                                    st.session_state.post_25_decided = True
                                    st.success("✅ 전환점 자동 검수 모드로 전환")
                                    st.rerun()
                            with col_post3:
                                if st.button("✋ 수동 검수만", width="stretch", key="post25_manual"):
                                    st.session_state.validation_mode = "all_manual"
                                    st.session_state.post_25_decided = True
                                    st.success("✅ 수동 검수 모드로 전환")
                                    st.rerun()

                # ──── ⑥⑦ 마무리 · 요약과 저장 (v2.7.1) ────
                # 종전에는 본문 상단에 있었다. 검수를 통과하지 않은 원고로
                # 요약을 뜨면 그 요약이 다음 회차 플롯의 재료로 흘러가고,
                # DOCX도 검수 전 원고가 내려간다. 두 작업을 맨 뒤로 옮긴다.
                st.markdown(
                    '<div class="sub-tab-header">⑥⑦ 마무리 · 요약과 저장</div>',
                    unsafe_allow_html=True,
                )
                st.caption(
                    "검수를 통과한 확정본에서 실행합니다. "
                    "⑥ 회차 요약은 다음 회차 플롯의 재료로 들어갑니다."
                )

                col_fin1, col_fin2 = st.columns(2)
                with col_fin1:
                    _summ_done = bool(st.session_state.episode_summaries.get(selected_ep))
                    if st.button(
                        "⑥ 회차 요약 (완료 · 다시 실행)" if _summ_done else "⑥ 회차 요약",
                        width="stretch",
                        key=f"summarize_{selected_ep}",
                    ):
                        with st.spinner("요약 중..."):
                            summary = call_claude(
                                build_episode_summary_prompt(current_ep, selected_ep),
                                max_tokens=MAX_TOKENS_SMALL,
                            )
                            st.session_state.episode_summaries[selected_ep] = summary
                            _extract_ledger(selected_ep, current_ep)   # v2.15.0 연속성 대장
                            st.success("✅ 요약 완료")
                            st.rerun()

                with col_fin2:
                    # DOCX 다운로드
                    try:
                        # rating 파라미터: "19" / "15" 형식 (docx_builder 규약)
                        rating_code = "19" if rating == "19금" else "15"
                        docx_bytes = build_episode_docx(
                            current_ep,
                            selected_ep,
                            concept=st.session_state.concept_card,
                            rating=rating_code,
                            platform=platform,
                        )
                        title = st.session_state.concept_card.get("title", "wuxia")
                        safe_title = re.sub(r"[^\w\-]", "_", title)
                        st.download_button(
                            "⑦ DOCX 다운로드",
                            data=docx_bytes,
                            file_name=f"{safe_title}_EP{selected_ep:03d}_{rating}_{datetime.now().strftime('%Y%m%d_%H%M')}.docx",
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            width="stretch",
                        )
                    except Exception as e:
                        st.caption(f"DOCX 생성 실패: {e}")

                if st.session_state.episode_summaries.get(selected_ep):
                    with st.expander(f"📝 EP{selected_ep} 요약 보기", expanded=False):
                        st.markdown(st.session_state.episode_summaries[selected_ep])

                # ──── 보조 도구 (v2.7.1 — 번호 순서와 무관한 선택 작업) ────
                st.markdown(
                    '<div class="sub-tab-header">🧰 보조 도구 (선택 · 순서 무관)</div>',
                    unsafe_allow_html=True,
                )
                st.caption("①~⑦ 진행에는 필요하지 않습니다. 필요할 때만 사용합니다.")

                col_ex1, col_ex2 = st.columns(2)
                with col_ex1:
                    if rating == "19금":
                        if st.button(
                            "🔄 15금 변환",
                            width="stretch",
                            key=f"convert15_{selected_ep}",
                        ):
                            with st.spinner("변환 중..."):
                                converted = call_claude(
                                    build_rating_convert_prompt(current_ep),
                                    max_tokens=MAX_TOKENS_EPISODE,
                                )
                                st.session_state.episodes_15[selected_ep] = converted
                                st.success("✅ 15금 변환 완료")
                                st.rerun()
                    else:
                        st.button(
                            "🔄 15금 변환",
                            width="stretch",
                            disabled=True,
                            key=f"convert15_off_{selected_ep}",
                        )
                        st.caption("19금으로 집필한 회차에서만 사용합니다.")

                with col_ex2:
                    if st.button(
                        "🔍 품질 체크 (구버전)",
                        width="stretch",
                        key=f"quality_{selected_ep}",
                    ):
                        with st.spinner("분석 중..."):
                            raw = call_claude(
                                build_quality_check_prompt(
                                    current_ep,
                                    selected_ep,
                                    json.dumps(st.session_state.character_bible, ensure_ascii=False),
                                    json.dumps(st.session_state.concept_card, ensure_ascii=False),
                                ),
                                max_tokens=MAX_TOKENS_ANALYSIS,
                            )
                            parsed = safe_json(raw)
                            if parsed:
                                st.session_state.quality_reports[selected_ep] = parsed
                                st.success("✅ 품질 체크 완료")
                                st.rerun()
                    st.caption("③④ 5축 검수와 기능이 겹칩니다.")

                # 품질 리포트 (구버전 품질 체크 결과)
                if selected_ep in st.session_state.quality_reports:
                    with st.expander("🔍 품질 리포트", expanded=False):
                        qr = st.session_state.quality_reports[selected_ep]
                        score = qr.get("overall_score", 0)
                        st.metric("종합 점수", f"{score}/100")
                        for item in qr.get("items", []):
                            status = item.get("status", "")
                            emoji = {"pass": "✅", "warning": "⚠️", "fail": "❌"}.get(status, "•")
                            st.markdown(
                                f"{emoji} **{item.get('category')}** · {item.get('item')}: {item.get('issue', '')}"
                            )

                # 독자 시뮬레이터
                with st.expander("👥 독자 시뮬레이터 (선택)", expanded=False):
                    persona_choice = st.selectbox(
                        "페르소나",
                        list(READER_PERSONAS.keys()),
                        format_func=lambda k: READER_PERSONAS[k]["label"],
                    )
                    if st.button("독자 피드백 받기", key=f"sim_{selected_ep}"):
                        with st.spinner("독자 시뮬레이션 중..."):
                            feedback = call_claude(
                                build_reader_simulation_prompt(
                                    current_ep, persona_choice,
                                    st.session_state.concept_card.get("genre", ""),
                                ),
                                max_tokens=MAX_TOKENS_SMALL,
                            )
                            st.markdown(feedback)

            # ──── v2.14.3: 📦 원고 저장은 모든 단계가 끝난 뒤 — STEP 3 맨 아래 ────
            st.markdown("---")
            st.markdown('<div class="sub-tab-header">📦 마무리 · 원고 저장</div>', unsafe_allow_html=True)
            with st.expander("📦 묶음 저장 — 5화·10화 단위 원고 DOCX + 백업 JSON",
                             expanded=bool(_pending_blocks)):
                _unit = st.radio("묶음 단위", [5, 10], horizontal=True,
                                 index=0 if _bundle_unit_now == 5 else 1,
                                 format_func=lambda u: f"{u}화", key="bundle_unit")
                if _unit != _bundle_unit_now:
                    st.session_state.bundle_unit_val = _unit
                    st.rerun()
                if not _complete_blocks:
                    st.caption(f"아직 완성된 {_unit}화 묶음이 없습니다 ({rating} 본문 {len(_done_eps)}화).")
                else:
                    _blk_i = st.selectbox(
                        "묶음", list(range(len(_complete_blocks))),
                        index=len(_complete_blocks) - 1,
                        format_func=lambda i: (f"EP{_complete_blocks[i][0]}~EP{_complete_blocks[i][1]}"
                                               + ("  · 받음" if f"{rating}:{_complete_blocks[i][0]}-{_complete_blocks[i][1]}" in _got
                                                  else "  · 아직 안 받음")),
                        key="bundle_pick",
                    )
                    _bs, _be = _complete_blocks[_blk_i]
                    _btitle = re.sub(r"[^\w\-]", "_", (st.session_state.concept_card or {}).get("title", "wuxia"))[:40]
                    _bkey = f"{rating}:{_bs}-{_be}"
                    _dc1, _dc2 = st.columns(2)
                    with _dc1:
                        try:
                            _bdocx = build_season_docx(
                                {e: _slot_now[e] for e in range(_bs, _be + 1) if e in _slot_now},
                                st.session_state.concept_card,
                                rating="19" if rating == "19금" else "15",
                                platform=platform,
                            )
                            if st.download_button(
                                f"📄 EP{_bs}~EP{_be} 원고 DOCX", data=_bdocx,
                                file_name=f"{_btitle}_EP{_bs:03d}-{_be:03d}_{rating}_원고_{datetime.now().strftime('%Y%m%d_%H%M')}.docx",
                                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                                width="stretch", key=f"bundle_docx_{_bkey}",
                            ):
                                st.session_state.bundle_downloaded = sorted(_got | {_bkey})
                        except Exception as _ex:
                            st.caption(f"DOCX 생성 실패: {_ex}")
                    with _dc2:
                        if st.download_button(
                            f"💾 EP{_be} 시점 백업 JSON",
                            data=json.dumps(build_project_snapshot(), ensure_ascii=False, indent=2).encode("utf-8"),
                            file_name=f"{_btitle}_EP{_be:03d}_백업_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
                            mime="application/json", width="stretch", key=f"bundle_json_{_bkey}",
                            on_click=_mark_backup,
                        ):
                            st.session_state.bundle_downloaded = sorted(_got | {_bkey})
                    st.caption("백업 JSON은 지금까지의 프로젝트 전체입니다. 💾 프로젝트 불러오기로 올리면 이 시점부터 이어서 씁니다.")


# ══════════════════════════════════════════════
# Sidebar (버전 정보 + 통계)
# ══════════════════════════════════════════════
with st.sidebar:
    st.markdown("### 👖 WUXIA ENGINE")
    st.markdown(f'<span class="version-badge">{ENGINE_VERSION}</span>', unsafe_allow_html=True)
    st.markdown(f"**Build:** {ENGINE_BUILD_DATE}")
    st.markdown("---")

    st.markdown("#### 📊 작업 현황")
    if st.session_state.concept_card:
        st.markdown(f"✅ 컨셉: {st.session_state.concept_card.get('title', '')[:20]}")
    else:
        st.markdown("⬜ 컨셉 미생성")

    if st.session_state.core_arc:
        st.markdown(f"✅ Core Arc: {len(st.session_state.core_arc)}화")
    else:
        st.markdown("⬜ Core Arc 미생성")

    if st.session_state.character_bible:
        st.markdown(f"✅ 캐릭터 바이블")
    else:
        st.markdown("⬜ 캐릭터 미생성")

    ep19_count = len(st.session_state.episodes_19)
    ep15_count = len(st.session_state.episodes_15)
    st.markdown(f"✍️ 집필: 19금 {ep19_count}화 / 15금 {ep15_count}화")

    # v2.0 자가 검수 현황
    val_count = len(st.session_state.validation_results)
    if val_count > 0:
        avg = sum(v.get("overall", 0) for v in st.session_state.validation_results.values()) / val_count
        st.markdown(f"🔬 검수: {val_count}화 (평균 {avg:.1f}점)")

    if st.session_state.wuxia_idea_seed_data:
        st.markdown("🌱 IdeaSeed 로딩됨")

    st.markdown("---")
    st.markdown("#### ⚙️ v2.0 시스템")
    st.markdown(f"- 공식: {len(WUXIA_FORMULAS)}개")
    st.markdown(f"- 주인공 유형: {len(PROTAGONIST_TYPES)}개 (+ subtype)")
    st.markdown(f"- 인물 역할: {len(WUXIA_CHARACTER_ROLES)}개 ⭐ NEW")
    st.markdown(f"- 마음 흐름: {len(WUXIA_HERO_MIND_FLOW.get('stages', []))}단계 ⭐ NEW")
    st.markdown(f"- 직업 팩: {len(PROFESSION_PACK)}개")
    st.markdown(f"- 모티프: {len(NARRATIVE_MOTIFS)}개")
    st.markdown(f"- 독자 페르소나: {len(READER_PERSONAS)}개")

    st.markdown("---")
    st.markdown("#### 🔬 자가 검수 (5축)")
    for axis, weight in WUXIA_VALIDATION_WEIGHTS.items():
        st.caption(f"- {axis}: {int(weight*100)}%")

    st.markdown("---")
    st.caption("© 2026 BLUE JEANS PICTURES")

# ──── v2.12.5: 화면 갱신 끝에 자동 저장 (바뀐 내용이 있을 때만) ────
autosave_project("화면 갱신")
_as_last = st.session_state.get("_autosave_last")
if _as_last:
    st.sidebar.caption(f"🕘 자동 저장 {_as_last['at']} · {_as_last['reason']}")
