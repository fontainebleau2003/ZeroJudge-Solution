# test.py
import sys
import os
from io import StringIO
from unittest.mock import patch

def get_path (*args):
 
    absolute_path = os.path.abspath(__file__)
    whole_path = os.path.join(absolute_path,"..",*args)
    return whole_path

def run_test(pid, test_function):
    """
    執行測試
    pid: 題號 (如 "00100")
    test_function: 要測試的函數
    讀取資料夾 data_folder
    """
    folder_path = get_path("test_data")
    os.makedirs(folder_path, exist_ok=True)
    input_path = get_path(folder_path,f"data_{pid}.txt")
    answer_path = get_path(folder_path,f"data_{pid}_ans.txt")
    # 讀取測試輸入
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            inputs = [line.strip() for line in f]
    except FileNotFoundError:
        print(f"找不到測試檔案: {input_path}")
        return
    
    # 讀取標準答案
    try:
        with open(answer_path, "r", encoding="utf-8") as f:
            answers = [line.strip() for line in f]
    except FileNotFoundError:
        print(f"找不到答案檔案: {answer_path}")
        return
        
    print("=" * 30)
    print(f"測試題目: {pid}")
    print("=" * 30)
    
    # 關鍵：模擬完整的多行輸入
    original_stdout = sys.stdout
    sys.stdout = StringIO()
    
    # 使用 side_effect 提供所有輸入，並在最後引發 EOFError
    all_input = inputs.copy()
    
    def mock_input(prompt=""):
        if all_input:
            return all_input.pop(0)
        raise EOFError() 
    
    try:
        with patch('builtins.input', side_effect=mock_input):
            test_function()
    except EOFError:
        pass  # 正常結束
    
    # 取得所有輸出
    all_output = sys.stdout.getvalue().strip().split('\n')
    sys.stdout = original_stdout
    # 比對每一行
    print("測試輸入：")
    for i in inputs:
        print(i,end='\\n\n')
    print("\n使用者輸出: ")
    for i in all_output:
        print(i,end='\\n\n')
    print("\n正確答案：")
    for i in answers:
        print(i,end='\\n\n')

    print("=" * 30)
    