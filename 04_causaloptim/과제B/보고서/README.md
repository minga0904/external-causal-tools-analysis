# causaloptim 과제 B 조사 보고서

조사 시작일: 2026.12.28

## 0. 사전 준비

### 0-1. 조사 환경

| 항목 | 내용 |
|---|---|
| 실행 환경 | 개인 Windows PC |
| R 버전 | 4.6.2 |
| 사용 환경 | RStudio |
| causaloptim 버전 | 1.0.0 |
| R 및 RStudio 설치 여부 | 기존 설치 완료 |
| causaloptim 사용 경험 | 없음 |

### 0-2. 사용자의 사전 지식

대학교 수업을 통해 R을 학습한 경험이 있으며, 학습 범위는 R 강의자료 5~8장 수준이다.

- R 기본 문법
- 벡터, 리스트, 팩터, 행렬, 배열, 데이터프레임
- 데이터 불러오기 및 저장
- 패키지 설치 및 호출
- 조건문, 반복문 및 함수
- 기본적인 데이터 시각화

causaloptim은 이번 조사에서 처음 사용하는 도구이며, 이전에 관련 문서나 사용 예시를 찾아본 경험은 없다.

### 0-3. 조사 범위

causaloptim은 과제 B만 수행하며, 다음 항목을 중점적으로 확인한다.

- 설치 과정 및 소요 시간
- DAG 및 인과적 질문 입력 방법
- 인과효과 구간에 대한 해석 안내 여부
- 인과효과 구간에 참값 0.080이 포함되는지
- 실무 결정에 사용할 수 있을 정도로 구간이 좁은지

## 1. 진입 비용

### 1-1. 최초 사용 안내 자료 탐색

Google에서 `how to use caualoptim` 검색어를 사용하였다.

| 구분 | 자료 | 확인 내용 |
|---|---|---|
| ① | CRAN — Shiny App 사용 안내 | Shiny App 사용 방법 확인 |
| ② | causaloptim 패키지 설명서 PDF | 발견하였으나 읽지 않음 |
| ③ | Web-R — causaloptim 패키지 안내 | 설치 방법 및 사용 예시 확인 |

참고 자료:

① https://cran.r-project.org/web/packages/causaloptim/vignettes/shinyapp.html

② https://cran.stat.unipd.it/web/packages/causaloptim/causaloptim.pdf

③ https://www.web-r.org/r-ecosystem/packages/causaloptim/#install

### 1-2. 설치 안내 자료 선택 및 사용자 어려움

첫 번째 자료는 Shiny App의 사용 방법을 설명하고 있었으며, 세 번째 자료는 패키지 설치부터 사용 예시까지 전체적으로 정리되어 있었다. 사용자는 세 번째 자료를 참고하여 패키지 설치를 진행하였다.

**사용자 발언**

> 첫 번째 링크는 Shiny App 사용에 대한 설명이었고, 두 번째는 아직 읽지 않았다. 세 번째 링크는 설치부터 사용 예시까지 전체적으로 정리되어 있고 설치 방법이 바로 보여서 참고하였다.
>
> Shiny App에 대한 설명을 읽었을 때 기존에 사용하던 RStudio와 달라서 어떤 방식이 원래 causaloptim의 사용 방식인지 구분이 되지 않았다. 그래서 일단 설치부터 진행하였다.

패키지 설치 이전에 causaloptim의 실행 방식을 명확하게 구분하지 못하였으며, 사용 방식을 결정하기 전에 설치부터 진행하였다.

### 1-3. 패키지 설치 및 실행 환경

```r
install.packages("causaloptim")
library(causaloptim)
packageVersion("causaloptim")
```

실행 결과: `[1] '1.0.0'`

설치된 causaloptim의 버전이 참고한 사이트의 버전과 동일한 것을 확인하였다. RStudio의 Packages 목록에서 causaloptim 패키지가 설치되어 있으며 체크되어 있는 것을 확인하였다.

| 항목 | 결과 |
|---|---|
| 패키지 설치 | 성공 |
| 패키지 호출 | 성공 |
| 버전 확인 | 성공 |
| 설치된 버전 | 1.0.0 |

기존 R 수업에서 패키지 설치 및 호출 방법을 학습하였기 때문에 설치 과정에서 특별히 어려운 부분은 없었다.

### 1-4. 패키지 호출 메시지에 대한 이해 부족

```text
The following objects are masked from 'package:stats':
    decompose, spectrum

The following object is masked from 'package:base':
    union
```

- 발생 시점: 패키지 호출 과정
- 어려움: `masked from` 메시지의 정확한 의미를 알지 못하였다.
- 최초 대응: 기존 R 사용 경험과 설치 상태 확인을 근거로 오류가 아니라고 판단하였다.
- 실행에 미친 영향: 패키지 설치 및 호출을 중단하지 않았다.

**사용자 발언**

> 해당 메시지의 정확한 의미는 몰랐지만 오류는 아니라고 생각했다. 이전에 다른 패키지를 설치할 때에도 비슷한 메시지가 나왔는데, 패키지를 설치하거나 사용하는 데 문제가 없었기 때문에 이번에도 그냥 넘어갔다. RStudio의 Packages 목록에서 해당 패키지가 설치되어 있고 체크되어 있는 것도 확인하였다.

### 1-5. 설치 소요 시간

| 항목 | 소요 시간 |
|---|---|
| 최초 자료 탐색부터 패키지 설치 및 버전 확인까지 | 15분 미만 |
| 자료 탐색 시간 | 별도 측정하지 않음 |
| 패키지 설치 시간 | 별도 측정하지 않음 |
| R 및 RStudio 설치 시간 | 기존 설치 환경이므로 제외 |

소요 시간은 별도로 시간을 측정한 값이 아닌 사용자의 추정값이다.

### 1-6. 외부 학습 자료 탐색

DAGitty 및 DoWhy 조사 때와 달리 YouTube에서 causaloptim의 사용 방법을 설명하는 영상을 찾기 어려웠다.

발견한 영상: https://www.youtube.com/watch?v=12gb1GQCd4I

**사용자 어려움**

- causaloptim을 사용하는 실습 영상을 찾기 어려웠다.
- 발견한 인과추론 영상이 causaloptim을 사용하는 영상인지 구분하기 어려웠다.

### 1-7. 실행 방식 선택

추가적인 자료 탐색 과정에서 다음 R Journal 논문을 발견하였다.

https://rjournal.github.io/articles/RJ-2023-083/

해당 자료에서 causaloptim에는 Shiny로 구현된 GUI가 포함되어 있으며, 사용자의 기본 웹 브라우저에서 인터페이스를 실행할 수 있다는 설명을 확인하였다.

**사용자 발언**

> 현재 Shiny를 사용해 볼 생각이다. 지금까지 찾은 사용 예시가 모두 Shiny에 대한 예시이기 때문에 내가 직접 따라 해 볼 수 있는 방법이라고 생각하였다. 또한, 과제 명세서에도 Shiny GUI가 명시되어 있었다.
>
> 만약 명세서에 해당 내용이 없었더라도, 내가 찾은 사용 예시가 모두 Shiny에 대한 예시였기 때문에 Shiny를 선택했을 것이다.

## 2. Shiny GUI 실행

### 2-1. 실행 방법 탐색

네이버에서 `Shiny 사용방법`을 검색하고 검색 결과 상단의 AI 브리핑을 참고하였다.

- R과 RStudio가 설치되어 있어야 한다.
- UI는 화면 구성을 담당하며, Server는 데이터 처리 및 계산을 담당한다.
- `app.R` 하나에 작성하거나 `ui.R`과 `server.R`로 분리할 수 있다.
- `library(shiny)`로 패키지를 불러온 뒤 `runApp()` 명령어로 실행한다.

사용자는 해당 안내에 따라 RStudio에서 실행을 시도하였다.

### 2-2. 실행 시도 및 오류

첫 번째 실행 시도:

```r
library(shiny)
runApp()
```

```text
Error in `shinyAppDir()`:
! App dir must contain either app.R or server.R.
Run `rlang::last_trace()` to see where the error occurred.
```

두 번째 실행 시도:

```r
package(shiny)
```

```text
package(shiny)에서 다음과 같은 에러가 발생했습니다:
함수 "package"를 찾을 수 없습니다
```

세 번째 실행 시도:

```r
package(shinyApp())
```

```text
package(shinyApp())에서 다음과 같은 에러가 발생했습니다:
함수 "package"를 찾을 수 없습니다
```

| 실행 명령어 | 결과 |
|---|---|
| `library(shiny)` | 성공 |
| `runApp()` | 실패 |
| `package(shiny)` | 실패 |
| `package(shinyApp())` | 실패 |

### 2-3. 오류 메시지에 대한 사용자 판단

사용자는 최초 실행 과정에서 출력된 `app.R` 또는 `server.R` 관련 오류 메시지의 의미를 이해하지 못하였다.

**사용자 발언**

> 오류 메시지를 봤지만 무슨 의미인지 잘 모르겠었다. 서버도 R 환경인데 앱이 따로 필요한 것인지 의문이 들었다.

- 발생 시점: Shiny GUI 실행 과정
- 어려움: 일반적인 Shiny 실행 방법으로 causaloptim의 GUI를 실행하지 못하였다.
- 오류 메시지 이해 여부: 이해하지 못함.
- 오류 원인 파악 여부: 파악하지 못함.
- 최초 대응: 다른 명령어를 사용하여 추가 실행을 시도하였다.

### 2-4. 참고 자료 변경 및 실행 성공

일반적인 Shiny 사용 방법을 참고하여 실행하는 과정에서 오류가 반복적으로 발생하자, 최초에 발견하였던 CRAN의 causaloptim Shiny App 사용 안내를 다시 참고하였다.

https://cran.r-project.org/web/packages/causaloptim/vignettes/shinyapp.html

해당 자료를 참고하여 다시 실행한 결과 성공하였다.

**사용자 발언**

> 오류 메시지의 의미는 잘 모르겠었다. 그래서 일단 CRAN의 causaloptim Shiny App 사용 안내를 다시 참고하여 시도하였고, 실행에 성공하였다.

| 항목 | 결과 |
|---|---|
| 일반적인 Shiny 실행 안내를 참고한 실행 | 실패 |
| causaloptim 전용 사용 안내를 참고한 실행 | 성공 |
| 오류 원인에 대한 이해 | 파악하지 못함 |
| 실행 실패에 대한 대응 | 참고 자료 변경 |
| 실행 방법 탐색 및 첫 화면까지의 소요 시간 | 아직 기록하지 않음 |

오류 메시지를 이해하고 원인을 해결한 것이 아니라, 참고 자료를 변경하여 실행에 성공하였다.
