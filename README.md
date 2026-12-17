# Keewon Seo

https://keewon.github.io/

## Writings 에 글 넣기

1. 글 파일을 만든다.

   ```
   ./_scripts/new.py 게임 "Hollow Knight"
   ./_scripts/new.py 꿈                           # 꿈은 제목 생략 가능
   ./_scripts/new.py 소설 "제목" -d 2008-05-01    # 옛날 글은 날짜 지정 (기본: 오늘)
   ./_scripts/new.py 게임,잡담 "제목"             # 태그 여러 개
   ```

2. `writings/_posts/` 에 생긴 파일을 열어 두 번째 `---` 아래에 내용을 쓴다 (Markdown).

   ```
   ---
   title: "Hollow Knight"
   tags: [게임]
   platform: Switch
   rating: 4/5
   ---

   여기에 내용
   ```

3. 커밋하고 푸시한다. 1분쯤 뒤 [/writings/](https://keewon.github.io/writings/) 목록에 자동으로 나온다.

   ```
   git add writings
   git commit -m "writings: Hollow Knight"
   git push
   ```

### 참고

- **날짜**는 파일 이름을 따른다. 파일 이름을 바꾸면 글 주소도 바뀐다. 미래 날짜의 글은 나오지 않는다.
- **제목**은 `title` 을 고치면 바뀐다.
- **태그**는 `tags` 를 고치면 바뀐다. 스크립트에서 쓸 새 태그는 `_scripts/new.py` 의 `TAGS` 에 추가한다.
- **platform, rating** 은 게임 글에만 생기고, 비워두면 표시되지 않는다.
- **사진**은 `writings/img/` 에 두고 `![](/writings/img/파일명.jpg)` 처럼 절대경로로 넣는다.
- 저장소가 공개이므로 쓰다 만 글도 푸시하면 보인다.

## Favorites 에 작품 넣기

`favorites/index.md` 에 한 줄씩 추가하고 커밋, 푸시한다. 저자, 감상, 글 링크는 생략할 수 있다.

```
 - 제목 - 만든 사람 · 한 줄 감상 · [글](/writings/날짜-제목/)
```

## Dad Jokes 에 조크 넣기

`jokes/index.md` 목록 맨 위에 한 줄 추가하고 커밋, 푸시한다. 만든 사람은 내가 아닐 때만 적는다.

```
 - 조크 · 만든 사람
```
