# TwoEditor

**한국어** · [English](README.en.md)

Windows 11 x64용 일반 텍스트·Markdown 편집기입니다. 두 문서를 나란히 열고 탭마다 글자 크기를 따로 조절할 수 있습니다.

**[TwoEditor 1.1.0 설치 파일 다운로드 · ZIP](https://github.com/at24hz/TwoEditor-Releases/releases/download/v1.1.0/TwoEditor-1.1.0-Setup-x64.zip)** · [최신 릴리스](https://github.com/at24hz/TwoEditor-Releases/releases/latest) · [모든 버전](https://github.com/at24hz/TwoEditor-Releases/releases)

## 표시 언어 변경

`Ctrl+,`를 눌러 **설정 → 일반 → 언어**에서 한국어, English, 日本語, Русский, 简体中文, 繁體中文 중 하나를 선택하세요. 열려 있는 문서를 유지하면서 화면에 바로 적용되며 다음 실행에도 선택한 언어가 유지됩니다.

**시스템 기본**은 Windows 표시 언어를 따릅니다. 지원하지 않는 언어에서는 영어로 표시합니다. 설치 언어는 앱 언어와 따로 선택할 수 있고, 파일 선택 창의 기본 버튼은 Windows 표시 언어를 따릅니다.

## 실행 화면

### 두 문서를 나란히 보기 · 다크 모드

왼쪽에서 여행 일정을 보며 오른쪽에서 준비물을 확인합니다. 오른쪽 탭만 114%로 확대해도 왼쪽 문서는 100%를 유지합니다.

![TwoEditor 다크 모드에서 여행 계획과 준비물 체크리스트를 좌우로 나눈 화면. 하단에 오른쪽 탭의 배율 114%가 표시됩니다.](screenshots/split-dark.png)

### 목차로 이동하며 Markdown 편집하기 · 라이트 모드

왼쪽 목차에서 제목을 선택하면 해당 위치로 이동합니다. 본문에서는 목록과 표에 서식이 적용된 모습을 보며 편집할 수 있습니다.

![TwoEditor 라이트 모드에서 목차와 함께 제주도 여행 계획의 목록과 일정표를 편집하는 화면](screenshots/outline-light.png)

## 설치 방법

1. 위의 설치 파일을 다운로드한 뒤 ZIP 파일의 압축을 풉니다.
2. `TwoEditor-Setup-x64.exe`를 실행하고 설치 언어를 선택합니다.
3. Microsoft .NET 10 Desktop Runtime x64 또는 Microsoft Edge WebView2 Runtime이 없으면 안내에 따라 설치합니다. 이 경우 인터넷 연결이 필요합니다.
4. 설치가 끝나면 Windows 시작 메뉴에서 **TwoEditor**를 엽니다.

설치 파일에는 코드 서명이 없습니다. ZIP 파일의 SHA-256 값은 [1.1.0 릴리스 안내](https://github.com/at24hz/TwoEditor-Releases/releases/tag/v1.1.0)에서 확인할 수 있습니다.

## 주요 기능

- 탭을 끌어 순서를 바꾸고, 좌우 분할 화면에서 두 문서를 함께 편집합니다.
- Markdown 원문과 서식 보기를 전환하고, 목차에서 원하는 제목으로 이동합니다.
- 하단 상태 표시줄에서 현재 탭의 배율을 확인합니다. 세션을 복원하면 탭별 배율도 유지됩니다.
- 집중 모드, 라이트·다크 테마, 자동 저장, PDF 내보내기를 지원합니다.

## 자주 쓰는 단축키

| 동작 | 단축키 |
| --- | --- |
| 새 일반 문서 / 새 Markdown 문서 | `Ctrl+N` / `Ctrl+Shift+N` |
| 열기 / 저장 | `Ctrl+O` / `Ctrl+S` |
| Markdown 원문과 서식 보기 전환 | `Ctrl+Shift+M` |
| 좌우 분할 | `Ctrl+\` |
| 현재 탭 확대 / 축소 / 100% 복원 | `Ctrl++` / `Ctrl+-` / `Ctrl+0` |

이 저장소는 설치 파일과 사용 안내를 배포합니다. GitHub가 자동으로 제공하는 **Source code** 압축 파일에는 설치 프로그램이 포함되어 있지 않습니다.
