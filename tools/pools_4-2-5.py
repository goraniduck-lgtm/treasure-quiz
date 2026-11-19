#!/usr/bin/env python3
"""수학 4-2 · 5. 꺾은선그래프 — 차시별 '문제 틀' 목록 (교과서 2~6차시 + 단원 마무리).
그래프의 상황(기온·키·무게·판매량·강수량…)과 값은 방·학생·시도마다 새로 뽑힌다.
고친 뒤:  python3 tools/pools_4-2-5.py  →  python3 make_index.py  →  node tools/check_gens.js
"""
import json, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "quizzes"
SET = {"points": 10, "cards": 4, "treasures": 2, "showAnswer": True}
SUB = "수학 4학년 2학기 · 5. 꺾은선그래프"
def g(name, points=None, **opts):
    t = {"gen": name}
    if opts: t["opts"] = opts
    if points: t["points"] = points
    return t
def facts(T, F, title=None):
    m = {"t": T, "f": F}
    return (lambda p=None: g("facts.ox", p, **m), lambda p=None: g("facts.friends", p, **m),
            lambda p=None: g("facts.multi", p, **m, **({"title": title} if title else {})))
def short(text, *ans): return {"type": "short", "text": text, "answer": list(ans)}

T1 = ["꺾은선그래프는 조사한 자료의 수량을 점으로 표시하고, 그 점들을 선분으로 이어 그린 그래프입니다.",
      "꺾은선그래프는 시간에 따라 변하는 모습을 한눈에 알아보기 쉽습니다.",
      "꺾은선그래프에서 선분이 많이 기울어질수록 변화가 큽니다.",
      "꺾은선그래프를 보면 조사하지 않은 중간의 값을 짐작할 수 있습니다.",
      "막대그래프는 여러 자료의 크기를 비교하기 편리합니다.",
      "하루 동안 기온의 변화는 꺾은선그래프로 나타내기에 알맞습니다."]
F1 = [["꺾은선그래프는 자료의 수량을 막대로 나타낸 그래프입니다.", "꺾은선그래프는 점과 선분으로 나타내요."],
      ["꺾은선그래프에서 선분이 평평할수록 변화가 큽니다.", "선분이 많이 기울어질수록 변화가 커요."],
      ["꺾은선그래프로는 자료가 변하는 모습을 알 수 없습니다.", "꺾은선그래프는 변화하는 모습을 한눈에 알 수 있어요."],
      ["꺾은선그래프의 세로 눈금 한 칸은 항상 1을 나타냅니다.", "세로 눈금 한 칸의 크기는 그래프마다 달라요."],
      ["반 친구들이 좋아하는 과일별 학생 수는 꺾은선그래프로 나타내기에 알맞습니다.", "시간에 따라 변하는 자료가 아니어서 막대그래프가 알맞아요."]]
T2 = ["물결선을 사용하면 필요 없는 부분을 줄여서 나타낼 수 있습니다.",
      "물결선을 사용하면 세로 눈금 한 칸의 크기를 작게 할 수 있어서 변화가 뚜렷하게 보입니다.",
      "물결선은 세로 눈금 0과 자료의 가장 작은 값 사이에 넣습니다.",
      "물결선을 넣어도 자료의 값은 그대로입니다."]
F2 = [["물결선을 넣으면 자료의 값이 바뀝니다.", "자료의 값은 그대로이고 필요 없는 부분만 줄여서 나타내요."],
      ["물결선은 자료의 가장 큰 값보다 위에 넣습니다.", "물결선은 0과 가장 작은 값 사이에 넣어요."],
      ["물결선은 그래프의 아무 곳에나 넣어도 됩니다.", "자료가 없는, 필요 없는 부분에 넣어요."],
      ["물결선을 사용하면 세로 눈금 한 칸의 크기를 더 크게 해야 합니다.", "세로 눈금 한 칸의 크기를 더 작게 할 수 있어요."]]
T3 = ["가로와 세로에 무엇을 나타낼지 정합니다.",
      "가장 큰 값까지 나타낼 수 있도록 세로 눈금 한 칸의 크기를 정합니다.",
      "가로 눈금과 세로 눈금이 만나는 자리에 점을 찍습니다.",
      "찍은 점들을 선분으로 잇습니다.",
      "꺾은선그래프에 알맞은 제목을 붙입니다."]
F3 = [["찍은 점들을 막대로 이어 그립니다.", "점들은 선분으로 이어요."],
      ["세로 눈금 한 칸의 크기는 자료의 값과 상관없이 정합니다.", "가장 큰 값까지 나타낼 수 있게 정해요."],
      ["꺾은선그래프에는 제목을 붙이지 않습니다.", "무엇을 나타낸 그래프인지 알 수 있게 제목을 붙여요."],
      ["점은 가로 눈금 사이 아무 곳에나 찍습니다.", "가로 눈금과 세로 눈금이 만나는 자리에 찍어요."]]
ox1, fr1, mu1 = facts(T1, F1, "꺾은선그래프에 대한 설명으로 옳은 것을 모두 고르세요.")
ox2, fr2, mu2 = facts(T2, F2, "물결선에 대한 설명으로 옳은 것을 모두 고르세요.")
ox3, fr3, mu3 = facts(T3, F3, "꺾은선그래프를 그리는 방법으로 옳은 것을 모두 고르세요.")
DEF1 = g("pick", items=[
    short("조사한 자료의 수량을 점으로 표시하고, 그 점들을 선분으로 이어 그린 그래프를\n[ ]라고 합니다.", "꺾은선그래프"),
    {"type": "choice", "shuffle": True, "text": "시간에 따라 변하는 모습을 알아보기에 더 알맞은 그래프는 무엇인가요?", "answer": 1, "options": ["꺾은선그래프", "막대그래프", "그림그래프", "표"]},
    {"type": "choice", "shuffle": True, "text": "꺾은선그래프로 나타내기에 알맞은 것을 고르세요.", "answer": 1, "options": ["하루 동안 운동장의 기온", "반 친구들이 좋아하는 과일", "마을별 학생 수", "우리 반 친구들의 혈액형"]},
    {"type": "choice", "shuffle": True, "text": "꺾은선그래프로 나타내기에 알맞은 것을 고르세요.", "answer": 1, "options": ["월별 강아지의 무게", "좋아하는 운동별 학생 수", "모둠별 칭찬 붙임딱지 수", "반별 안경을 쓴 학생 수"]},
])
DEF2 = g("pick", items=[
    {"type": "choice", "shuffle": True, "text": "꺾은선그래프에서 필요 없는 부분을 줄여서 나타낼 때 쓰는 선은 무엇인가요?", "answer": 1, "options": ["물결선", "점선", "수선", "평행선"]},
    {"type": "choice", "shuffle": True, "text": "다음 중 물결선을 넣어 나타내면 좋은 자료는 무엇인가요?", "answer": 1, "options": ["연도별 1인당 하루 물 사용량 (280 L ~ 295 L)", "날짜별 줄넘기 기록 (10회 ~ 90회)", "월별 강수량 (20 mm ~ 260 mm)", "요일별 우유 판매량 (5개 ~ 40개)"]},
])
pools = [
 ("4-2-5-1-꺾은선그래프.js", "m42-5-1-line", "꺾은선그래프 ① 꺾은선그래프 알기", "꺾은선그래프를 알아봐요", [
    DEF1, g("lg.axis", wave=False), g("lg.step", wave=False), g("lg.read", wave=False), g("lg.read", wave=False), ox1(),
    g("lg.ext", wave=False), g("lg.between"), g("lg.trend", wave=False), fr1(), mu1(), g("lg.between", 20)]),
 ("4-2-5-2-물결선.js", "m42-5-2-wave", "꺾은선그래프 ② 물결선이 있는 꺾은선그래프", "물결선이 있는 꺾은선그래프를 알아봐요", [
    DEF2, g("lg.waveCut"), g("lg.waveWhich"), g("lg.step", wave=True), g("lg.read", wave=True), ox2(),
    g("lg.read", wave=True), g("lg.diff", wave=True), g("lg.waveStart"), fr2(), mu2(), g("lg.waveStart", 20)]),
 ("4-2-5-3-그래프그리기.js", "m42-5-3-draw", "꺾은선그래프 ③ 꺾은선그래프로 나타내기", "꺾은선그래프로 나타내요", [
    ox3(), g("lg.cells"), g("lg.place", wave=False), g("lg.place", wave=False), g("lg.match", wave=False), mu3(),
    g("lg.place", wave=True), g("lg.match"), g("lg.cells"), fr3(), g("lg.waveStart"), g("lg.match", 20)]),
 ("4-2-5-4-내용살펴보기.js", "m42-5-4-read", "꺾은선그래프 ④ 꺾은선그래프의 내용 살펴보기", "꺾은선그래프의 내용을 살펴봐요", [
    g("lg.read"), g("lg.ext"), g("lg.change", big=True), g("lg.change", big=True), g("lg.change", small=True), g("lg.diff"),
    g("lg.trend"), g("lg.predict"), g("lg.sum"), g("lg.between"), g("lg.diff"), g("lg.change", 20, big=True)]),
 ("4-2-5-9-단원마무리.js", "m42-5-9-review", "꺾은선그래프 ⑨ 단원 마무리", "얼마나 알고 있나요 · 자료를 수집하여 꺾은선그래프로 나타내요", [
    DEF1, g("lg.step"), g("lg.read"), g("lg.ext"), g("lg.waveCut"), g("lg.place"), g("lg.change"), g("lg.diff"),
    g("lg.match"), ox2(), g("lg.predict"), g("lg.sum", 20)]),
]
for fname, qid, title, sub, qs in pools:
    meta = {"id": qid, "title": title, "subtitle": SUB + " · " + sub, "settings": SET, "questions": qs}
    (OUT / fname).write_text("// 자동 생성: tools/pools_4-2-5.py 를 고쳐서 다시 만드세요\nconst QUIZ = " + json.dumps(meta, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print(fname, len(qs))
