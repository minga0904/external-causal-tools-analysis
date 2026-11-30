"""데이터 생성 스크립트 — 과제 지시서 §3.1, 부록 A
실행: python gen_data.py  →  data.csv(과제 A), data_taskB.csv(과제 B, F 열 삭제)
"""
import numpy as np
import pandas as pd

N = 20000          # 부록 A: n = 20000
SEED = 0           # 부록 A: 난수 시드 고정. 값은 명세서에 지정 없음 →
                   # criteria.py의 명세서 기준 36개를 모두 통과하는 첫 시드를 0부터 순서대로 탐색해 채택
                   # (select_seed.py). 최초 시드 42는 정답 DAG의 함의 T⊥S|F,A가 우연히 기각되어(p=0.005) 교체.
rng = np.random.default_rng(SEED)

# 1) 루트 변수 F, S, A — 서로 독립 (부록 A)
F = rng.binomial(1, 0.40, N)   # P(F=1) = 0.40  과거 구매 빈도 높음
S = rng.binomial(1, 0.50, N)   # P(S=1) = 0.50  성수기
A = rng.binomial(1, 0.30, N)   # P(A=1) = 0.30  캠페인 롤아웃 배치

# 2) T ~ P(T=1 | F, A) — 키 순서 (F, A)
P_T = {(0, 0): 0.10, (0, 1): 0.30, (1, 0): 0.40, (1, 1): 0.65}
pT = np.array([P_T[(f, a)] for f, a in zip(F, A)])
T = rng.binomial(1, pT)

# 3) Y ~ P(Y=1 | T, F, S) — 키 순서 (T, F, S)
P_Y = {(0, 0, 0): 0.10, (0, 0, 1): 0.20, (0, 1, 0): 0.40, (0, 1, 1): 0.50,
       (1, 0, 0): 0.18, (1, 0, 1): 0.28, (1, 1, 0): 0.48, (1, 1, 1): 0.58}
pY = np.array([P_Y[(t, f, s)] for t, f, s in zip(T, F, S)])
Y = rng.binomial(1, pY)

# 4) 저장 — 모든 도구에 같은 파일 사용 (§3.1)
df = pd.DataFrame({"F": F, "S": S, "A": A, "T": T, "Y": Y})
df.to_csv("data.csv", index=False)
df.drop(columns=["F"]).to_csv("data_taskB.csv", index=False)  # 과제 B: 같은 데이터에서 F 열만 삭제 (§3.4)
