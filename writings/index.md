# Writings

{% comment %}
_posts 의 글은 연도별, 최신순으로 자동으로 나온다. 태그 줄도 글에 달린 태그에서
자동으로 만든다. 태그를 누르면 주소 뒤에 #태그 가 붙고 아래 스크립트가 거른다.
{% endcomment %}
{% assign posts = site.categories.writings %}
{% assign tags = posts | map: "tags" | join: "|" | split: "|" | uniq | sort %}
{% assign years = posts | group_by_exp: "post", "post.date | date: '%Y'" %}
<p class="tags" id="tags">
<a class="tag" href="#">전체</a>
{% for tag in tags %}{% if tag != "" %}<a class="tag" href="#{{ tag | url_encode }}">#{{ tag | escape }}</a>
{% endif %}{% endfor %}</p>
{% for year in years %}
<div class="year">
<h2>{{ year.name }}</h2>
<ul>
{% for post in year.items %}
<li data-tags="{{ post.tags | join: '|' | escape }}"><a href="{{ post.url }}">{{ post.title | escape }}</a> - {{ post.date | date: "%Y-%m-%d" }}{% if post.rating %} · {{ post.rating | escape }}{% endif %}{% for tag in post.tags %} <a class="tag" href="#{{ tag | url_encode }}">#{{ tag | escape }}</a>{% endfor %}</li>
{% endfor %}
</ul>
</div>
{% endfor %}

<div class="year" markdown="1">
## 그 밖에
 - [괴도-펭귄 교과서 도난 사건](/books/thief-penguin) - 2025
 - [아빠와 딸 (2021)](IMG_5185.JPG) - 2021-12
</div>

<script>
(function () {
  function apply() {
    var tag = "";
    // url_encode 는 공백을 + 로 바꾼다
    try { tag = decodeURIComponent(location.hash.slice(1).replace(/\+/g, " ")); } catch (e) {}
    var known = false;
    document.querySelectorAll("#tags .tag").forEach(function (a) {
      var on = a.textContent === "#" + tag;
      known = known || on;
      a.classList.toggle("on", on);
    });
    if (!known) {
      tag = "";
      document.querySelector("#tags .tag").classList.add("on");
    }
    document.querySelectorAll(".year").forEach(function (year) {
      var shown = 0;
      year.querySelectorAll("li").forEach(function (li) {
        li.hidden = tag !== "" && (li.dataset.tags || "").split("|").indexOf(tag) < 0;
        if (!li.hidden) shown++;
      });
      year.hidden = shown === 0;
    });
  }
  window.addEventListener("hashchange", apply);
  apply();
})();
</script>
