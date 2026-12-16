# Keewon Seo

https://keewon.github.io/

## 글 쓰기

```
./_scripts/new.py 게임 "Hollow Knight"         # writings/_posts/2026-12-16-hollow-knight.md
./_scripts/new.py 꿈 -d 2026-12-01             # 꿈은 제목 생략 가능, 날짜 지정
./_scripts/new.py 게임,잡담 "제목"              # 태그 여러 개
```

만들어진 파일에 내용을 쓰고 커밋, 푸시하면 `/writings/` 목록에 날짜순으로 나온다.

- 날짜는 파일 이름, 제목은 파일 안의 `title` 을 따른다.
- 태그는 파일 안의 `tags: [게임, 잡담]`. 스크립트가 받는 태그는 `_scripts/new.py` 의 `TAGS` 에 있다.
- `platform`, `rating` 은 비워두면 표시되지 않는다.
- 사진은 `writings/img/` 에 두고 `![](/writings/img/파일명.jpg)` 처럼 절대경로로 넣는다.
