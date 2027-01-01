# 민호네 난리법석 (Minho Mayhem)

대사 없는 약 25초짜리 스타일라이즈드 3D 가족 소동 애니메이션 릴스 시리즈예요. 인스타그램 계정 **@minho.mayhem.toons** (https://www.instagram.com/minho.mayhem.toons/) 에서 매일 10:00 KST에 한 편씩 올려요. 등장인물은 모두 오리지널 캐릭터예요: 3~4살 남자아이 **민호**, 엄마 **지원**, 웰시코기 **보리**, 그리고 매 편 장면 속에 숨어 있는 흰 고양이 **모찌**.

이 저장소는 **다른 계정의 AI 에이전트가 이 저장소만 보고 운영을 이어받을 수 있도록** 작업 자료 전체를 모아 둔 곳이에요.

## 처음이라면
1. **[HANDOFF.md](HANDOFF.md)** 를 먼저 끝까지 읽으세요. 현재 상태, 소유자(정민 님) 규칙, 매일 루틴, 제작 방법, 검수 기준, 성장 분석, 다음 할 일이 모두 들어 있어요.
2. [docs/insights.md](docs/insights.md) 의 마지막 기록을 보고 최근 운영 상황을 확인하세요.
3. 예비 영상 순서는 [ops/reserve_queue.json](ops/reserve_queue.json) 에 있어요.

## 폴더 안내
| 위치 | 내용 |
|---|---|
| [HANDOFF.md](HANDOFF.md) | 인수인계 문서 (가장 먼저 읽을 것) |
| `docs/` | 시리즈 바이블(`bible_ep1.md`), 세계관(`world_bible.md`), 비주얼 기준·프롬프트 템플릿(`quality_standard.md`), 장르·피어 분석(`genre_analysis.md`), 운영 일지(`insights.md`), EP20~25 생성 가이드(`reserve_prep_GENERATION_GUIDE.md`), 매일 루틴 설명(`routines_readme.md`) |
| `episodes/ep01` ~ `episodes/ep25` | 편별 자료: `prompts/`(시작 이미지·영상 프롬프트), `script_final.md`(대본), `upload_package.md`(캡션·고정 댓글), `assets/`(시작 이미지 `*_start.jpg`, `assemble.sh`, `make_sound.py`), `contact_sheet.jpg`(1fps 검수 시트), `frames/`(검수용 프레임) |
| `refs/` | 캐릭터 기준 레퍼런스(`ep01_refs/` 민호·지원, `bori_sheet.jpg`), 거실 클린 플레이트, 스타일 레퍼런스 프롬프트, 채널 소개글 |
| `ops/` | 예비 영상 대기열(`reserve_queue.json`), 다음 게시 패키지(`next_reel/`), EP20~25 대본·프롬프트 생성 스크립트(`reserve_prep/`), 인스타 조작용 Playwright 스크립트 예시(`instagram_scripts/`) |
| `minho_epNN_caption.md` | 저장소 루트의 편별 캡션 파일 (기존 공유 형식) |
| [Releases: videos](https://github.com/kjmrlawjdals/minho-mayhem-videos/releases/tag/videos) | 완성 영상 `minho_ep01.mp4` ~ `minho_ep25.mp4`. 주소 형식: `https://github.com/kjmrlawjdals/minho-mayhem-videos/releases/download/videos/minho_epNN.mp4` |

영상(mp4)과 소리(wav)는 git에 넣지 않고(`.gitignore`) 릴리스 자산으로만 공유해요. 문서 속 경로는 모두 저장소 루트 기준이에요. 예전 작업 기록에 나오는 `/workspace/minho-series/epNN/...` 는 이 저장소의 `episodes/epNN/...` 에 해당해요.

## 꼭 지킬 것 (요약, 자세한 내용은 HANDOFF.md)
- 인스타그램 **minho.mayhem.toons 계정만** 다뤄요. 다른 계정·설정·보안 옵션은 건드리지 않아요. 유튜브는 2026-12-24부터 중단했어요.
- 매일 10:00 KST 게시, 원본 비율, AI 라벨 ON, 페이스북 공유 OFF. 완성된 예비 영상을 항상 1편 이상 둬요.
- 댓글·답글은 사람처럼 짧고 자연스럽게, **이모지 없이**. 보고할 때는 남긴 댓글을 계정·게시물과 함께 원문 그대로 적어요.
- 게시는 정민 님이 허락한 범위 안에서만 해요.

Instagram: https://www.instagram.com/minho.mayhem.toons/
