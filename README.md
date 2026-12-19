# Muse Memory Governance Skill

把長期記憶做成可安裝、可審查、可治理的純 Markdown skill。

厲害的不是壓縮，是它管得住自己。

- 注入記憶只留一句話，細節按需才讀
- 防錯句常駐，不讀就會做錯的事永遠在眼前
- 每週 GC 審大小、到期、結案，只提案，刪除等使用者點頭
- 不用 daemon 和向量庫，純 Markdown，人看得懂、改得動

## 為什麼

長期記憶常見失敗不是記太少，而是記太多、太舊、太雜。每輪把全部細節塞進上下文，成本高，還容易讓過期事實蓋過新事實。

這個 skill 把記憶分成三層：

1. **常駐層**：每輪都看得到的一句話索引與防錯句。
2. **主題層**：需要時才讀的細節檔。
3. **封存層**：結案、到期、被取代的紀錄，GC 提案後由使用者決定刪除或封存。

## 實測口徑

注入量少 73% 是原始使用情境的實測主張，口徑是「常駐注入字元數」對比「全部主題細節也注入」。不同使用者的記憶量不同，安裝後請用 `scripts/audit_memory.py` 量自己的數字，不要直接引用別人的百分比當保證。

## 安裝

把 `memory-governance/` 複製到你的 Muse custom skills 目錄：

```bash
cp -R memory-governance ~/workspace/custom-skills/
```

然後依 `templates/` 建立自己的 `MEMORY.md` 與主題檔。不要把個人記憶直接公開到 GitHub；公開的是方法與模板，不是你的資料。

## 每週 GC

```bash
python3 memory-governance/scripts/audit_memory.py ~/MEMORY.md ~/memory/topics
python3 memory-governance/scripts/gc_proposal.py ~/MEMORY.md ~/memory/topics
```

GC 只產生提案，不自動刪除。刪除、封存、改寫常駐防錯句，都等使用者點頭。

## 授權

MIT。見 `LICENSE`。
