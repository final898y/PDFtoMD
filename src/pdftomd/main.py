import os
import subprocess
import glob
from pathlib import Path

# 設定輸入與輸出目錄 (Relative to CWD)
BASE_DIR = Path.cwd()
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

def convert_pdfs():
    """
    自動掃描 input 目錄中的 PDF 檔案並轉換為 Markdown (Markdown conversion)
    """
    if not INPUT_DIR.exists():
        print(f"[ERROR] 找不到輸入目錄: {INPUT_DIR}")
        return

    # 確保輸出目錄存在
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # 取得所有 .pdf 檔案
    pdf_files = glob.glob(str(INPUT_DIR / "*.pdf"))

    if not pdf_files:
        print(f"[-] 在 '{INPUT_DIR}' 資料夾中找不到任何 PDF 檔案。")
        return

    print(f"[*] 發現 {len(pdf_files)} 個 PDF 檔案，開始轉換...")

    for pdf_path in pdf_files:
        pdf_name = Path(pdf_path).stem
        
        print(f"\n[+] 正在處理: {pdf_name}.pdf")

        try:
            # 呼叫 marker_single 工具
            # 參數說明: 檔案路徑, 輸出路徑, 其他選項可依需求調整
            subprocess.run([
                "marker_single", 
                pdf_path, 
                "--output_dir", str(OUTPUT_DIR),
                "--batch_multiplier", "2"  # 調整批次倍數以優化效能
            ], check=True)
            print(f"[OK] {pdf_name}.pdf 轉換完成。")
        except subprocess.CalledProcessError as e:
            print(f"[ERROR] 轉換 {pdf_name}.pdf 時出錯: {e}")
        except FileNotFoundError:
            print("[ERROR] 找不到 'marker_single' 指令。請確保已安裝 marker-pdf。")
            break

if __name__ == "__main__":
    convert_pdfs()
