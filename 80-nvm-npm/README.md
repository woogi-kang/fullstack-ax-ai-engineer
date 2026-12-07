# 80 · nvm과 npm으로 프로젝트 준비하기

> 66번에서는 `node main.js`로 파일 하나를 실행했어요. 이번에는 짝과 Node 버전을 맞추고, 빈 폴더에 프로젝트 이름과 실행 명령을 남겨요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/80-nvm-npm/nvm-npm-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/80-nvm-npm/nvm-npm-slides.pdf) | [78 · JS 13: 동기와 비동기, 기다리는 일을 순서대로](../78-js-async) | 준비 중 |

<!-- /curriculum:top -->

## 학습 목표

- 현재 Node 버전과 npm 버전을 각각 확인해요.
- `npm init`의 질문에 답하고, 생긴 파일에서 프로젝트 이름과 버전을 찾아요.
- `scripts`에 이름을 붙여 둔 명령을 실행해요.

## 시작하기 전에

66번의 Node.js, 72번의 JSON 큰따옴표와 쉼표를 다시 써요. 이 교안에서 실행한 버전은 Node.js 26.14.0과 npm 11.21.3이에요. 수업에서 다른 버전을 지정하면 그 숫자로 맞춰요.

| 환경 | nvm 처음 준비하기 | 설치 확인 | 설치된 Node 목록 |
| --- | --- | --- | --- |
| macOS · zsh | nvm-sh의 Install & Update Script 안내를 따라 설치하고 VS Code 터미널을 새로 열어요. | `command -v nvm` | `nvm ls` |
| Windows · PowerShell | NVM for Windows 공식 설치 안내에서 내 PC에 맞는 설치 프로그램을 받아요. 설치를 마치면 터미널을 새로 열어요. | `nvm version` | `nvm list` |

66번에서 설치한 Node가 이미 있다면 버전을 바꾼 뒤 `node -v`를 확인해요. Windows에서 값이 그대로면 PowerShell에서 `where.exe node`를 쳐서 어떤 설치 경로가 먼저 잡히는지 봐요. 기존 Node와 경로가 겹칠 때는 Windows용 설치 안내의 이전 설치 항목을 따라요. 폴더를 만드는 실습부터는 Windows에서도 Git Bash를 써요.

[macOS 설치 안내](https://github.com/nvm-sh/nvm#install--update-script) · [Windows 설치 안내](https://github.com/nvm-windows/nvm)

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~2 | 내 터미널에서 버전 확인하기 |
| 1 · 도구 구분하기 | 3~4 | nvm, Node.js, npm의 역할과 운영체제별 준비 |
| 2 · Node 버전 맞추기 | 5 | 사용할 버전 고르기 |
| 3 · npm 프로젝트 시작하기 | 6~10 | 질문에 답하고 name, version, scripts 읽기 |
| 4 · 오류 읽기 | 11 | dev를 찾을 수 없을 때 |
| 5 · 실제 상황 | 12~15 | 짝과 버전 맞추기, 메뉴 파일에 실행 명령 붙이기 |
| 정리 | 16 | 버전, 파일, 명령을 어디서 확인할지 고르기 |

## 핵심 개념

`nvm use`로 Node 버전을 선택하면 `node -v`로 결과를 확인할 수 있어요. `npm -v`는 npm 자체의 버전이에요. `package.json`의 `version`은 내가 만드는 프로젝트의 버전이에요.

`scripts`는 명령에 이름을 붙여 두는 자리예요. 예를 들어 `"menu": "node menu.js"`라고 적으면 `npm run menu`가 `node menu.js`를 실행해요.

## 실습

### 1. 짝과 Node 버전 맞추기

`node -v`로 지금 버전을 읽어요. 위 표에서 운영체제에 맞는 목록 명령을 골라요. 26.14.0이 목록에 없으면 먼저 받아요.

```bash
nvm install 26.14.0
```

목록에 있으면 바로 선택해요.

```bash
nvm use 26.14.0
node -v
npm -v
```

Mac에서 확인한 출력이에요. Windows에서는 선택 안내 문구가 다를 수 있어요.

```
Now using node v26.14.0 (npm v11.21.3)
v26.14.0
11.21.3
```

### 2. 빈 폴더에서 npm init 해 보기

아래 명령은 macOS 터미널과 Windows Git Bash에서 같아요. Windows에서 새 Git Bash를 열었다면 `node -v`를 한 번 더 확인해요.

```bash
cd ~
mkdir npm-practice
cd npm-practice
ls
```

이미 같은 이름의 폴더가 있으면 그 안을 확인해요. 파일이 들어 있다면 다른 이름으로 빈 폴더를 만들어요. 처음 만드는 폴더에서는 `ls`에 아무것도 나오지 않아요.

```bash
npm init
```

`package name: (npm-practice)`에서 Enter를 누르면 괄호 안 이름을 써요. 이어지는 질문도 기본값으로 넘겨요. 마지막 `Is this OK? (yes)`에서 내용을 확인하고 Enter를 누른 뒤 파일 목록을 봐요.

```bash
ls
```

```
package.json
```

VS Code에서 이 폴더를 열고 `package.json`을 눌러요. `name`은 폴더 이름에서 가져왔고 `version`은 처음 제안한 `1.0.0`이에요. `main`에 적힌 `index.js` 파일은 아직 없어요.

### 3. 등록된 명령 찾기

```bash
npm run
```

```
Lifecycle scripts included in npm-practice@1.0.0:
  test
    echo "Error: no test specified" && exit 1
```

기본값으로 만든 폴더에서 `npm run dev`를 해 보면 `npm error Missing script: "dev"`가 나와요. 파일의 `scripts`에 어떤 이름이 있는지 확인해요.

### 4. 오늘의 메뉴에 실행 명령 붙이기

`package.json` 옆에 `menu.js`를 만들고 저장해요.

```javascript
console.log("오늘의 메뉴: 라떼");
```

```bash
node menu.js
```

```
오늘의 메뉴: 라떼
```

이제 `package.json`에서 **scripts 항목만** 아래 모양으로 고쳐요. 기존 `test` 줄 끝에 쉼표를 찍고 `menu` 줄을 더해요. 뒤에 다른 항목이 있으면 닫는 중괄호 뒤의 기존 쉼표도 남겨요.

```json
"scripts": {
  "test": "echo \"Error: no test specified\" && exit 1",
  "menu": "node menu.js"
}
```

저장하고 내가 붙인 이름을 불러요.

```bash
npm run menu
```

```
> npm-practice@1.0.0 menu
> node menu.js

오늘의 메뉴: 라떼
```

혼자 확인해 봐요. 메뉴를 모카로 바꾼 뒤 같은 명령을 쳐요. 마지막 줄만 `오늘의 메뉴: 모카`로 바뀌면 돼요.

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `node -v` | 지금 실행되는 Node 버전을 봐요. |
| `npm -v` | npm 버전을 봐요. |
| `nvm install 26.14.0` | 지정한 Node 버전을 설치해요. |
| `nvm use 26.14.0` | 설치한 버전을 선택해요. |
| `npm init` | 질문에 답해 프로젝트 설정 파일을 만들어요. |
| `npm run` | 이 프로젝트에서 부를 수 있는 명령 이름을 봐요. |
| `npm run menu` | 이 실습에서 등록한 메뉴 출력 명령을 실행해요. |

## 문제 해결

| 보이는 메시지나 증상 | 확인할 곳 |
| --- | --- |
| `N/A: version "v25.0.0" is not yet installed.` | macOS에서 설치하지 않은 버전을 골랐을 때의 예예요. 수업 버전을 다시 확인하고 그 버전을 설치해요. |
| `npm error code ENOENT` | 오류가 가리키는 파일을 읽지 못했어요. `pwd`와 `ls`로 현재 위치를 확인하고 `package.json`이 있는 폴더로 이동해요. |
| `npm error Missing script: "dev"` | `npm run`으로 목록을 봐요. 이번 실습에서 직접 등록하는 이름은 `menu`예요. |
| 파일을 수정한 뒤 JSON을 읽지 못해요. | `test`와 `menu` 사이의 쉼표, 마지막 줄 뒤의 쉼표, 큰따옴표를 확인해요. |

## 강사용

슬라이드는 `slides/deck.json` 순서대로 읽어요. `tools/gen.py`가 각 장과 발표자 노트를 만들어요. 표지와 VS Code 화면은 78번의 배치를 따랐어요. 9쪽에서 프로젝트 버전을, 14쪽에서 추가한 menu 줄을 편집기 안에서 짚어요. 질문과 출력은 macOS에서 기본값으로 진행한 `npm init`과 실제 실행 결과를 옮겼어요. 수강생 PC의 npm 버전이나 개인 설정에 따라 질문과 기본값이 달라질 수 있어요.

```bash
python3 tools/gen.py
node ../tools/build_player.js slides nvm-npm-slides.html
node ../tools/export.js slides nvm-npm-slides.pdf
node ../tools/check.js slides shots
node ../tools/boxcheck.js slides
node ../tools/playshots.js nvm-npm-slides.html shots-play
```

다음 Vite 실습은 새 프로젝트 폴더에서 시작해요. 다음 시간에 두 `package.json`을 비교하니 `npm-practice` 폴더를 남겨 둬요. [npm init 공식 문서](https://docs.npmjs.com/cli/v11/commands/npm-init/)

<!-- curriculum:nav -->

[← 이전: 78 · JS 13: 동기와 비동기, 기다리는 일을 순서대로](../78-js-async) · [커리큘럼](../README.md)

<!-- /curriculum:nav -->
