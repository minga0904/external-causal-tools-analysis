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
