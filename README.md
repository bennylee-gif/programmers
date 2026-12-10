# 프로그래머스 코딩테스트 풀이를 깃허브에 올리기: 실습

목표: 프로그래머스 문제를 하나 풀고, 그 코드를 내 깃허브 저장소에 올린다.

준비물: GitHub 계정, Git 설치(`git --version`으로 확인), Python 3

---

## 1단계. 깃허브에 저장소 만들기

1. https://github.com/new 접속
2. Repository name: `programmers` (원하는 이름 가능)
3. Public 선택, **README 추가는 체크하지 않음**
4. Create repository → 화면에 나오는 주소(`https://github.com/내아이디/programmers.git`) 복사

## 2단계. 처음 한 번만: Git 사용자 설정

```powershell
git config --global user.name "내 이름"
```

```powershell
git config --global user.email "깃허브에 등록한 이메일"
```

## 3단계. 문제 풀기

이 폴더의 [level0/짝수의_합.py](level0/짝수의_합.py)가 예제 풀이입니다.

- 문제: [프로그래머스 Lv.0 짝수의 합](https://school.programmers.co.kr/learn/courses/30/lessons/120831)
- 프로그래머스에서 코드를 제출해 통과를 확인한 뒤, 같은 코드를 파일로 저장합니다.
- 로컬에서 실행해 보기:

```powershell
python level0/짝수의_합.py
```

**실습 과제:** 다른 문제 하나를 직접 풀어서 `level0/문제이름.py`로 추가해 보세요.

## 4단계. 저장소에 올리기 (이 폴더에서 실행)

```powershell
git init
```

```powershell
git add .
```

```powershell
git commit -m "[level 0] 짝수의 합"
```

```powershell
git branch -M main
```

```powershell
git remote add origin https://github.com/내아이디/programmers.git
```

```powershell
git push -u origin main
```

처음 push 할 때 브라우저 로그인 창이 뜨면 깃허브 계정으로 로그인합니다.

## 5단계. 다음 문제부터는 세 줄만

```powershell
git add .
```

```powershell
git commit -m "[level 1] 문제이름"
```

```powershell
git push
```

깃허브 저장소 페이지를 새로고침해서 파일이 올라갔는지 확인하면 끝.

---

## 추천 폴더 구조와 커밋 메시지 규칙

```
programmers/
├── level0/
│   └── 짝수의_합.py
├── level1/
└── level2/
```

커밋 메시지: `[level N] 문제이름` 처럼 한 문제 = 한 커밋으로 맞추면 잔디(기여 그래프)가 보기 좋게 쌓입니다.

## (선택) 자동 업로드: 백준허브

크롬 확장 프로그램 **백준허브(BaekjoonHub)**를 설치하고 저장소를 연결하면, 프로그래머스에서 정답 제출 시 코드와 문제 설명(README)이 자동으로 커밋됩니다. 손으로 올리는 과정을 한 번 익힌 다음 쓰는 걸 권장합니다.

## 자주 나는 오류

| 메시지 | 해결 |
|---|---|
| `remote origin already exists` | `git remote set-url origin 주소` |
| `failed to push ... (fetch first)` | 깃허브에서 README를 만들었다면 `git pull origin main --allow-unrelated-histories` 후 다시 push |
| `Author identity unknown` | 2단계 설정을 안 한 것 |
