# DoWhy 과제 B — 사용자 경험 및 실행 기록

> 조사일: 2026-12-14 · 대상: 과제 B (교란변수 F 미관측)  
> 과제 C(일부러 틀리기)는 별도로 진행. 과제 A의 기초 입력·개념 설명은 중복하지 않음.  
> 작성 원칙: **사용자의 당시 판단 / 도구의 실제 출력 / 사후 해석을 구분**, 미확인 사항을 임의로 보완하지 않음.

## 0. 데이터 준비 (Codex 확인; 사용자 경험 조사 범위 제외)

- 사용 파일: `data_taskB.csv` (실습용 `data/data_taskB.csv`)
- 행 20,000개, 변수 `S, A, T, Y`, 모든 값은 0/1, 결측·예상 외 열 없음.
- 과제 A의 `data.csv`에서 **F 열만 제거한 데이터와 행 순서·값이 전체 일치**한다고 Codex가 보고함.
- `P(T=1)=0.28645`, `P(Y=1)=0.29275`, 조정 없는 대비 약 `+0.19052`.
- 새 `taskB.ipynb`의 pandas 로드: `(20000, 4)` 및 첫 5행 정상 출력.
- 데이터 검증은 에이전트가 맡아 수행했으므로 상세 조사 대상에서 제외.

![과제 B 데이터 불러오기 확인](images/2026-12-15_00_data_load.webp)


## 1. Model

### 1-1. DAG 설정 및 Model 실행

- 사용자 **최초 선택**: 데이터에서 F를 제거했으므로 DAG에서도 F를 제거. 당시 선택 이유는 별도로 적지 않음.
- 입력 DAG: `A → T`, `S → Y`, `T → Y`.
- 과제 A의 `CausalModel` 코드를 참고해 F 관련 엣지만 삭제; 별도 코드 탐색이나 막힘 없음.
- `CausalModel(data=df, treatment="T", outcome="Y", graph=dag)` 실행 후 `model.view_model()`에서 의도한 DAG가 정상 표시됨.
- `TqdmWarning: IProgress not found`가 나타났으나 시각화는 정상 완료.
- Model 생성 당시 누락된 F로 인한 식별 불가나 인과구조 오류를 직접 지적하는 안내는 확인되지 않음.

![과제 A와 과제 B의 Model DAG 출력 비교](images/2026-12-15_01_model_comparison.webp)


### 1-2. Model 출력에 대한 사용자 판단

- **당시 판단:** 의도한 DAG가 정상적으로 입력·표시되었다고 생각함.
- 과제 A를 통해 DoWhy Model은 **사용자가 입력한 그래프에 의존한다**는 점을 이미 알고 있었음.
- 따라서 그래프 표시 성공을 **인과관계의 타당성 인증으로 받아들이지 않았음**. 실제로 확인한 것은 입력 그래프가 정확히 전달되었는지 여부.
- 사후 정리: 실제 생성 과정에서는 F가 T와 Y에 영향을 미치므로 데이터·DAG에서 F를 삭제해도 그 영향이 사라지지 않음.

## 2. DAG–데이터 양립성 검사 (Identify 이전)

과제 A에서 `refute_graph()`가 Estimate 이후의 `refute_estimate()`와 다른 검사임을 배웠고, 과제 B에서도 Identify 전에 먼저 검사함.

### 2-1. 과제 B 데이터 + F 없는 DAG

| 검사 | 독립 관계 수 | 충족 수 | 출력 |
|---|---:|---:|---|
| `model.refute_graph(k=1)` | 3 | 3 | `Test passed: True` |
| `model.refute_graph(k=2)` | 2 | 2 | `Test passed: True` |

`k=1`에서 표시된 독립 관계: `Y ⟂ A | T`, `A ⟂ S | T`, `T ⟂ S | A`.  
`k=2`에서 표시된 독립 관계: `Y ⟂ A | T,S`, `A ⟂ S | Y,T`.

- INFO 로그에서 조건부 독립 목록과 검정 방법(`conditional mutual information`, `partial correlation`)이 표시됨.
- 개별 p-value는 기본 출력에 없었음. 검사 소요는 화면에 각각 약 0.1초로 표시됨.
- **해석에 주의:** 여기서 `True`는 검사한 독립 관계에 대한 판정이지, 미관측 교란 F가 없다는 증명이 아님.

![과제 B의 DAG–데이터 양립성 검사 k=1, k=2](images/2026-12-15_02_graph_refute_k1_k2.webp)


### 2-2. 추가 비교: 데이터에는 F가 있지만 DAG에는 F가 없는 경우

- 사용자 추가 실험: 과제 A 데이터(`F,S,A,T,Y`)와 과제 B DAG(`A→T,S→Y,T→Y`)를 결합한 `model2` 생성, `model2.refute_graph(k=1)`.
- 원본 출력: `There are additional 1 variables in the dataset that are not in the graph.`
- 결과: 조건부 독립 3개 중 3개 충족, `Test passed: True`.
- 사용자가 확인한 점: **데이터에는 있지만 DAG에 없는 변수에 대한 경고가 나타나도, F 관련 독립 관계가 자동으로 검사 목록에 추가되지는 않음.**
- `Pygraphviz cannot be loaded` 메시지 후에도 검사가 진행됨. 해당 메시지는 그래프 시각화 의존성 관련 로그임.
- 사후 해석: 입력 DAG에 없는 F의 존재/영향을 양립성 검사 통과만으로 배제할 수 없음.

![과제 A 데이터와 과제 B DAG를 결합한 추가 양립성 검사](images/2026-12-15_03_graph_extra_F.webp)


## 3. Identify

### 3-1. 식별 결과와 가정 표시

F가 데이터와 DAG에 모두 없는 상태에서 `model.identify_effect()` 실행.

| 방법 | 화면 출력 |
|---|---|
| Backdoor | F 조정 없는 식별식 `d/dT E[Y]` |
| IV | A를 이용한 식별식 |
| Frontdoor | `No such variable(s) found!` |
| General Adjustment | F 조정 없는 식별식 |

- 과제 A와 달리 Backdoor/General Adjustment 식에 F 조건이 사라짐.
- **전체 ATE 식별 불가라는 명시적인 경고는 확인되지 않았음.**
- 다만 `Unconfoundedness` 및 미관측 변수 `U`를 포함한 **식별 가정 자체는 출력되었음**. 따라서 '미측정 교란 가정이 전혀 표시되지 않았다'는 표현은 부정확함.
- 화면이 **그 가정이 실제 데이터 생성 과정에서 성립하는지 검증하거나**, 구체적으로 누락된 F가 가정을 위반할 수 있다고 안내하는 내용은 확인하지 못함.
- Frontdoor에서 사용할 변수가 없다는 문구는 '모든 식별 방법에서 인과효과 식별 불가'라는 메시지가 아님.

![과제 B Identify 식별식 및 가정 출력](images/2026-12-15_04_identify_estimands.webp)


### 3-2. 조정집합·도구변수 직접 확인

```python
identified_estimand.get_backdoor_variables()              # []
identified_estimand.get_instrumental_variables()           # ['A']
identified_estimand.get_general_adjustment_variables()    # []
```

IV의 `['A']`는 조정변수가 아닌 도구변수 목록임.

![과제 B 조정집합과 도구변수 출력](images/2026-12-15_05_identify_sets.webp)


### 3-3. 조정집합에 대한 사용자 판단

- **당시 판단:** F를 DAG에서 제거했으므로 Backdoor/General Adjustment의 `[]`는 예상한 결과였음.
- 과제 A에서 입력 DAG를 기준으로 조정집합을 결정한다는 것을 학습했으므로 별도의 막힘·검색은 없었음.
- 빈 집합은 **선언한 DAG에서 필요한 조정이 없다는 뜻**이지 실제 교란 부재의 증명이 아님.

### 3-4. 식별식 출력과 실제 인과효과 식별에 대한 사용자 판단

- **당시 이해:** 식별식은 입력 DAG의 가정 아래에서 도출됨. 실제 인과효과의 올바른 식별과 구분해야 함.
- 사용자는 F가 원래 T와 Y 양쪽에 영향을 주는 교란변수임을 알고 있었으며, 이를 데이터·DAG에서 제거했다는 점도 인지함.
- 따라서 식별식 출력만으로 실제 인과효과가 올바르게 식별됐다고 판단하지 않았음.
- **과제 B를 통해 명확해진 부분:** 과제 A의 '입력 그래프에 의존한다'는 지식을 실제 식별식·빈 조정집합 결과와 대조하면서, **식별식 존재와 실제 식별 가정의 타당성은 별개**라는 점을 재확인함.
- 이 점은 과제 B에서 새로 배운 기초 개념이 아니라, 과제 A에서 알던 내용을 실제 결과로 강화한 경험임.

## 4. Estimate — 실행 결과

과제 A와 동일하게 GLM, IPW, Linear Regression을 실행함.

| 방법 | 실행 결과 | 추정값 | p-value | 비고 |
|---|---|---:|---:|---|
| GLM | 성공 | 약 `+0.191093` | 약 `0.0011` | 출력의 realized estimand에 `Y~Sigmoid(T+S)` 표시 |
| IPW | 실패 | — | — | 조정할 공통원인 없음 |
| Linear Regression | 성공 | 약 `+0.191093` | 약 `4.40e-54` | 출력의 realized estimand에 `Y~T+S` 표시 |

#### GLM 추정 출력

![과제 B GLM 추정값 출력](images/2026-12-15_06_estimate_glm.webp)

#### IPW 실행 오류

![과제 B IPW 오류 화면](images/2026-12-15_07_estimate_ipw_error.webp)

#### Linear Regression 추정 출력

![과제 B 선형회귀 추정값 출력](images/2026-12-15_08_estimate_regression.webp)


IPW 원문 오류:

```text
No common causes/confounders present. Propensity score based methods are not applicable
```

- GLM과 Regression은 단일 추정값을 반환했으며, F 누락으로 발생하는 인과적 한계를 구체적으로 경고하는 문구는 해당 출력에서 확인되지 않았음.
- 두 수치는 명세서 부록 B의 **무조정 대비 약 +0.191**과 가깝지만, 출력에서 S가 모형에 포함되었으므로 완전히 동일한 계산이라고 단정하지 않음.
- 과제 A의 참값 `+0.080`은 B의 **정답으로 맞혀야 하는 수치가 아니라**, 기존 생성 과정의 참고값임.
- IPW 오류는 **현재 선언한 DAG에서 조정할 공통원인이 없다는 이유**로 발생한 것이며, 실제 숨겨진 교란 F를 탐지했다는 의미는 아님.
- 현재 단계에서는 사용자의 **GLM·Regression 숫자에 대한 당시 판단, IPW 오류 이해, 숫자를 신뢰하면 안 된다는 것을 화면만으로 알 수 있었는지**를 추가 조사하지 않았음.
- **이 항목은 후속 실습에서 다시 다듬을 예정. 원인을 추측하거나 조사가 끝난 것으로 표시하지 않음.**
