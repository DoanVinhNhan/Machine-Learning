import os
import time
import google.generativeai as genai

# Cấu hình API key từ biến môi trường
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("Vui lòng thiết lập biến môi trường GEMINI_API_KEY trước khi chạy script.")
    print("Ví dụ (Mac/Linux): export GEMINI_API_KEY='your_api_key'")
    exit(1)

genai.configure(api_key=api_key)

# Cấu hình model theo yêu cầu (Thử gemini-3.0-flash trước)
MODEL_NAME = 'gemini-3-flash-preview'
model = genai.GenerativeModel(MODEL_NAME)

prompt_template = """Bạn là một chuyên gia về Khoa học Dữ liệu và Học máy.
Hãy giải thích về thuật toán học máy: {algorithm} (thuộc nhóm {category}).

Yêu cầu BẮT BUỘC: 
- Trả về đúng định dạng Markdown.
- CHỈ định dạng theo đúng 5 mục sau (không thêm dòng mở bài hay kết luận dư thừa).

**Mục tiêu của thuật toán:**
[Nội dung]

**Cơ chế hoạt động của thuật toán (bằng ngôn ngữ tự nhiên):**
[Nội dung]

**Ý nghĩa của thuật toán:**
[Nội dung]

**Kết quả đạt được sau khi dùng thuật toán:**
[Nội dung]

**Trường hợp dữ liệu nên áp dụng thuật toán:**
[Nội dung]
"""

base_dir = "/Users/doanvinhnhan/datathon"
categories = ["Classification", "Regression", "Time Series Forecasting", "Tree-based Models", "Post-hoc Methods", "Intrinsic Interpretability", "Clustering"]

def generate_with_retry(prompt, max_retries=3, initial_delay=5):
    delay = initial_delay
    for attempt in range(1, max_retries + 1):
        try:
            response = model.generate_content(prompt)
            
            # Kiểm tra nếu bị block do Safety Filters
            if response.candidates and response.candidates[0].finish_reason.name in ["SAFETY", "BLOCKLIST", "OTHER"]:
                print(f"⚠️ Cảnh báo: Nội dung bị chặn bởi bộ lọc an toàn (finish_reason = {response.candidates[0].finish_reason.name})")
                return None
                
            # response.text có thể văng lỗi ValueError nếu model ko trả về output hợp lệ
            if response.text and len(response.text.strip()) > 50:
                return response.text
            else:
                print("⚠️ Cảnh báo: Phản hồi từ API rỗng hoặc quá ngắn.")
                
        except ValueError as e:
            print(f"❌ Lỗi truy xuất nội dung (có thể do API chặn): {e}")
        except Exception as e:
            print(f"❌ Lỗi kết nối/API (Lần thử {attempt}/{max_retries}): {e}")
            
        if attempt < max_retries:
            print(f"⏳ Đang chờ {delay}s trước khi thử lại...")
            time.sleep(delay)
            delay *= 2  # Exponential backoff
            
    return None

def generate_docs():
    total_generated = 0
    total_algorithms = 0
    
    for category in categories:
        category_path = os.path.join(base_dir, category)
        if not os.path.isdir(category_path):
            continue
            
        algorithms = sorted([d for d in os.listdir(category_path) if os.path.isdir(os.path.join(category_path, d))])
        
        for algo in algorithms:
            total_algorithms += 1
            algo_path = os.path.join(category_path, algo)
            readme_path = os.path.join(algo_path, "README.md")
            
            # 1. Cơ chế lưu tiến trình (Skip File)
            # Nếu file đã tồn tại và có dữ liệu (> 50 bytes) thì bỏ qua
            if os.path.exists(readme_path) and os.path.getsize(readme_path) > 50:
                print(f"⏩ Đã bỏ qua: {algo} (Đã có nội dung)")
                continue
                
            print(f"🚀 Đang tạo nội dung cho: {algo} ({category})...")
            prompt = prompt_template.format(algorithm=algo, category=category)
            
            # 2. Cơ chế Retry và Bắt Lỗi
            content = generate_with_retry(prompt)
            
            if content:
                with open(readme_path, "w", encoding="utf-8") as f:
                    f.write(content.strip())
                print(f"✅ HOÀN TẤT: {algo}/README.md")
                total_generated += 1
            else:
                print(f"❌ THẤT BẠI: Không thể tạo file cho {algo} sau nhiều lần thử.")
                
            # Sleep 15 giây để tránh Request Rate Limiting (5 requests/min đối với free tier gemini-2.5-flash)
            time.sleep(15)

    print(f"\n🎉 Kết thúc đợt chạy! {total_generated} file được tạo mới lần này.")
    print(f"📊 Tổng số thuật toán trong thư mục: {total_algorithms}")

if __name__ == "__main__":
    generate_docs()
