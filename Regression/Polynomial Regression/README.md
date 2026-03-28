**Mục tiêu của thuật toán:**
Xây dựng một mô hình toán học nhằm tìm ra mối quan hệ phi tuyến giữa biến độc lập ($X$) và biến phụ thuộc ($y$). Mục tiêu chính là khớp một "đường cong" tối ưu vào các điểm dữ liệu sao cho tổng bình phương sai lệch giữa giá trị dự báo và giá trị thực tế là nhỏ nhất, giúp mô tả chính xác hơn xu hướng của dữ liệu khi đường thẳng không còn hiệu quả.

**Cơ chế hoạt động của thuật toán (bằng ngôn ngữ tự nhiên):**
Thuật toán này thực chất là một dạng mở rộng của Hồi quy tuyến tính (Linear Regression). Thay vì giả định mối quan hệ là một đường thẳng đơn giản, nó tiến hành biến đổi các đặc trưng (features) ban đầu thành các bậc cao hơn (ví dụ: từ $x$ tạo thêm $x^2, x^3...$). Sau khi đã có tập đặc trưng mới này, thuật toán sẽ áp dụng kỹ thuật hồi quy tuyến tính thông thường để tìm ra các hệ số tương ứng. Kết quả thu được về mặt hình học sẽ là một đường cong đa thức uốn lượn theo cấu trúc của dữ liệu trong không gian.

**Ý nghĩa của thuật toán:**
Polynomial Regression đóng vai trò quan trọng trong việc giải quyết các bài toán có tính chất phức tạp mà Hồi quy tuyến tính đơn giản bị hạn chế (Underfitting). Nó cho phép mô hình hóa các hiện tượng thực tế như sự tăng trưởng lũy thừa, sự bão hòa của thị trường hoặc các phản ứng hóa học. Thuật toán này giúp linh hoạt hóa mô hình bằng cách thay đổi bậc của đa thức (degree) để khớp với độ cong của dữ liệu.

**Kết quả đạt được sau khi dùng thuật toán:**
Kết quả là một hàm số đa thức bậc $n$ (ví dụ: $y = \theta_0 + \theta_1x + \theta_2x^2 + ...$) với các hệ số tối ưu cho từng bậc. Mô hình này cung cấp khả năng dự báo giá trị đầu ra với sai số thấp hơn (MSE nhỏ hơn) và hệ số xác định ($R^2$) cao hơn so với hồi quy tuyến tính khi áp dụng trên các tập dữ liệu có tính phi tuyến.

**Trường hợp dữ liệu nên áp dụng thuật toán:**
- Khi biểu đồ phân tán (Scatter Plot) cho thấy các điểm dữ liệu không nằm trên một đường thẳng mà có dạng hình parabol, hình chữ S hoặc các đường cong phức tạp khác.
- Khi mối quan hệ giữa các biến có sự thay đổi tốc độ (ví dụ: ban đầu tăng chậm nhưng sau đó tăng rất nhanh).
- Các bài toán thực tế như: dự báo quỹ đạo chuyển động của vật thể, dự báo tăng trưởng dân số, hoặc phân tích sự biến động giá cả trong các lĩnh vực có tính chu kỳ.