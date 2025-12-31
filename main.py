<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>오늘의 운세 · 감정별 한마디</title>

<style>
  body{
    margin:0;
    padding:40px 20px;
    font-family: "Noto Sans KR", sans-serif;
    background:#fff7f0;
    display:flex;
    flex-direction:column;
    align-items:center;
  }

  h1{ margin:0 0 20px; font-size:26px; }

  .bubble{
    background:white;
    padding:24px;
    border-radius:14px;
    font-size:20px;
    font-weight:700;
    width:90%;
    max-width:520px;
    text-align:center;
    box-shadow:0 8px 20px rgba(0,0,0,0.06);
    min-height:80px;
    margin-bottom:30px;
  }

  .feel-wrap{
    margin-top:10px;
    display:flex;
    flex-wrap:wrap;
    gap:10px;
    justify-content:center;
    width:100%;
    max-width:600px;
  }

  .feel-btn{
    cursor:pointer;
    background:white;
    padding:10px 14px;
    border-radius:10px;
    border:2px solid #ff6b6b;
    font-size:16px;
    font-weight:700;
    transition:0.15s;
  }

  .feel-btn:hover{
    background:#ff6b6b;
    color:white;
  }

  .fortune-title{
    font-size:22px;
    margin-top:30px;
    font-weight:800;
  }

</style>
</head>
<body>

<h1>오늘의 운세 · 감정별 한마디</h1>

<div id="bubble" class="bubble">감정을 클릭하면 오늘의 메시지가 나타납니다.</div>

<div class="feel-wrap">
  <button class="feel-btn" data-feel="good">😊 기분 좋음</button>
  <button class="feel-btn" data-feel="sad">😢 우울함</button>
  <button class="feel-btn" data-feel="angry">😡 화남</button>
  <button class="feel-btn" data-feel="calm">😌 안정됨</button>
  <button class="feel-btn" data-feel="anxious">😰 불안함</button>
  <button class="feel-btn" data-feel="focus">🎯 집중하고 싶음</button>
  <button class="feel-btn" data-feel="confident">💪 자신감 필요</button>
  <button class="feel-btn" data-feel="thinking">🤔 고민 중</button>
</div>

<!-- 오늘의 운세 -->
<div class="fortune-title">🔮 오늘의 운세</div>
<div class="bubble" id="fortuneBox">로딩 중...</div>

<script>
/* =============================
   감정별 문구
============================= */
const FEEL_QUOTES = {
  good: [
    "오늘의 너는 이미 절반은 성공했다.",
    "기분 좋은 에너지가 더 큰 행운을 데려온다!",
    "네가 웃는 만큼 좋은 일이 따라온다."
  ],
  sad: [
    "지금의 슬픔도 너를 더 강하게 만든다.",
    "괜찮아. 힘든 날도 결국 지나간다.",
    "너는 생각보다 훨씬 잘하고 있어."
  ],
  angry: [
    "잠시 숨을 고르면, 더 나은 판단이 보인다.",
    "화를 이기면 상황도 따라온다.",
    "너의 에너지를 더 중요한 곳에 써봐."
  ],
  calm: [
    "오늘의 평온함이 큰 행운의 시작이다.",
    "마음이 편안할수록 좋은 흐름이 온다.",
    "지금의 안정됨을 믿어도 좋아."
  ],
  anxious: [
    "불안함은 변화의 신호일 뿐이야.",
    "조금만 천천히 해도 괜찮다.",
    "네가 걱정하는 것 대부분은 일어나지 않는다."
  ],
  focus: [
    "지금 집중하면 너는 남들과 다른 결과를 만든다.",
    "짧은 몰입이 큰 성과를 만든다.",
    "너의 집중력은 오늘 최고조다."
  ],
  confident: [
    "너는 할 수 있어. 이미 준비된 사람이다.",
    "자신감을 가지면 일이 술술 풀린다.",
    "네가 생각하는 것보다 훨씬 강한 사람이다."
  ],
  thinking: [
    "정답은 이미 네 안에 있다. 조금만 더 생각해봐.",
    "좋은 결론이 너를 기다리고 있다.",
    "고민하는 과정도 너를 성장시키고 있다."
  ]
};

/* =============================
   오늘의 운세
============================= */
const FORTUNES = [
  "오늘은 좋은 소식이 들어올 가능성이 높다!",
  "조용히 집중하면 큰 성과가 생긴다.",
  "너의 선택이 좋은 결과를 가져온다.",
  "평소보다 운이 조금 더 따라준다!",
  "네가 기대하지 않은 곳에서 행운이 온다.",
  "마음이 가는 대로 움직이면 길이 열린다.",
  "오늘은 사람 만남에서 기회가 생긴다.",
  "작은 선택이 큰 행운으로 이어질 날!"
];

/* =============================
   날짜 기반 고정 랜덤 함수
============================= */
function dailyRandomIndex(key, max) {
  const today = new Date().toISOString().slice(0, 10); // 2025-12-07
  const seed = today + key;
  let hash = 0;

  for (let i = 0; i < seed.length; i++) {
    hash = (hash * 31 + seed.charCodeAt(i)) % 1000000;
  }

  return hash % max;
}

/* =============================
   감정 버튼 클릭 이벤트
============================= */
const bubble = document.getElementById("bubble");

document.querySelectorAll(".feel-btn").forEach(btn=>{
  btn.addEventListener("click", ()=>{
    const type = btn.dataset.feel;
    const list = FEEL_QUOTES[type];
    const idx = dailyRandomIndex(type, list.length);
    bubble.textContent = list[idx];
  });
});

/* =============================
   오늘의 운세 표시
============================= */
const fortuneBox = document.getElementById("fortuneBox");
const fIndex = dailyRandomIndex("fortune", FORTUNES.length);
fortuneBox.textContent = FORTUNES[fIndex];

</script>
</body>
</html>
