# 번외 · React 번외 4: 공식 문서와 디버깅으로 문제 해결하기

> 정규 챕터에 들어가지 않는 번외 자료예요. 처음 보는 오류를 만났을 때 짐작으로 고치지 않고, 브라우저가 적어 둔 단서를 모으고 공식 문서로 확인해서 혼자 원인을 찾는 순서를 봐요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 관련 챕터 | 번외 목록 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/extras/react-docs-debugging/react-docs-debugging-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/extras/react-docs-debugging/react-docs-debugging-slides.pdf) | [88 · React 9: useState와 useEffect](../../88-react-state-effect), [92 · React 13: 서버에서 메뉴 불러오기](../../92-react-fetch), [93 · React 14: 서버 데이터의 loading과 error 다루기](../../93-react-loading-error) | [번외 목록](../README.md) |

<!-- /curriculum:top -->

93까지 만든 우리 카페 앱(`~/my-cafe`, 파이썬 서버의 `api/menus.json`을 Vite proxy로 불러오고 loading과 error를 보여 주는 `MenuList`)을 그대로 써요. 93을 마쳤다면 언제 봐도 돼요.

## 이런 분께 맞아요

- 화면이 하얗게 비었는데 어디부터 봐야 할지 몰라요.
- Console의 빨간 글이 길어서 읽지 않고 닫아요.
- 검색해서 나온 코드를 붙였더니 다른 오류가 나요.
- AI에게 "안 돼요, 고쳐 주세요"라고만 물어요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | :---: | --- |
| 1. 왜 필요한가 | 3–5 | 짐작으로 고치다 막히는 장면, Console에 이미 적힌 원인, 문제를 푸는 네 단계 |
| 2. 오류 메시지 읽기 | 6–9 | 첫 줄과 내 파일 줄 읽기, 자주 보는 오류 문장 다섯, 오류가 나오는 세 곳, 멈춘 오류와 경고 |
| 3. 브라우저 도구로 단서 모으기 | 10–16 | Network 탭, 요청 한 줄의 Headers와 Response, 상태 번호 200·404·502, Throttling, React Developer Tools의 props와 state, 중단점 |
| 4. 공식 문서 읽기 | 17–22 | 질문마다 찾아갈 문서, react.dev의 Learn과 Reference, Reference 읽는 순서, Pitfall·Deep Dive·Note, Troubleshooting, 버전 맞추기 |
| 5. 검색과 AI에게 묻기 | 23–26 | 검색어 만들기와 믿는 순서, 기대·실제·해 본 것으로 묻기, 튜터 명령, AI 답을 문서로 확인하기 |
| 6. 실제 상황 | 27–29 | 404로 메뉴를 못 불러올 때, 가격 자리에 "원"만 남을 때, 정렬 버튼이 아무 일도 안 할 때 |
| 정리 | 30 | 증상마다 먼저 열 곳 |

## 핵심 개념

### 문제를 푸는 네 단계

1. 증상 보기: 화면이 어떻게 이상한지 정확히 봐요.
2. 단서 모으기: Console, Network, ⚛ Components, Sources에서 브라우저가 적어 둔 것을 봐요.
3. 이해하기: 공식 문서, 검색, AI로 왜 그런지 확인해요.
4. 고치고 다시 보기: 한 곳만 고치고 1로 돌아가요.

### Console 오류는 세 칸만 읽어요

```
Uncaught TypeError: menus.filter is not a function
    at MenuList (MenuList.tsx:15:23)
    at Object.react_stack_bottom_frame (react-dom_client.js?v=…)
```

1. 첫 줄: 오류 종류(`TypeError`)와 내용.
2. 내가 만든 파일이 나오는 첫 `at` 줄: `MenuList.tsx` 15번째 줄 23번째 칸.
3. `react-dom`이 붙은 줄은 React 안쪽이라 건너뛰어요.

`Uncaught`가 붙으면 그 컴포넌트를 그리지 못한 오류이고, 없으면 key 경고처럼 React가 알려 주는 경고예요. 둘 다 Console에서 사라질 때까지 고쳐요.

### 증상을 보면 먼저 열 곳

| 증상 | 먼저 열 곳 | 볼 것 |
| --- | --- | --- |
| 하얀 화면, 빨간 줄 | Console | 첫 줄, 내 파일:줄 |
| 안내 화면만 뜨고 데이터가 안 옴 | Network | 주소, 상태 번호, Response |
| 오류 없이 값이 이상함 | ⚛ Components | props와 state |
| 어느 줄에서 틀어지는지 모름 | Sources | 중단점, Scope |
| 왜 그런지 모름 | react.dev, MDN | Reference, Pitfall, Troubleshooting |
| 혼자 막힘 | AI, 튜터 | 기대, 실제, 해 본 것을 같이 주고 답은 문서로 확인 |

### 상태 번호

| 번호 | 뜻 | 다음에 볼 곳 |
| --- | --- | --- |
| 200 | 서버가 답했어요 | Response 칸의 내용, 내 코드 |
| 404 | 그 주소에 파일이 없어요 | fetch 주소의 철자, 서버 폴더 |
| 502 | Vite가 뒤의 서버(8000)에 닿지 못했어요 | 파이썬 서버가 켜져 있는지 |
| 500번대 | 서버 코드 안에서 오류가 났어요 | 서버 쪽 기록(백엔드 수업) |

### 공식 문서

| 궁금한 것 | 문서 |
| --- | --- |
| React 문법, hook, 컴포넌트 | react.dev (한국어판 ko.react.dev) |
| JavaScript, 브라우저 기능 | developer.mozilla.org |
| 개발 서버, proxy, 빌드 | vite.dev |
| 클래스 이름 | tailwindcss.com/docs |
| 타입, 빨간 밑줄 메시지 | typescriptlang.org |

react.dev의 Learn은 처음 배울 때 위에서 아래로 읽는 글이고, Reference는 쓰다가 궁금할 때 찾는 사전이에요. Reference 페이지는 맨 위 설명, Parameters와 Returns, Usage, Caveats, Troubleshooting 순서예요. 문서와 글을 읽기 전에 우리 프로젝트 버전(React 19, Tailwind 4)과 맞는지 먼저 봐요.

## 실습

93의 `~/my-cafe`와 `~/cafe-server`를 켜 둔 채 따라 해요.

1. 파이썬 서버와 Vite 개발 서버를 켜요.

    ```bash
    cd ~/cafe-server
    uv run python -m http.server 8000
    ```

    ```bash
    cd ~/my-cafe
    npm run dev
    ```

2. 브라우저에서 `http://localhost:5173`을 열고 F12를 눌러요. Network 탭을 연 다음 새로고침하고, Fetch/XHR을 눌러 `menus.json` 두 줄(개발 중에만 두 번)과 상태 번호 200을 봐요.
3. `menus.json` 줄을 누르고 Response 탭에서 서버가 보낸 배열을 봐요.
4. `MenuList.tsx`의 fetch 주소를 `/api/menu.json`으로 바꾸고 저장해요. 화면의 오류 안내, Console의 `서버 응답 오류: 404`, Network의 404 줄을 차례로 확인하고 주소를 되돌려요.
5. 파이썬 서버를 `Ctrl+C`로 끄고 새로고침해서 Network의 502를 봐요. 서버를 다시 켜고 다시 시도 버튼을 눌러요.
6. Network 탭 위의 No throttling을 느린 속도로 바꾸고 새로고침해서 loading 화면을 봐요. 다 보면 No throttling으로 되돌려요.
7. Chrome 웹 스토어에서 React Developer Tools(만든 곳 Meta)를 설치하고, ⚛ Components 탭에서 `MenuCard`의 props와 `MenuList`의 state를 봐요.
8. `const data = await res.json();` 바로 아래에 `debugger;`를 적고 저장한 뒤, F12를 연 채 새로고침해서 Sources의 Scope 칸을 봐요. 다 보면 `debugger;` 줄을 지워요.

## 명령어 요약

| 하고 싶은 일 | 방법 |
| --- | --- |
| 개발자 도구 열기 | `F12` (Mac `Cmd+Option+I`) |
| 오류가 난 줄로 가기 | Console의 `파일:줄:칸` 글자 누르기 |
| fetch 요청만 보기 | Network 탭의 Fetch/XHR |
| 느린 서버 흉내 | Network 탭의 No throttling을 느린 속도로 |
| 컴포넌트 값 보기 | React Developer Tools의 ⚛ Components |
| 그 줄에서 멈추기 | `debugger;` 또는 Sources의 줄 번호 누르기 |
| 이어서 실행, 한 줄 넘기기 | `F8`, `F10` |
| 버전 확인 | `npm ls react` |
| 튜터에게 오류 묻기 | `/error 오류 문장` |

## 문제 해결

| 증상 | 해결 |
| --- | --- |
| Network 목록이 비어 있어요 | 탭을 연 다음 새로고침해요. 열기 전에 오간 요청은 기록되지 않아요 |
| 새로고침하면 Console이 지워져요 | Console이나 Network의 Preserve log를 켜요 |
| ⚛ Components 탭이 없어요 | React Developer Tools를 설치하고 F12를 닫았다 다시 열어요 |
| `debugger;`에서 멈추지 않아요 | F12가 열려 있을 때만 멈춰요 |
| 계속 느려요 | Network 탭의 Throttling을 No throttling으로 되돌려요 |
| 검색 결과 코드가 안 맞아요 | 글의 날짜와 버전을 보고, 공식 문서에서 다시 찾아요 |

## 강사용

- 앱 화면은 이 프로젝트를 `npm run dev`로 띄우고 실제 Chromium에서 찍었어요(Vite 8.4.2, React 19.3.1, Tailwind 4.3.5, Node.js v22.23.5로 만들었고 수업은 Node.js 26이에요). Console 줄, 소스 맵으로 바꾼 줄 번호, Network 줄과 Response, 멈춘 자리의 Scope, 컴포넌트 나무와 props, state는 `tools/demo.js`가 개발자 도구 프로토콜로 받은 실제 값(`tools/out/res.json`)이에요. F12 칸 모양은 그림이에요.
- 느린 서버 화면은 개발자 도구 프로토콜로 요청마다 2초를 늦춰서 찍었어요. Throttling 메뉴 이름은 Chrome 버전마다 조금 달라요.
- react.dev 화면은 react.dev 원본 소스(github.com/reactjs/react.dev, CC BY 4.0)의 제목과 문장을 그대로 옮겨 그린 그림이에요.
- 가격이 "원"만 나오는 장면은 연습용으로 `menus.json`의 `price`를 `cost`로 바꿔 만들었어요. 메뉴가 객체로 감싸인 장면(`{"menus": [...]}`)도 같은 방식이에요.
- 5파트 a3의 AI 답은 설명을 위해 지어낸 예시라고 장에 적었어요. 튜터의 실제 답은 질문마다 달라서 옮기지 않았어요.
- 다시 만들기: 챕터 폴더에서 `python3 tools/pages.py` 뒤 `node tools/demo.js`로 캡처하고, `python3 tools/gen.py slides`, `node ../../tools/build_player.js slides react-docs-debugging-slides.html`, `node ../../tools/export.js slides react-docs-debugging-slides.pdf`를 차례로 쳐요.

<!-- curriculum:nav -->

[커리큘럼](../../README.md) · [번외 목록](../README.md)

<!-- /curriculum:nav -->
