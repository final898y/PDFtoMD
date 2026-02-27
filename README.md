# PDFtoMD (marker-pdf Wrapper)

本專案旨在簡化 [marker-pdf](https://github.com/VikParuchuri/marker) 工具的執行流程，透過自動化腳本進行 PDF 轉 Markdown (Markdown conversion) 的處理。本專案已針對 **NVIDIA GPU (CUDA 13.0)** 進行優化。

## 專案結構 (Project Structure)

- `input/`: 請將待轉換的 PDF 檔案放置於此目錄。
- `output/`: 轉換後的 Markdown 檔案與相關資源 (如圖片) 將儲存於此目錄。
- `src/pdftomd/main.py`: 自動化執行的主程式腳本。
- `pyproject.toml`: 包含 CUDA 13.0 特殊索引設定與專案進入點的環境配置文件。

## 使用方式 (How to Use)

### 1. 安裝環境 (Installation)

本專案建議使用 Python **3.11** 以確保最佳套件相容性。

若您使用 `uv` 工具，請執行以下指令以安裝包含 GPU 支援的環境：

```powershell
# 鎖定並安裝環境（會自動依據 pyproject.toml 抓取 CUDA 版 Torch）
uv sync

```

### 2. 準備檔案 (Preparation)

將需要轉換的 `.pdf` 檔案放入 `input` 資料夾中。

### 3. 執行轉換 (Run)

在終端機 (Terminal) 中執行：

```powershell
# 使用 uv 執行 (推薦，會自動管理環境與腳本)
uv run pdftomd

# 或者直接進入虛擬環境後執行
python src/pdftomd/main.py

```

## 硬體加速說明 (Hardware Acceleration)

本專案已配置支援 **CUDA 13.0**。若您擁有 NVIDIA GPU (如 RTX 3070)，`marker-pdf` 將自動啟用 GPU 加速，大幅提升轉換速度。

驗證方式：
在 Python 中執行 `import torch; print(torch.cuda.is_available())`，應回傳 `True`。

## 注意事項 (Notes)

- 第一次執行時，`marker-pdf` 會下載模型權重檔，請確保網路連線順暢。
- 若更換顯卡或驅動，請確認 `pyproject.toml` 中的 `cu130` 版本號是否需要調整。

## 授權 (License)

本工具遵循 MIT 授權條款，但請遵守 `marker-pdf` 原始工具的授權規範。
