# 번외 · React 번외 3: 상태 관리 설계

> 정규 챕터에 들어가지 않는 번외 자료예요. 88부터 93까지 카페 앱에 값이 하나씩 늘었어요. 카드의 잔 수, 장바구니, 서버에서 받은 메뉴, loading과 error, 검색어와 분류예요. 수업에서는 그때마다 자리를 정해 줬지만, 왜 그 자리인지 나란히 놓고 본 적은 없었어요. 이 번외는 값이 사는 집 다섯 곳(컴포넌트, 가까운 부모, 주소, localStorage, 서버)과 집이 필요 없는 계산하는 값을 보고, 새 값의 자리를 다섯 질문으로 스스로 정하는 법을 다뤄요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 관련 챕터 | 번외 목록 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/extras/react-state-design/react-state-design-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/extras/react-state-design/react-state-design-slides.pdf) | [88 · React 9: useState와 useEffect](../../88-react-state-effect), [89 · React 10: 부모 함수를 자식에서 부르기](../../89-react-function-props), [90 · React 11: filter로 메뉴 걸러 보여 주기](../../90-react-filter), [91 · React 12: useEffect와 localStorage로 장바구니 지키기](../../91-react-localstorage), [92 · React 13: 서버에서 메뉴 불러오기](../../92-react-fetch), [93 · React 14: 서버 데이터의 loading과 error 다루기](../../93-react-loading-error) | [번외 목록](../README.md) |

<!-- /curriculum:top -->

93까지 따라 했다면 언제 봐도 돼요. 예제는 93의 `~/my-cafe` 카페 앱이에요.

## 이런 분께 맞아요

- 새 기능을 만들 때 state를 어느 컴포넌트에 둘지 매번 망설여요.
- 합계나 걸러 낸 목록처럼 다른 값으로 셀 수 있는 값을 state로 하나 더 만든 적이 있어요.
- F5를 누르면 고른 분류가 사라지고, 주소를 보내도 친구는 같은 화면을 못 봐요.
- localStorage와 서버 중 어디에 저장해야 하는지 헷갈려요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | :---: | --- |
| 1. 왜 필요한가 | 3–5 | 합계를 state로 하나 더 두어 어긋나는 장면, F5와 링크에서 사라지는 분류, 기준 없이 생긴 값 열 개 |
| 2. 데이터의 집 다섯 곳 | 6–8 | 브라우저 안팎의 집 그림, 다섯 질문, 합계를 계산으로 바꿔 버그 없애기 |
| 3. 집 하나씩 | 9–17 | 카드의 잔 수(지역), 장바구니(App으로), 너무 높이 올린 검색어, 계산하는 값 셋, 서버 데이터와 낡는 사본, 주소의 `?cat=커피`와 `URLSearchParams`, localStorage는 이 브라우저에만 |
| 4. 한눈에 비교 | 18–20 | 카페 앱 지도, 집마다 얼마나 남고 누가 같이 보는지 표, 같은 검색어가 필요에 따라 세 집에 |
| 5. 함정 | 21–23 | props를 state에 옮겨 담기, 서버 메뉴를 localStorage에 넣어 두기, 형제 컴포넌트에 둔 state |
| 6. 앱이 커지면 | 24 | React Router, TanStack Query, Context와 Zustand (이름만, 참고, 읽기만) |
| 7. 실제 상황 | 25–27 | 즐겨찾기 ♥의 집을 다섯 질문으로 정하고 코드로 옮기기, 처음 보는 값 여섯 개 맞히기 |
| 정리 | 28–29 | 세 가지 규칙, 한 장 요약 |

## 핵심 개념

### 다섯 질문

값이 하나 생기면 위에서부터 묻고, 처음 "예"가 나온 곳에서 멈춰요.

| 질문 | 예라면 | 카페 앱 |
| --- | --- | --- |
| 1. 다른 값으로 계산할 수 있나요? | 계산해요 (state를 만들지 않아요) | `count`, `total`, `shown` |
| 2. 주인이 서버인가요? 다른 기기, 다른 손님도 같이 보나요? | 서버 데이터 (`fetch`) | `menus` (+ `loading`, `error`) |
| 3. 새로고침하거나 링크로 보내도 같아야 하나요? | 주소 (URL) | `category`, `keyword` |
| 4. 탭을 닫았다 열어도 이 브라우저에 남아야 하나요? | localStorage + state | `cart`의 사본 |
| 5. 모두 아니면, 누가 쓰나요? | 하나만 쓰면 그 컴포넌트, 여럿이 쓰면 가장 가까운 부모 | `qty`는 `MenuCard`, `cart`는 `App` |

### 집마다 남는 시간과 같이 보는 사람이 달라요

| 집 | 얼마나 남나요 | 누가 같이 보나요 |
| --- | --- | --- |
| 컴포넌트 state | 그 컴포넌트가 화면에 있는 동안 | 그 컴포넌트만 |
| 부모로 올린 state | F5를 누르거나 탭을 닫을 때까지 | 그 아래 자식들 |
| 주소 (URL) | F5, 즐겨찾기, 보낸 링크까지 | 주소를 연 사람 누구나 |
| localStorage | 탭을 닫아도, 이 브라우저에만 | 이 브라우저를 쓰는 사람 |
| 서버 | 서버에서 지울 때까지 | 모든 기기, 모든 손님 |

### 주소에 값 적기

주소의 `?` 뒤는 `이름=값`이고, 여러 개면 `&`로 이어요. 58에서 form을 보냈을 때 바뀐 주소와 같은 모양이에요. 읽을 때는 `URLSearchParams`, 화면을 새로 열지 않고 주소만 바꿀 때는 `history.replaceState`를 써요.

```tsx
function readUrl(name: string, fallback: string) {
  return new URLSearchParams(location.search).get(name) ?? fallback;
}

const [category, setCategory] = useState(() => readUrl("cat", "전체"));

useEffect(() => {
  const params = new URLSearchParams();
  if (keyword) params.set("q", keyword);
  if (category !== "전체") params.set("cat", category);
  const query = params.toString();
  history.replaceState(null, "", query ? "?" + query : "/");
}, [keyword, category]);
```

## 실습

93의 `~/my-cafe`에서 `npm run dev`와 파이썬 서버(`uv run python -m http.server 8000`, 92)를 켜 둔 채로 해요.

### 1. 합계를 계산으로 바꾸기

`App`에 `total` state를 만들었다면 지우고, `Cart` 안에서 `items`로 세요.

```tsx
const total = items.reduce((sum, c) => sum + c.price * c.qty, 0);
```

담기와 빼기를 섞어 누르고 F5를 눌러도 합계가 장바구니와 같은지 봐요.

### 2. 분류를 주소에 담기

`MenuList.tsx`의 `category`와 `keyword`를 위 "주소에 값 적기"처럼 바꿔요. 커피를 누른 뒤 주소창에 `?cat=커피`가 생기는지, F5를 눌러도 커피만 남는지, 주소창에 `localhost:5173/?cat=차`를 직접 쳐서 차만 나오는지 봐요.

### 3. 즐겨찾기의 집 정하기

메뉴 카드에 ♥ 버튼을 달기 전에 다섯 질문에 먼저 답해 봐요. 덱 25–26쪽과 같다면 `App`에 `favs` state를 두고, 91의 장바구니처럼 localStorage에 저장해요.

## 명령어 요약

| 하고 싶은 일 | 코드 |
| --- | --- |
| 계산하는 값 | `const total = items.reduce((s, c) => s + c.price * c.qty, 0);` |
| 주소에서 값 읽기 | `new URLSearchParams(location.search).get("cat")` |
| 화면은 두고 주소만 바꾸기 | `history.replaceState(null, "", "?cat=커피")` |
| 이 브라우저에 저장 | `localStorage.setItem("cart", JSON.stringify(cart));` |
| 한 컴포넌트만 쓰는 값 | `const [qty, setQty] = useState(1);` |
| 여럿이 쓰는 값을 내려보내기 | `<Cart items={cart} onRemove={handleRemove} />` |

## 문제 해결

| 증상 | 까닭과 고치는 법 |
| --- | --- |
| 합계나 개수가 장바구니와 어긋나요 | 셀 수 있는 값을 state로 따로 담았어요. state를 지우고 그릴 때마다 계산해요 |
| 서버에서 가격을 바꿨는데 카드만 옛 가격이에요 | 받은 props를 `useState(price)`로 옮겨 담았어요. `price`를 그대로 그려요 |
| F5를 여러 번 눌러도 옛 메뉴가 보여요 | 서버 메뉴를 localStorage에 넣어 두고 먼저 읽고 있어요. 서버 데이터는 서버에서 다시 받아요 |
| `Cannot find name 'cart'.` | state를 형제 컴포넌트에 뒀어요. 둘의 가장 가까운 부모로 올리고 props로 내려보내요 |
| F5를 누르면 고른 분류가 사라져요 | 새로고침해도 남아야 하는 값이면 주소에 적어요 |
| 다른 브라우저나 휴대폰에서 장바구니가 비어 있어요 | localStorage는 브라우저마다 따로예요. 기기 사이에 나누려면 로그인과 서버가 필요해요(백엔드 수업) |

## 관련 챕터

- 88 useState와 useEffect, 89 부모 함수를 자식에서 부르기: 지역 state와 끌어올리기
- 90 filter: 계산하는 값 `shown`
- 91 localStorage: 이 브라우저에 남기기
- 92, 93 서버에서 메뉴 불러오기, loading과 error
- 58 HTML 폼: 주소의 `?이름=값`

## 강사용

- 덱은 `tools/gen.py`(slides.py, slides2.py)가 만들어요. 번외 폴더에서 `python3 tools/gen.py slides` 뒤 `node ../../tools/build_player.js slides react-state-design-slides.html`, PDF는 `node ../../tools/export.js slides react-state-design-slides.pdf`예요.
- 브라우저 화면은 `tools/pages.py`(상태 9가지)와 `tools/demo.js`가 실제 Vite 8.4.2, React 19.3.1, TypeScript 7.0.2, Tailwind 4.3.5, Prettier 3.8.1, Chromium으로 누르고 새로고침하며 찍었어요. Node.js는 v22.23.5로 돌렸고 수업은 26이에요. 서버 가격은 페이지를 연 채 `menus.json`을 고쳐서 바꿨어요.
- 6파트 도구(React Router, TanStack Query, Context, Zustand)는 이름과 맡는 일만 보여 주고 설치하지 않아요. 코드는 각 공식 문서의 기본 모양을 카페 앱 이름으로 바꿔 적었어요.
- `history.replaceState`, `URLSearchParams`, `location.search`는 이 번외에서 처음 나와요. 정규 챕터에는 아직 쓰지 않아요.

<!-- curriculum:nav -->

[커리큘럼](../../README.md) · [번외 목록](../README.md)

<!-- /curriculum:nav -->
