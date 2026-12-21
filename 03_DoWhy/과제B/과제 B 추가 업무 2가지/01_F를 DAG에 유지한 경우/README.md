# F를 그래프에는 남기고 데이터에서만 제거한 경우

**기록일: 2026-12-21**

기존 과제 B에서는 데이터와 DAG에서 모두 F를 제외하여 분석을 진행하였다. 이번 실험에서는 데이터에서만 F를 제거하고, DAG에는 F와 관련된 인과관계를 유지한 상태에서 분석을 진행하였다.

## 1. Model 실행 및 결과

| 구분 | 과제 A | 기존 과제 B | 이번 실험 |
|---|---|---|---|
| 데이터 | S, A, F, T, Y | S, A, T, Y | S, A, T, Y |
| DAG | S, A, F, T, Y | S, A, T, Y | S, A, F, T, Y |

데이터에 F가 존재하지 않더라도 Model 생성 및 DAG 출력이 정상적으로 이루어졌다.

다만 Model 생성 과정에서 다음과 같은 경고 메시지가 출력되었다.

```text
UserWarning: 1 variables are assumed unobserved
because they are not in the dataset.
Configure the logging level to `logging.WARNING`
or higher for additional details.
```

데이터에 존재하지 않는 변수 1개를 미관측 변수로 간주한다는 안내가 제공되었다.

![Model 실행 코드 및 F가 포함된 DAG](images/2026-12-21_00_model_unobserved_F.webp)

*Model 최초 실행 화면: F를 포함한 DAG와 경고 출력. 경고 전문은 위 텍스트에 기록함.*

## 2. 사용자의 경고 메시지 해석 및 사전 지식 요구

사용자는 해당 경고 메시지를 통해 자신이 입력한 DAG에 데이터에 존재하지 않는 변수가 포함되어 있다는 사실을 이해하였다.

또한 데이터에는 존재하지 않더라도 인과관계를 고려하는 과정에서 미관측 변수 U를 가정할 수 있으므로, DoWhy에서 해당 변수를 포함한 DAG를 정상적으로 생성할 수 있다고 해석하였다.

사전 지식 측면에서는 DoWhy를 이용하는 사람이 관측되지 않은 교란변수의 존재 가능성까지 고려할 수 있어야 한다고 판단하였다. 특히 역할 기반 입력 방식을 사용하는 경우, 미관측 변수의 존재 가능성을 고려할 수 있는지는 DoWhy를 이용하는 사람의 인과추론에 대한 이해 수준과 역량에 따라 달라질 수 있다고 보았다.

기존 과제 A와 B에서 Model 생성 및 DAG 입력을 수행한 경험이 있었으며, **과제 A에서 데이터에 존재하지 않는 변수를 DAG에 포함하여 Model을 생성하는 실험도 진행한 경험이 있었다.**

이러한 이전 실습 경험을 바탕으로 이번 Model 단계에서 코드 작성, DAG 확인 및 결과 해석에 별다른 어려움은 없었다.

다만 아직 Model 단계이므로 이후 분석 과정에서도 어려움이 없을지는 판단하지 않았다.

## 3. 미관측 변수에 대한 정보 제공 및 사용자 인식

최초 실행 시 출력된 경고 메시지는 미관측 변수의 개수를 알려주었으나, 해당 변수의 이름은 표시하지 않았다.

또한 출력된 DAG에서 미관측 변수 F는 다른 관측변수와 동일한 색상 및 형태로 표현되었다.

사용자는 자신이 실험 과정에서 F를 제거했다는 사실을 사전에 알고 있었으므로 미관측 변수가 F라는 것을 판단할 수 있었다.

**그러나 최초 경고 메시지와 DAG 출력만으로는 어떤 변수가 미관측 변수인지 바로 확인할 수 없었다.**

## 4. 로깅 설정에 따른 추가 정보 확인

이후 사용자는 로깅 수준을 INFO로 설정하여 추가 정보를 확인하였다.

다음과 같은 메시지가 출력되었다.

```text
ERROR:dowhy.causal_graph:Error: Pygraphviz cannot be loaded. No module named 'pygraphviz'
Trying pydot ...

INFO:dowhy.causal_model:Model to find the causal effect of treatment ['T'] on outcome ['Y']

WARNING:dowhy.causal_model:The graph defines 5 variables. 4 were found in the dataset and will be analyzed as observed variables. 1 were not found in the dataset and will be analyzed as unobserved variables. The observed variables are: '['A', 'S', 'T', 'Y']'. The unobserved variables are: '['F']'. If this matches your expectations for observations, please continue. If you expected any of the unobserved variables to be in the dataframe, please check for typos.

INFO:dowhy.utils.plotting:Pygraphviz installation not found, falling back to networkx plotting. For better looking plots, consider installing pygraphviz. Note This requires both the Python pygraphviz package (``pip install pygraphviz``) and the shared system library (e.g. ``brew install graphviz`` or ``apt-get install graphviz``)
```

**로깅 설정 전후 정보 제공 비교**

| 제공 정보 | 최초 실행 | INFO 설정 이후 |
|---|:---:|:---:|
| DAG 전체 변수 개수 | X | O |
| 관측변수 개수 | X | O |
| 관측변수 이름 | X | O |
| 미관측 변수 개수 | O | O |
| 미관측 변수 이름 | X | O |
| 미관측 변수로 간주하는 이유 | O | O |
| 변수명 오타 확인 안내 | X | O |
| 사용자 의도와 일치할 경우 계속 진행하라는 안내 | X | O |

로깅 설정 이후에는 미관측 변수의 이름이 명시적으로 제공되었으므로, 사용자는 F가 미관측 변수라는 사실을 바로 확인할 수 있었다.

**@@ 동일한 Model을 실행하더라도 로깅 설정에 대한 사전 지식의 유무에 따라 DoWhy를 이용하는 사람이 제공받는 정보의 구체성과 결과 해석 가능성에 차이가 발생하였다. @@**

사용자는 이번 과제 A와 B를 수행하면서 로깅 설정의 존재를 알게 되었다. 이전 DoWhy 실습에서는 해당 설정이 존재한다는 사실을 몰랐으며, 사용한 경험도 없었다.

따라서 이번 과제를 통해 로깅 설정을 알게 되지 않았다면 최초 실행에서 겪었던 어려움이 그대로 남았을 것이라고 판단하였다.

## 5. 사용자 발언 원문

**경고 메시지 및 Model 실행 결과에 대한 해석**

> 사용자가 그린 그래프에 데이터에 없는 변수가 포함되어 있다는 것을 알게 되었음.
>
> 또한 DoWhy에서 그래프가 그려지는 데 문제가 없었던 것은 관측되지 않은 U를 고려하여 이용자가 그래프를 그릴 수 있기 때문에 U를 그래프에 넣을 수 있는 것이라고 생각했음.
>
> 데이터에는 없지만, 사용자가 생각한 그래프에는 존재할 수 있는 변수라고 생각했음.

**사전 지식 요구 및 막힌 지점**

> 사전 지식에 관해서는 관측되지 않은 U의 존재 가능성까지 생각해 볼 수 있어야 한다고 판단했음.
>
> 단순히 사용 방법을 찾아보고 역할 기반으로 입력하는 경우, U의 존재 가능성까지 생각해 볼 수 있는 것은 DoWhy를 이용하는 사람의 역량에 달려 있다고 생각했음.
>
> 아직까지는 Model 단계이기 때문에 상세한 분석 과정에서 막히는 부분이 있을지는 판단하기 어려움.
>
> 이미 이전에 과제 A와 B를 진행했기 때문에 코드 작성에 어려움이 없었으며, DAG 확인 및 결과 해석에도 어려움이 없었음.

**미관측 변수의 표현 및 경고 메시지**

> 내가 실험에서 F를 제거한 상태라는 것을 알고 있었기 때문에 확인할 수 있었으며, 경고 메시지만으로는 바로 확인할 수 없었음.
>
> 경고를 통해 미관측 변수가 존재한다는 사실은 알 수 있었지만, 어떤 변수가 미관측 변수인지는 알려주지 않았음.

**로깅 설정 이후의 추가 관찰**

> INFO 설정을 추가해 보니 상세한 결과가 출력되었으며, 해당 결과를 통해 어떤 변수가 미관측 변수인지 바로 확인할 수 있었음.
>
> 다만 INFO 설정을 사용하지 않았다면 이전 해석과 같은 어려움을 겪었을 것임.
>
> 또한 INFO 설정은 이번 과제 A와 B를 통해 알게 된 것이며, 이전 실습에서는 INFO 설정이 존재하는지 몰랐으며 사용해 본 적도 없었음.
>
> 해당 실습 과제가 없었다면 처음 겪었던 어려움을 그대로 겪었을 것임.

---

# Identify — 인과효과 식별

**기록일: 2026-12-21**

## 1. Identify 실행 및 결과

미관측 교란변수 F가 DAG에 포함된 상태에서 인과효과 식별을 진행하였다. 기존 과제 A 및 B의 식별 결과와 비교하고, 로깅 설정에 따라 제공되는 정보에 차이가 있는지 확인하였다.

### INFO 설정 없이 실행한 결과

```python
logging.disable(logging.INFO)

identified_estimand = model.identify_effect()
print(identified_estimand)

logging.disable(logging.NOTSET)
```

**출력 결과**

```text
WARNING:dowhy.causal_identifier.auto_identifier:Adjustment set identification failed.
WARNING:dowhy.causal_identifier.auto_identifier:Adjustment set identification failed.
Estimand type: EstimandType.NONPARAMETRIC_ATE

### Estimand : 1
Estimand name: backdoor
No such variable(s) found!

### Estimand : 2
Estimand name: iv
Estimand expression:
 ⎡                   -1⎤
 ⎢ d      ⎛ d       ⎞  ⎥
E⎢────(Y)⋅⎜────([T])⎟  ⎥
 ⎣d[A]    ⎝d[A]     ⎠  ⎦
Estimand assumption 1, As-if-random: If U→→Y then ¬(U →→{A})
Estimand assumption 2, Exclusion: If we remove {A}→{T}, then ¬({A}→Y)

### Estimand : 3
Estimand name: frontdoor
No such variable(s) found!

### Estimand : 4
Estimand name: general_adjustment
No such variable(s) found!
```

![Identify 실행 및 Backdoor 식별 실패 결과](images/2026-12-21_01_identify_no_info.webp)

*INFO 로그를 숨긴 상태의 Identify 실행 결과.*

| 식별 방법 | 출력 결과 |
|---|---|
| Backdoor | No such variable(s) found! |
| IV | 식별 수식 및 가정 제공 |
| Frontdoor | No such variable(s) found! |
| General adjustment | No such variable(s) found! |

기존 과제 A와 B에서는 확인하지 못했던 조정집합 식별 실패에 대한 WARNING 메시지가 두 번 출력되었다.

## 2. 경고 메시지에 대한 사용자 해석 및 의문

사용자는 WARNING 메시지를 통해 조정집합 식별에 실패했다는 사실을 확인할 수 있었다.

그러나 단순히 조정집합이 존재하지 않는다는 이유로 WARNING 메시지가 출력되는 것인지에 대한 의문이 발생하였다.

또한 Backdoor와 Frontdoor 모두 `No such variable(s) found!`라는 동일한 문구가 출력되었으나, Frontdoor에 대한 별도의 경고 메시지는 확인하지 못하였다.

따라서 식별 결과에 동일한 문구가 제공되더라도 WARNING 메시지가 출력되는 조건에는 어떤 차이가 있는지 이해하기 어려웠다.

## 3. 기존 과제 B와의 비교 및 결과 해석의 어려움

기존 과제 B와 이번 실험 모두 데이터에 F가 존재하지 않지만, 기존 과제 B에서는 Backdoor 식별이 가능하였으며 이번 실험에서는 Backdoor 식별이 불가능하다는 결과가 제공되었다.

| 비교 항목 | 기존 과제 B | 이번 실험 |
|---|---|---|
| 데이터 구성 | S, A, T, Y | S, A, T, Y |
| DAG 구성 | S, A, T, Y | S, A, F, T, Y |
| 데이터 내 F 존재 여부 | X | X |
| DAG 내 F 존재 여부 | X | O |
| Backdoor 식별 | 가능 | 불가능 |
| 조정집합 | 빈 조정집합 [] | 유효한 조정집합 없음 |
| 식별 실패 WARNING | 없음 | 있음 |

기존 과제 B에서는 막아야 할 Backdoor 경로가 존재하지 않으므로 아무 변수도 조정하지 않는 빈 조정집합이 유효한 조정집합으로 제공되었다.

사용자는 이번 실험에서도 조정집합이 제공되지 않았다는 결과를 확인하였으나, 기존 과제 B에서 조정집합이 비어 있었던 상황과 어떤 차이가 있는지 이해하기 어려웠다.

두 실험의 데이터가 동일하고 DAG의 구성에만 차이가 있다는 사실을 파악하였으며, 그래프의 차이가 식별 결과에 영향을 주었을 것으로 추측하였다.

그러나 출력 결과와 WARNING 메시지만으로는 Backdoor 식별 실패의 정확한 원인을 해석할 수 없었다.

## 4. 독립적인 결과 해석 시도 및 AI 도움 요청

사용자는 Identify 결과를 독립적으로 해석하기 위해 기존 과제 A와 B의 실습 결과를 비교하였다.

약 15분 동안 이전 실습 결과와 이번 실험 결과를 비교하며 해석을 시도하였으나, 정확한 식별 실패 원인을 파악하지 못하였다.

이에 따라 Codex 에이전트에 도움을 요청하였다.

### AI 도움 요청 이전의 사용자 이해 수준

| 분석 항목 | 독립적인 해석 가능 여부 |
|---|---|
| WARNING 메시지의 존재 인식 | 가능 |
| Backdoor 식별 실패 인식 | 가능 |
| 기존 실험과의 결과 차이 인식 | 가능 |
| 실험 조건의 차이 파악 | 가능 |
| DAG와 식별 결과의 관련성 추측 | 가능 |
| 빈 조정집합과 유효한 조정집합 부재의 차이 이해 | 불가능 |
| WARNING 발생 원인의 정확한 해석 | 불가능 |

**@@ 과제 A와 B를 수행한 경험이 있는 상태에서도 Identify의 출력 결과와 경고 메시지만으로는 식별 실패의 원인을 독립적으로 해석하기 어려웠으며, 이전 실습 결과와 15분간 비교한 이후에도 AI의 추가적인 설명이 필요하였다. @@**

### AI 도움 요청 내용 및 결과

- 사용한 AI: Codex
- 도움 요청 이전 독립적인 해석 시도 시간: 약 15분
- 도움 요청 목적: 기존 과제 B와 이번 실험에서 Backdoor 식별 결과가 달라진 이유 및 WARNING 메시지의 발생 조건 확인

**Codex 답변 내용**

```text
DAG가 요구하는 조정변수: F
데이터에서 관측된 변수: S, A, T, Y
F는 관측되지 않음
→ 사용할 수 있는 Backdoor 조정집합 없음
→ WARNING
```

> 따라서 “DAG에 `F`가 있는데 식별 결과에 `F`가 없어서”라는 설명은 방향은 비슷하지만, 더 정확하게는:
>
> DAG에서 `F`를 조정해야 한다고 판단했지만 `F`가 관측되지 않아, 실제 추정에 사용할 수 있는 조정집합을 만들지 못했기 때문입니다.
>
> 단순히 그래프에만 있는 변수가 있다고 항상 이 경고가 나오지는 않습니다. 그 미관측 변수가 Backdoor 경로를 막는 데 필요하지 않다면 조정집합 식별은 성공할 수 있습니다.

사용자는 Codex를 통해 DoWhy의 코드 및 식별 조건에 대한 설명을 제공받았으며, 해당 답변을 토대로 기존 과제 B와 이번 실험의 식별 결과 차이를 해석할 수 있었다.

AI의 도움을 받지 않았다면 단순히 조정집합이 존재하지 않는다는 의미인지에 대한 의문을 해결하기 어려웠으며, 기존 과제 B의 결과와 연결하여 해석하지 못했을 것이라고 판단하였다.

## 5. 로깅 설정에 따른 추가 정보 확인

Model 단계에서는 INFO 설정 이후 미관측 변수의 이름을 확인할 수 있었다. 이에 따라 Identify 단계에서도 INFO 설정을 통해 식별 실패의 원인에 대한 추가적인 정보를 확인할 수 있는지 살펴보았다.

### INFO 설정 이후 출력된 로그

```text
WARNING:dowhy.causal_identifier.auto_identifier:Adjustment set identification failed.
INFO:dowhy.causal_identifier.auto_identifier:Instrumental variables for treatment and outcome:['A']
INFO:dowhy.causal_identifier.auto_identifier:Frontdoor variables for treatment and outcome:[]
INFO:dowhy.causal_identifier.auto_identifier:No adjustment sets found.
INFO:dowhy.causal_identifier.auto_identifier:Number of general adjustment sets found: 0
WARNING:dowhy.causal_identifier.auto_identifier:Adjustment set identification failed.
Estimand type: EstimandType.NONPARAMETRIC_ATE
```

### 로깅 설정 전후 정보 제공 비교

| 제공 정보 | 최초 실행 | INFO 설정 이후 |
|---|:---:|:---:|
| 조정집합 식별 실패 경고 | O | O |
| 도구변수 A 확인 | O | O |
| Frontdoor 식별 불가 확인 | O | O |
| 조정집합을 찾지 못했다는 별도 로그 | X | O |
| General adjustment 집합 개수 | X | O |
| Backdoor 식별 실패의 구체적인 원인 | X | X |
| 미관측 변수 F와 식별 실패의 관계 | X | X |
| 기존 과제 B의 빈 조정집합과의 차이 설명 | X | X |

INFO 설정 이후 도구변수, Frontdoor 변수, 조정집합의 존재 여부 및 General adjustment 집합의 개수에 대한 로그가 추가적으로 제공되었다.

그러나 사용자가 해석하는 데 어려움을 겪었던 Backdoor 식별 실패의 구체적인 원인과 기존 과제 B의 빈 조정집합과의 차이에 대해서는 추가적인 설명이 제공되지 않았다.

전체적인 로그 정보량은 증가하였으나, 사용자가 필요로 했던 식별 실패 원인에 대한 정보 제공 수준에는 실질적인 차이가 없었다.

### Model 단계와 Identify 단계의 정보 제공 비교

| 비교 항목 | Model | Identify |
|---|---|---|
| 최초 실행 | 미관측 변수 1개 존재 안내 | 조정집합 식별 실패 안내 |
| INFO 설정 이후 | 미관측 변수 F 명시 | 조정집합을 찾지 못했다는 추가 안내 |
| 사용자가 필요로 했던 정보 | 어떤 변수가 미관측 변수인지 | 왜 조정집합 식별에 실패했는지 |
| INFO 설정을 통한 의문 해결 | 가능 | 불가능 |

**@@ Model 단계에서는 로깅 설정을 통해 사용자가 필요로 하는 정보를 추가로 확인할 수 있었으나, Identify 단계에서는 로깅 설정 이후에도 사용자가 궁금해했던 식별 실패의 원인을 확인할 수 없었다. @@**

## 6. 사용자 발언 원문

**식별 실패 경고에 대한 의문**

> 과제 A와 기존 과제 B에서는 식별 결과에 대한 WARNING 메시지가 출력된 적이 없었음.
>
> 단순히 조정집합이 없다는 이유로 WARNING이 나타나는 것인지에 대한 의문이 생겼음. Frontdoor에서도 식별 결과에 대해 `No such variable(s) found!`가 출력되었지만, Frontdoor에 대한 별도의 경고 메시지는 확인하지 못했음.

**기존 과제 B와의 결과 비교 및 해석의 어려움**

> 기존 과제 B와 이번 실험 모두 F가 데이터에 존재하지 않지만, 기존 과제 B에서는 Backdoor 식별이 가능했음.
>
> 기존 과제 B에서는 막아야 할 Backdoor 경로가 없으므로 아무 변수도 조정하지 않아도 되었으며, 빈 조정집합이 유효한 조정집합으로 제공되었음.
>
> 이러한 상황에서는 경고 표시 없이 Backdoor 식별이 가능했지만, 이번 실험에서는 왜 식별이 불가능하다고 출력되었는지 결과만 보고 이해할 수 없었음.
>
> 기존 과제 B와 비교했을 때 차이는 그래프뿐이었기 때문에 그래프에 따라 식별 결과가 달라졌을 것이라고 추측했으나, 정확한 해석은 불가능했음.
>
> 출력 결과만으로는 조정집합을 통한 식별이 불가능하다는 정도로 해석했으나, 기존 과제 B에서도 조정집합이 비어 있었기 때문에 두 결과의 차이를 이해하기 어려웠음.

**독립적인 해석 시도 및 AI 에이전트의 도움**

> 혼자서 결과를 해석할 수 있는지에 대한 분석이 필요했기 때문에 과제 A와 B의 실습 결과를 비교하며 해석을 시도했음.
>
> 과제 A와 B의 결과를 비교하다가 15분이 경과하였으며, 이후 Codex를 통해 질문했음.
>
> Codex를 통해 DoWhy의 코드 및 식별 조건에 대한 설명을 제공받았으며, 해당 답변을 토대로 결과에 대한 해석을 진행할 수 있었음.
>
> 에이전트의 도움을 받지 않았다면 결과 메시지만으로는 단순히 조정집합이 없다는 것인지에 대한 의문을 해결하지 못했을 것이며, 기존 과제 B의 결과와 연결하여 해석하지 못했을 것임.

**로깅 설정 이후의 추가 관찰**

> INFO 설정 이후 Identify를 다시 실행하였으나, 이번 실험에서 궁금했던 부분에 대해서는 이전 결과와 정보 제공 수준에 차이가 없다고 판단했음.

---

# Estimate — 인과효과 추정

**기록일: 2026-12-21**

## 1. Backdoor 추정 실행 및 결과

미관측 교란변수 F가 DAG에 포함되어 Backdoor 식별에 실패한 상태에서 GLM과 Linear Regression을 이용한 추정을 시도하였다.

Identify 단계에서 식별 실패에 대한 경고가 제공되었으나, 이후 Estimate 단계의 실행이 가능한지, 추정값이 반환되는지 확인하였다.

### 추정 방법별 실행 결과

| 추정 방법 | 실행 결과 | 추정값 반환 여부 |
|---|---|---|
| Backdoor GLM | 추정 실패 | X |
| Backdoor Linear Regression | 추정 실패 | X |
| IPW | 실행 제외 | - |
| IV | 추후 별도 실험 예정 | - |

IPW는 기존 과제 B에서 Backdoor 조정변수가 빈 목록인 경우 성향점수 가중치 추정기가 적용되지 않는 것을 확인하였으며, 이번 실험에서는 Backdoor 식별식 자체가 존재하지 않으므로 실행하지 않았다.

IV는 Identify 단계에서 A가 도구변수로 식별되었으나, 이번 단계에서는 Backdoor 추정의 실행 결과만 확인하였다. A를 이용한 도구변수 추정은 이후 별도의 실험에서 진행할 예정이다.

![IPW 제외 및 IV 추정 보류에 대한 실습 기록](images/2026-12-21_02_estimate_ipw_iv_notes.webp)

*IPW 실행 제외 및 IV 추정 보류에 대한 실습 노트.*

### GLM 및 Linear Regression 추정 결과

두 추정 방법에서 동일한 오류 메시지가 출력되었다.

```text
ERROR:dowhy.causal_estimator:No valid identified estimand available.
Estimation failed! No relevant identified estimand available for this estimation method
```

![GLM 및 Linear Regression 추정 실패 결과](images/2026-12-21_03_estimate_backdoor_no_info.webp)

*INFO 로그를 숨긴 상태의 GLM 및 Linear Regression 실행 코드와 오류 메시지.*

Identify 단계에서 Backdoor 식별에 실패하였더라도 Estimate 코드를 실행하는 것은 가능하였다.

그러나 유효한 식별식이 존재하지 않는다는 오류 메시지가 제공되었으며, 추정값은 반환되지 않았다.

**@@ Identify 단계에서 Backdoor 식별에 실패한 경우에도 Estimate 코드의 실행은 가능하였으나, 오류 메시지가 제공되었으며 실제 추정값은 반환되지 않았다. @@**

## 2. 기존 과제 B와의 추정 결과 비교

| 비교 항목 | 기존 과제 B | 이번 실험 |
|---|---|---|
| 데이터 내 F 존재 여부 | X | X |
| DAG 내 F 존재 여부 | X | O |
| Backdoor 식별 | 가능 | 불가능 |
| Backdoor GLM 추정 | 가능 | 불가능 |
| Backdoor Linear Regression 추정 | 가능 | 불가능 |
| 추정값 반환 여부 | O | X |

기존 과제 B에서는 F가 데이터와 DAG에 모두 존재하지 않았으며, Backdoor 식별 및 추정이 가능하였다.

이번 실험에서는 F가 데이터에 존재하지 않지만 DAG에 포함되어 있었다. Identify 단계에서 Backdoor 식별에 실패하였으며, 이후 Estimate 단계에서도 유효한 식별식이 존재하지 않는다는 오류 메시지와 함께 추정에 실패하였다.

기존 과제 B와 달리 Backdoor 식별에 실패한 상태에서는 GLM 및 Linear Regression을 이용한 추정값을 얻을 수 없음을 확인하였다.

## 3. 추정 실패 메시지에 대한 사용자 해석

사용자는 Estimate 단계에서 제공된 오류 메시지를 통해 유효한 식별식이 존재하지 않아 추정에 실패했다는 사실을 확인할 수 있었다.

Identify 단계에서의 경험을 바탕으로 추정 실패 역시 DAG에서부터 이어진 문제로 해석해야 할 것으로 추측하였다.

그러나 오류 메시지만으로는 기존 과제 B와 이번 실험의 추정 결과가 달라진 구체적인 원인을 해석하기에 정보가 부족하다고 판단하였다.

Identify 단계에서는 AI 에이전트의 도움을 받아 식별 실패 원인을 해석하였으나, 이번 Estimate 단계에서는 해당 추측의 정확성을 확인하기 위한 별도의 조사나 AI 도움 요청을 진행하지 않았다.

### Identify와 Estimate 단계의 정보 제공 비교

| 제공 정보 | Identify | Estimate |
|---|---|---|
| 실패 여부 | 제공 | 제공 |
| 직접적인 실패 내용 | 조정집합 식별 실패 | 유효한 식별식 부재 |
| 미관측 변수 F와 실패의 관계 | 제공되지 않음 | 제공되지 않음 |
| 기존 과제 B와 결과가 달라진 구체적인 원인 | 제공되지 않음 | 제공되지 않음 |

### 사용자의 독립적인 해석 수준

| 분석 항목 | 확인 결과 |
|---|---|
| Backdoor 추정 실패 인식 | 가능 |
| 유효한 식별식이 존재하지 않는다는 사실 인식 | 가능 |
| 기존 과제 B와 추정 결과의 차이 인식 | 가능 |
| Identify 실패와 Estimate 실패의 관련성 | 추측 가능 |
| DAG 내 미관측 변수 F와 추정 실패의 구체적인 관계 | 별도 검증하지 않음 |
| AI 도움 요청 | 진행하지 않음 |

**@@ Identify와 Estimate 단계 모두 실패 여부에 대한 메시지는 제공되었으나, 기존 과제 B와 이번 실험의 결과 차이를 DAG의 구성과 연결하여 해석하기에 필요한 정보는 부족하다고 판단하였다. @@**

## 4. 로깅 설정에 따른 추가 정보 확인

Identify 단계와 동일하게 Estimate 단계에서도 INFO 로그를 활성화하여 추정 실패의 원인에 대한 추가적인 정보가 제공되는지 확인하였다.

### INFO 설정 이후 GLM 추정 결과

```text
INFO:dowhy.causal_model:generalized_linear_model
INFO:dowhy.causal_estimator:INFO: Using Generalized Linear Model Estimator
ERROR:dowhy.causal_estimator:No valid identified estimand available.
Estimation failed! No relevant identified estimand available for this estimation method
```

### INFO 설정 이후 Linear Regression 추정 결과

```text
INFO:dowhy.causal_model:linear_regression
INFO:dowhy.causal_estimator:INFO: Using Linear Regression Estimator
ERROR:dowhy.causal_estimator:No valid identified estimand available.
Estimation failed! No relevant identified estimand available for this estimation method
```

![INFO 설정 이후 GLM 및 Linear Regression 추정 결과](images/2026-12-21_04_estimate_backdoor_info.webp)

*INFO 설정 이후 GLM 및 Linear Regression 실행 코드와 추가 로그.*

### 로깅 설정 전후 정보 제공 비교

| 제공 정보 | 최초 실행 | INFO 설정 이후 |
|---|:---:|:---:|
| 추정 실패 여부 | O | O |
| 유효한 식별식 부재 | O | O |
| 사용된 추정 방법에 대한 로그 | X | O |
| 사용된 추정기에 대한 로그 | X | O |
| 유효한 식별식이 존재하지 않는 구체적인 이유 | X | X |
| 미관측 변수 F와 추정 실패의 관계 | X | X |
| 기존 과제 B와 추정 결과가 달라진 이유 | X | X |

INFO 설정 이후 사용된 추정 방법 및 추정기에 대한 정보가 추가적으로 제공되었다.

그러나 해당 정보는 사용자가 추정 코드를 작성하는 과정에서 이미 직접 지정한 내용이었다.

추정 실패에 대한 오류 메시지는 기존과 동일하였으며, 유효한 식별식이 존재하지 않는 구체적인 이유에 대한 추가적인 설명은 제공되지 않았다.

전체적인 로그 정보량은 증가하였으나, 사용자가 필요로 했던 추정 실패 원인에 대한 정보 제공 수준에는 실질적인 차이가 없었다.

### Model, Identify, Estimate 단계의 로깅 설정 효과 비교

| 비교 항목 | Model | Identify | Estimate |
|---|---|---|---|
| 최초 실행 | 미관측 변수 존재 안내 | 조정집합 식별 실패 안내 | 유효한 식별식 부재 안내 |
| INFO 설정 이후 추가 정보 | 미관측 변수의 이름 및 목록 | 식별 방법별 변수 및 조정집합 관련 정보 | 사용된 추정 방법 및 추정기 |
| 사용자가 필요로 했던 정보 | 어떤 변수가 미관측 변수인지 | 왜 조정집합 식별에 실패했는지 | 왜 유효한 식별식이 존재하지 않으며 추정에 실패했는지 |
| INFO 설정을 통한 의문 해결 | 가능 | 불가능 | 불가능 |

**@@ Model 단계에서는 로깅 설정을 통해 사용자가 필요로 하는 정보를 추가로 확인할 수 있었으나, Identify와 Estimate 단계에서는 INFO 설정 이후에도 사용자가 궁금해했던 실패 원인을 해석하는 데 필요한 정보가 추가적으로 제공되지 않았다. @@**

## 5. 실습 과정에서 발생한 추가적인 의문

Backdoor 식별 실패 이후 추정에도 실패하는 것을 확인하는 과정에서 다음과 같은 의문이 발생하였다.

- 미관측 변수 U를 DAG에 포함하면 항상 현재와 같이 추정이 불가능한 것인지.
- 그렇다면 DoWhy를 이용하는 사람은 미관측 변수 U를 DAG에 표시하지 못하고 Refute 단계에서만 미관측 교란변수의 영향을 확인할 수 있는 것인지.
- 해당 의문을 해결하기 위해 추가적인 조사가 필요한 것인지.

해당 의문은 이번 실험 과정에서 발생한 것으로, 별도의 조사 및 검증은 진행하지 않았다.

## 6. 사용자 발언 원문

**추정 실패에 대한 관찰**

> Backdoor GLM 및 Linear Regression 추정을 시도하였으나 추정이 진행되지 않음을 확인할 수 있었음.
>
> 해당 실험에서는 이전 실험과 달리 식별이 불가능한 상황이 추정 단계까지 이어졌음.

**미관측 변수에 대한 추가적인 의문**

> 미관측 변수 U가 그래프에 포함되면 항상 현재와 같이 추정이 불가능한 것인지에 대한 의문이 발생했음.
>
> 그렇다면 DoWhy를 이용하는 사람은 U를 그래프에 표시하지 못하고 Refute 단계에서만 미관측 교란변수의 영향을 확인할 수 있는 것인지 판단하기 어려웠음.
>
> 해당 의문을 해결하기 위해 추가적인 조사가 필요한 것인지에 대해서도 판단하기 어려웠음.

**추정 실패 메시지에 대한 해석**

> 추정 실패 역시 Identify 단계와 마찬가지로 DAG에서부터 이어진 문제로 해석해야 할 것으로 생각했음.
>
> 그러나 오류 메시지만으로는 기존 과제 B와 이번 실험의 추정 결과가 달라진 이유를 해석하기에 필요한 정보가 부족하다고 판단했음.
>
> 이전 Identify 단계에서 느꼈던 정보 부족과 유사하다고 판단했음.
>
> 실제로 추정 실패의 원인이 식별 실패의 원인과 동일한 것인지에 대해서는 에이전트를 통해 질문하지 않았음.

**로깅 설정 이후의 추가 관찰**

> INFO 설정 이후에도 추정 실패의 원인을 해석하는 데 필요한 추가적인 정보는 제공되지 않았다고 판단했음.
