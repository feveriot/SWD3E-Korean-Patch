# 헌원검 3 외전 천지흔 軒轅劍參外傳 天之痕 — 한국어 패치

헌원검 3 외전 천지흔(軒轅劍參外傳 天之痕, Xuan-Yuan Sword: The Scar of Sky) Steam판 비공식 한국어 패치.
Steam: https://store.steampowered.com/app/1638220/
중문 번체 원문 기준 번역, 중국 무협풍 문체.

## 받기·설치
1. [Releases](../../releases)에서 `SWD3E_KoreanPatch_v*.zip`을 받습니다.
2. 게임을 끄고 zip을 게임 폴더(`swd3e.exe`가 있는 곳, 예: `...\steamapps\common\SWD3E`)에 풉니다.
3. `KoreanPatch_Install.bat` 실행 (원본은 `KoreanPatch\backup`에 자동 보관)
4. 게임 실행. 게임 언어가 번체·간체 어느 쪽이어도 한글로 나옵니다. 새 게임으로 시작을 권합니다.

제거: `KoreanPatch_Uninstall.bat` (또는 Steam '게임 파일 무결성 확인')

## 진행 상황
- 대사 9,794줄 전체 번역 (talk1~4)
- 인물·아이템·술법 이름 925개, 아이템 설명 710개 (mon)
- 메뉴·전투·상점·설정 문자열 (StringDB, 번체·간체 모드 공통)
- 지명 555개 (저장/불러오기 화면, 한자음 표기)
- 물품·호가·술법 설명줄 650개 (maps.dat 18구역)
- 메뉴 버튼·탭 그림 글자 69장
- 미완: 메뉴 상단 탭(all_sys.tsw 내장 그림), 전투 중 대사(figtalk.dat), 임무 목록(maps.dat 6구역), 동영상 속 글자

## 게임 안 편의 기능 (키를 누르면 설정이 화면에 약 3초 표시)
| 키 | 기능 |
|---|---|
| F6 | 필드 전투 조우율: 보통 → 4배 → 1/2 → 없음 |
| F7 | 전투 획득 은냥: 보통 → 2배 → 4배 |
| F9 | 게임 속도(이동·전투·연출): 보통 → 2배 → 4배 |
| F10 | 전투 획득 경험치: 보통 → 2배 → 4배 |

- F8은 게임 원래의 일시정지 키
- 설정은 저장되지 않음(실행할 때마다 보통)
- 게임 속도 4배를 위해 수직동기를 끔(화면 찢어짐이 보일 수 있음)
- 그 밖에: 시작 로고 생략, 대사 즉시 표시, WASD 이동

## 방식
- 대사 스크립트(talk*.dat)는 실행 파일의 해석기를 분석해 만든 해독·재조립기(`tools/swd3e_script.py`)로 번역문 길이에 맞춰 점프 주소를 다시 계산
- 한글은 게임에서 쓰이지 않는 Big5 한자 코드 6,572개에 배정(`translation/hangul_big5_map.json`)하고 글꼴을 Noto Sans CJK(SIL OFL 1.1)로 교체
- 편의 기능은 `swd3e.exe`에 새 섹션을 붙여 구현(`tools/build_exe.py`)

## 저장소 구성
- `translation/` 번역 정본(TSV), 메뉴 문자열, 용어집, 한글 코드 배정표
- `tools/` 빌드 스크립트 (게임 원본 파일 필요, 작업 폴더 `SWD3E_Korean_Localization` 구조 기준: 03_원문=translation의 TSV, 04_번역=translation의 txt·md)
- `installer/` 설치·제거 스크립트와 배포용 안내문
- `docs/WORKLOG.md` 작업 기록

게임 원본 데이터와 빌드 결과물(.dat, .exe, 이미지, 글꼴)은 저장소에 넣지 않았습니다.
비공식 팬 번역입니다. 원작 권리는 SOFTSTAR ENTERTAINMENT INC.에 있습니다.
