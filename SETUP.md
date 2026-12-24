# 설치 순서 (Claude Code용)

Claude가 읽고 따라 하는 문서다. 사람은 각 단계의 굵은 글씨만 읽어도 무슨 일이 일어나는지 알 수 있다.

사용자가 설치를 부탁하면 이 순서대로 한다. `내창.md`에 이미 주소가 있으면 새로 만들지 말고 5번만 한다.

1. **빌드**: `python3 퀘스트창/build.py`. `{'space': 8, 'fantasy': 8}`이 나오고 `퀘스트창/dist/quest-window.html`(약 1.9MB)이 생기면 된다.
2. **게시**: `artifact-capabilities` 스킬을 읽은 뒤 `Artifact` 도구로 `퀘스트창/dist/quest-window.html`을 게시한다. `url`은 넣지 않고, `icon`은 `rocket`, `capabilities`는 아래와 같다.

   ```json
   {"db": {"rules": [{"path": "", "read": "view", "write": "admin"}]}, "comments": {}, "assets": {}}
   ```

3. **주소 기록**: 이 폴더에 `내창.md`를 만들어 아래처럼 적는다. 함께 진행할 프로젝트는 사용자에게 묻고, 아직 없으면 "아직 없음"으로 둔다. 다른 폴더의 프로젝트여도 된다.

   ```markdown
   # 내 창
   - 아티팩트: https://claude.ai/artifact/...
   - 프로젝트: 이름, 폴더 경로, 하고 싶은 일 한 줄
   ```

4. **첫 데이터**: `ArtifactData`의 `batch` 한 번으로 `seed/`의 파일을 넣는다. `updatedAt`이 있는 파일은 0 대신 지금 시각(밀리초)을 넣는다. `seed/`의 원본은 고치지 말고 값만 바꿔 보낸다.

   | 파일 | 문서 |
   | --- | --- |
   | `state-now.json` | `state/now` |
   | `state-settings.json` | `state/settings` |
   | `quest-pick-project.json` | `quests/pick-project` |
   | `quest-pick-theme.json` | `quests/pick-theme` |
   | `quest-first-order.json` | `quests/first-order` |

5. **연결 확인**: `ArtifactComments`의 `watch`로 이 세션이 창을 지켜보고 있고 댓글 알림이 켜져 있는지 본다. 켜져 있지 않으면 그대로 알리고, 창에서 지시를 보낸 뒤 터미널에 `퀘스트 창 요청 확인해줘`라고 말하면 된다고 안내한다.
6. **안내**: 주소를 주고, 창에서 "직접 지시하기"로 한 줄 보내 보라고 한다. 지시가 오면 `CLAUDE.md`의 "요청 처리"를 따른다.

## 안 될 때

- **"저장소에 연결할 수가 없어"**: claude.ai에 로그인한 상태로 아티팩트 주소를 열었는지 확인한다. 파일을 직접 열면 항상 이렇게 나온다.
- **지시가 "전달 안 됨"으로 남음**: 댓글 권한을 허용했는지, Claude Code가 켜져 있는지 본다. 지시는 저장돼 있으므로 `퀘스트 창 요청 확인해줘`로 처리한다.
- **아티팩트 도구가 없음**: 계정이나 조직에서 아티팩트를 쓸 수 없는 상태다. 이 창은 아티팩트 없이 동작하지 않는다.
