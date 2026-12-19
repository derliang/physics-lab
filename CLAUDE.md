# Physics Lab

開工前先讀 [`AGENTS.md`](AGENTS.md)，並照它指定的文件（`PROJECT_SPEC.md`、`PUBLISHING.md`、`ANIMATION_STANDARD.md`、`docs/design/DESIGN.md`）做事。Claude 與 ChatGPT 共用同一套規則，規則只寫在那些文件裡，本檔不另訂規則。

## 去識別化（使用者 2026-11-19 硬規則）

- 任何檔案、程式碼、測試資料、文件、commit 訊息、PR 說明，一律不得出現作者的真實中文姓名或所屬學校名稱；署名只用公開代號 derliang，學校一律寫「○○中學」。commit 作者名一律用 derliang。寫入前自查，違者退回。

## 本機 CI（範圍化 pre-push）

- `.githooks/pre-push` 只轉呼叫 `.ci/ci-runner.py`，依這次 push 的變更檔決定測試範圍（設定在 `.ci/scopes.json`）：只改文件（`README.md`、`AGENTS.md`、`docs/design/` 等）不跑測試；改 `docs/templates/` 只跑 `python scripts/test_build_catalog.py`；改 `simulations/` 下的動畫資料夾，跑 `python .ci/check_catalog.py`（與部署前相同的上架檢查，只驗證、不寫 `simulations.json`）；改首頁、`assets/`、`scripts/`、`simulations.json`、`.github/` 等其他檔案，一律跑全套（目前就是 `scripts/test_build_catalog.py`，約 1 秒，離線）。同一內容測過全綠會命中快取，同一 repo 同時只跑一組測試（機器鎖）。
- 不提供跳過旗標；不要用 `--no-verify`。強制全套：`PRE_PUSH_FULL=1`。看會跑什麼：`PRE_PUSH_DRYRUN=1 PRE_PUSH_FILES=檔名 python .ci/ci-runner.py plan`。
- **合併前關卡（整合者併 PR 前必跑）**：`python .ci/ci-runner.py gate`（目錄產生器測試加全站上架檢查）。範圍化全綠不等於全套全綠；新增測試或讓測試讀新檔時，同步檢查 `.ci/scopes.json` 的 `tiers`。
- 新 clone 先執行 `git config core.hooksPath .githooks` 啟用；hook 需要 `python`（或 `python3`）。
- 規則與工具來源：claude-skills 的 `共同記憶/WORKFLOW.md`〈本機 CI：範圍化測試〉。
