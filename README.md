# DF Data First 홈페이지

https://www.dfisdatafirst.com 의 소스입니다. GitHub Pages가 `main` 브랜치 루트를 그대로 배포합니다.

## 구조

| 경로 | 내용 | 수정 방법 |
|---|---|---|
| `_src/build.py` | 8개 페이지(HTML)의 원본. 메뉴·하단 정보·페이지 제목·애널리틱스 태그 포함 | **여기를 고친 뒤 다시 생성** |
| `*.html` (루트) | `build.py`가 만든 결과물 | 직접 고치지 않기 (다시 생성하면 덮어써짐) |
| `assets/style.css` | 디자인 | 직접 수정 |
| `assets/site.js` | 탭·슬라이드·크게 보기 등 동작 | 직접 수정 |
| `img/` | 이미지 (`img/slides/`는 프로젝트 발표 슬라이드) | 파일 교체·추가 |
| `CNAME` | 커스텀 도메인 `www.dfisdatafirst.com` | 건드리지 않기 |

`_`로 시작하는 폴더와 이 README는 사이트에 올라가지 않습니다(`_config.yml`). 저장소를 여는 사람에게만 보입니다.

## 수정 순서

1. 문구·구조 변경은 `_src/build.py`에서 고칩니다. 디자인·동작은 `assets/`의 파일을 직접 고칩니다.
2. 저장소 루트에서 `python3 _src/build.py` 실행 → 루트의 HTML 8개가 다시 만들어집니다.
3. `assets/style.css`나 `assets/site.js`를 바꿨다면 `build.py`의 `style.css?v=5`, `site.js?v=5` 숫자를 올려 캐시를 갱신합니다.
4. 커밋 작성자는 `DF Data First <df-datafirst@users.noreply.github.com>`로 하고 `main`에 push → 1~2분 뒤 반영됩니다.

## 참고

- Google Analytics 측정 ID: `G-B2XD9648JP` (`build.py`의 `<head>`에 들어 있음)
- 동아리 페이지 탭은 `#overview`, `#session`, `#study`, `#seminar-contest`, `#awards`, `#rules` 주소로 바로 열 수 있습니다.
- 개인 연락처, 성적 등 개인정보는 사이트에 올리지 않습니다.
