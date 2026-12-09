# 번외 · React 번외 2: React 렌더링 원리

> 정규 챕터에 들어가지 않는 번외 자료예요. 86부터 93까지 props, map, useState, useEffect, fetch를 빠르게 지나오면서 "왜 이렇게 되지?"를 묻고 넘어갈 시간이 없었어요. 이 번외는 버튼을 한 번 눌렀을 때 React 안에서 일어나는 일을 계기, 렌더, 비교, 반영, effect 다섯 단계 그림 하나로 정리해요. 새로 칠 코드는 거의 없고, 지금까지 만든 카페 앱에 `console.log`를 붙여 속을 들여다봐요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 관련 챕터 | 번외 목록 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/extras/react-rendering/react-rendering-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/extras/react-rendering/react-rendering-slides.pdf) | [86 · React 7: props로 값 넘기기](../../86-react-props), [87 · React 8: map으로 컴포넌트 여러 개 그리기](../../87-react-lists), [88 · React 9: useState와 useEffect](../../88-react-state-effect), [89 · React 10: 부모 함수를 자식에서 부르기](../../89-react-function-props), [92 · React 13: 서버에서 메뉴 불러오기](../../92-react-fetch), [93 · React 14: 서버 데이터의 loading과 error 다루기](../../93-react-loading-error) | [번외 목록](../README.md) |

<!-- /curriculum:top -->

93까지 따라 했다면 언제 봐도 돼요. 예제는 93의 `~/my-cafe` 카페 앱이에요.

## 이런 분께 맞아요

- 담기 한 번에 Console에 컴포넌트 이름이 줄줄이 찍혀서 걱정돼요.
- `let`으로 센 숫자가 화면에 안 올라가고, `set` 바로 다음 줄의 값이 한 박자 늦는 까닭을 설명하지 못해요.
- 개발 중에 Console 줄이 두 번씩 찍히는 게 이상해요.
- 93에서 `try`를 `async` 함수 밖에 두면 `catch`가 안 불리는 까닭을 시간 순서로 보고 싶어요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | :---: | --- |
| 1. 왜 필요한가 | 3–5 | 담기 한 번에 렌더 16줄, 수업에서 만난 수수께끼 넷, 다섯 단계 큰 그림 |
| 2. 렌더는 함수를 다시 부르는 일 | 6–10 | 누를 때마다 App이 처음부터, 렌더 한 번은 사진 한 장(화면 = App(state)), `let`과 state, `set`은 다음 렌더 부탁, JSX는 화면을 적은 객체 |
| 3. 비교하고 바뀐 곳만 반영 | 11–14 | 함수 8개와 DOM 1곳, 지난 설계도와 한 칸씩 견주기, 안에서 만든 컴포넌트는 지우고 새로, `key`로 짝 짓기 |
| 4. 누가 다시 렌더링되나 | 15–17 | App의 state면 아래 모두, MenuList의 state면 그 아래만, StrictMode와 `npm run build` 뒤 `npm run preview` |
| 5. useEffect의 시간표 | 18–21 | 그린 다음에 effect, 정리가 먼저, 대괄호가 정하는 실행 표, fetch 시간표, 93의 `try`가 끝나 버린 시간표 |
| 6. React DevTools로 보기 | 22–23 | Components 탭의 나무와 hooks, 렌더될 때 테두리 그리기 |
| 7. 오류와 함정 | 24–26 | `push`로 고친 배열, 렌더 중에 바깥 값 바꾸기, effect 안 타이머의 옛값 |
| 8. 실제 상황 | 27–28 | 담기 한 번과 검색 한 글자를 다섯 단계로 따라가기 |
| 정리 | 29 | 막혔을 때 떠올릴 그림 |

## 핵심 개념

### 다섯 단계

버튼 하나를 누르면 React 안에서 이 순서로 일이 일어나요.

1. 계기: `set` 함수가 불려요. 클릭, 입력, 서버의 답이 계기가 돼요.
2. 렌더: React가 컴포넌트 함수를 처음부터 다시 불러 JSX를 돌려받아요.
3. 비교: 새 JSX를 지난번 JSX와 한 칸씩 견줘요.
4. 반영: 달라진 곳만 실제 DOM에 고쳐 써요.
5. effect: 브라우저가 화면을 그린 다음에 `useEffect`에 맡긴 일을 해요. 새 effect 전에 지난 effect의 정리 함수가 먼저 돌아요.

담기를 한 번 누르면 Console에는 렌더 16줄(컴포넌트 8개, 개발 중이라 두 번씩)이 찍히지만, DOM에서 실제로 바뀐 곳은 장바구니 글자 하나예요.

### 렌더 한 번은 사진 한 장

렌더할 때 React는 그 순간의 state를 함수에 넣어요. 함수 안의 값은 그 렌더 동안 바뀌지 않아요.

| 장면 | 까닭 |
| --- | --- |
| `let clicks`를 올려도 화면이 그대로 | 변수를 바꿔도 렌더가 일어나지 않고, 다음 렌더에서 `let clicks = 0`이 다시 실행돼요 |
| `setCount(count + 1)`을 세 번 적어도 1 | 세 줄 모두 이 렌더의 사진 `count = 0`을 봐요. 앞 값에 더하려면 `setCount((prev) => prev + 1)` |
| `set` 바로 다음 줄의 `console.log`가 옛값 | 바뀐 값은 다음 렌더의 함수가 받아요 |
| `push`로 고친 배열을 `set`에 넣으면 그대로 | 같은 배열이 다시 들어와서 React가 렌더를 건너뛰어요. `[...cart, "라떼"]`처럼 새 배열을 넣어요 |

### 누가 다시 렌더링되나

state가 바뀐 컴포넌트와 그 아래 자식이 렌더돼요. props가 없는 `Footer`도 부모가 렌더되면 같이 불려요. 검색어 state는 `MenuList`에 있어서 검색칸에 글자를 치면 `App`, `Header`, `Footer`는 불리지 않아요. 렌더가 많아 보여도 함수를 부르는 건 빠르고 DOM은 바뀐 곳만 고쳐서 대부분 괜찮아요.

### 개발 중에 두 번씩 찍히는 까닭

`main.tsx`의 `<StrictMode>`가 개발 서버(`npm run dev`)에서만 컴포넌트를 한 번 더 렌더해 보고, effect를 붙였다 떼었다 다시 붙여 봐요. 렌더 중에 바깥 값을 바꾸는 실수를 찾아 주려는 거예요. `npm run build` 뒤 `npm run preview`로 연 페이지에서는 한 번씩 찍혀요.

## 실습

93의 `~/my-cafe`에서 해요. 파이썬 서버(`~/cafe-server`)와 `npm run dev`를 켜 둔 채로 시작해요.

1. 컴포넌트마다 함수 맨 위에 한 줄씩 붙여요.

   ```tsx
   console.log("MenuCard 렌더", name);
   ```

2. F12 Console을 열고 담기를 눌러요. 어떤 컴포넌트가 몇 번 찍히는지 세어 봐요.
3. Elements 탭으로 바꾸고 다시 담기를 눌러요. 장바구니 글자만 보라색으로 깜박이는지 봐요.
4. 검색칸에 `모`를 쳐요. Console에 `MenuList`와 모카 카드만 찍히는지 봐요.
5. Chrome 웹 스토어에서 React Developer Tools를 추가하고 F12를 다시 열어요. ⚛ Components 탭에서 `MenuList`를 골라 hooks의 state를 보고, 톱니바퀴 › General의 Highlight updates when components render.를 켠 채 담기와 검색을 해 봐요.
6. 개발 서버를 끄고 빌드한 페이지를 열어요. Console 줄이 한 번씩 찍히는지 봐요.

   ```bash
   npm run build
   ```

   ```bash
   npm run preview
   ```

7. 다 보고 나면 붙인 `console.log` 줄을 지워요.

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `npm run dev` | 개발 서버를 켜요(StrictMode가 두 번씩 실행해 봐요) |
| `npm run build` | 배포용 파일을 `dist`에 만들어요 |
| `npm run preview` | 빌드한 `dist`를 `http://localhost:4173`에서 열어요 |

## 문제 해결

| 증상 | 확인할 것 | 덱 |
| --- | --- | --- |
| 화면이 안 바뀌어요 | `set`을 불렀나요? 새 배열, 새 객체를 넣었나요? | 2, 7파트 |
| 값이 한 박자 늦어요 | 그 렌더의 사진이에요. 다음 렌더에서 바뀌어요 | 2파트 |
| 입력칸 글자나 커서가 사라져요 | 컴포넌트를 다른 컴포넌트 안에서 만들었나요? `key`가 순서 번호인가요? | 3파트 |
| 렌더가 너무 많이 찍혀요 | 부모가 렌더되면 자식도 같이 렌더돼요. DOM은 바뀐 곳만 고쳐요 | 4파트 |
| Console이 두 번씩 찍혀요 | 개발 중 StrictMode예요. 빌드하면 한 번이에요 | 4파트 |
| effect 안의 값이 옛값이에요 | 대괄호와 `prev`를 확인해요 | 5, 7파트 |
| `catch`가 안 불려요 | 오류가 나는 `await` 줄이 `try` 안에 있나요? | 5파트 |

## 강사용

- 화면, Console 줄, DOM 변화는 `tools/pages.py`(상태 17가지)와 `tools/demo.js`로 만들어요. 93의 카페 앱 코드를 임시 폴더의 `my-cafe`에 두고 Prettier 3.8.1과 `tsc`를 거친 뒤 Vite 8.4.2 개발 서버, React 19.3.1, TypeScript 7.0.2, Tailwind 4.3.5, Playwright Chromium으로 실제로 실행해 찍었어요. Node.js는 v22.23.5로 돌렸고 수업은 26이에요.
- DOM 변화는 MutationObserver로 기록한 실제 값이에요. 값이 그대로인 기록은 뺐어요.
- 시간표의 ms는 Playwright가 Console 메시지를 받은 시각이에요. fetch 시간표는 Playwright로 `/api` 요청을 1초 늦춰서 찍었어요.
- React DevTools 화면은 실제 확장을 띄우지 못해서, 실행 중인 앱에서 읽은 컴포넌트 나무와 hooks 값으로 그렸어요. Elements 탭 깜박임도 Chrome 모양을 따라 그린 그림이에요.
- 빌드 화면(`npm run preview`)은 `npm run build` 뒤 4173번에서 찍었어요.
- 덱 다시 만들기: 이 폴더에서 `python3 tools/pages.py`, `node tools/demo.js`(일부만은 `ONLY=log,fx node tools/demo.js`), `python3 tools/gen.py slides`, `node ../../tools/build_player.js slides react-rendering-slides.html`, `node ../../tools/export.js slides react-rendering-slides.pdf` 순서예요.
- 깊은 내용(Fiber 구조, 배치 처리의 세부, `memo` `useMemo` `useCallback` 사용법, 서버 컴포넌트, 동시성 기능)은 다루지 않아요. `memo`는 이름만 나와요.

<!-- curriculum:nav -->

[커리큘럼](../../README.md) · [번외 목록](../README.md)

<!-- /curriculum:nav -->
