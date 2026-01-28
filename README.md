# SYNC｜多 Climate 雙向同步（完整屬性同步）

[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2024.1+-blue.svg)](https://www.home-assistant.io/)
[![Blueprint](https://img.shields.io/badge/Blueprint-Automation-green.svg)](https://www.home-assistant.io/docs/automation/using_blueprints/)

將多個 Climate 實體進行雙向同步。當任一 Climate 狀態改變時，會自動同步 HVAC 模式及所有屬性至其他所選的 Climate 實體。

## 功能特色

- **雙向同步**：任一 Climate 變更時，自動同步至其他 Climate
- **完整 HVAC 模式支援**：支援所有 Home Assistant 官方 HVAC 模式（off, heat, cool, heat_cool, auto, dry, fan_only）
- **完整同步項目**：
  - HVAC 模式
  - 目標溫度
  - 風量模式
  - 擺動模式（swing_mode）
  - 水平擺動模式（swing_horizontal_mode）
  - 預設模式（preset_mode）
  - 目標濕度（humidity）
  - 溫度範圍（target_temp_high / target_temp_low，適用於 heat_cool 模式）
- **防止無限迴圈**：內建 context 檢查機制
- **額外條件支援**：可選配全域條件限制同步行為

## 安裝方式

### 方法一：手動安裝

1. 將 `sync_climate.yaml` 複製到 Home Assistant 的 blueprints 目錄：
   ```
   /config/blueprints/automation/woowtech/sync_climate.yaml
   ```

2. 重新載入 Automations 或重啟 Home Assistant

### 方法二：透過 URL 匯入

1. 前往 **設定** → **自動化與場景** → **藍圖**
2. 點擊 **匯入藍圖**
3. 輸入藍圖 URL： https://github.com/WOOWTECH/HA_blueprint_sync_climate/blob/main/sync_climate.yaml


## 使用方式

1. 前往 **設定** → **自動化與場景** → **自動化**
2. 點擊 **建立自動化**
3. 選擇 **SYNC｜多 Climate 雙向同步（完整屬性同步）**
4. 在 **Climate 列表** 中選擇要同步的 Climate 實體（至少 2 個）
5. （選填）展開 **額外全域條件** 設定條件
6. 儲存自動化

## 輸入參數

| 參數 | 說明 | 必填 |
|------|------|------|
| **Climate 列表** | 選擇要同步的 Climate 實體（複選） | 是 |
| **額外全域條件** | 可新增任意條件類型限制同步行為 | 否 |

## 運作原理

```
Climate A 變更 → 觸發自動化 → 檢查 HVAC 模式
                                    ↓
                            驗證為有效 hvac_mode
                                    ↓
                            同步至 Climate B, C...
                            (模式 + 溫度 + 風量 + 擺動 + 預設 + 濕度...)
```

### 支援的 HVAC 模式

| hvac_mode     | 說明 |
|---------------|------|
| `off`         | 關閉 |
| `heat`        | 制熱 |
| `cool`        | 製冷 |
| `heat_cool`   | 自動冷暖（可設定溫度範圍）|
| `auto`        | 全自動 |
| `dry`         | 除濕 |
| `fan_only`    | 僅送風 |

### hvac_mode 與 hvac_action 的差異

在 Home Assistant 中，Climate 實體有兩個容易混淆的屬性：

| 屬性 | 說明 | 控制者 |
|------|------|--------|
| **hvac_mode**（實體狀態） | 使用者設定的目標模式 | 使用者 |
| **hvac_action** | 設備目前的實際動作 | 設備 |

#### 範例說明

```
使用者將空調設為 "auto" 模式
├── hvac_mode = "auto"     ← 使用者的意圖
└── hvac_action = "idle"   ← 設備目前待機中（等待溫度變化）

當室溫上升時：
├── hvac_mode = "auto"     ← 仍是 auto 模式
└── hvac_action = "cooling" ← 設備開始製冷
```

#### 為何本藍圖使用 hvac_mode？

**錯誤做法（使用 hvac_action）：**
```
使用者設定 Climate A 為 "auto" 模式
→ hvac_action = "idle"（設備待機）
→ 藍圖將 "idle" 對應為 "off"
→ 其他 Climate 被關閉 ❌
```

**正確做法（使用 hvac_mode）：**
```
使用者設定 Climate A 為 "auto" 模式
→ hvac_mode = "auto"（使用者意圖）
→ 藍圖同步 "auto" 模式
→ 其他 Climate 也設為 "auto" ✅
```

本藍圖直接使用實體狀態（hvac_mode）進行同步，確保同步的是**使用者的設定意圖**，而非設備的暫時動作狀態。

## 注意事項

1. **至少選擇 2 個 Climate 實體**才能進行同步
2. 同步是基於 **實體狀態（hvac_mode）** 變化觸發
3. 部分 Climate 設備可能不支援某些 hvac_mode
4. 建議在測試環境中先行驗證同步行為

## 技術規格

- **模式**：`restart`（新觸發會取消進行中的執行）
- **超出處理**：`silent`（靜默處理超出限制）

## 相容性

- Home Assistant 2024.1 或更新版本
- 支援所有標準 Climate 整合

## 授權條款

MIT License

---

**作者**：WOOW TECH CO., LTD.
