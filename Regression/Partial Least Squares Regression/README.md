**Mục tiêu của thuật toán:**
Mục tiêu chính của Partial Least Squares Regression (PLSR) là xây dựng một mô hình dự báo tuyến tính có khả năng xử lý dữ liệu phức tạp bằng cách kết hợp kỹ thuật giảm chiều dữ liệu (Dimensionality Reduction) và hồi quy (Regression). Thuật toán tập trung vào việc tìm ra các biến tiềm ẩn (latent variables) để tối đa hóa hiệp phương sai (covariance) giữa các biến độc lập ($X$) và biến phụ thuộc ($Y$), thay vì chỉ tập trung vào việc giải thích sự biến thiên của riêng tập $X$.

**Cơ chế hoạt động của thuật toán (bằng ngôn ngữ tự nhiên):**
Thay vì sử dụng toàn bộ các biến đầu vào ban đầu (thường bị nhiễu hoặc trùng lặp thông tin), PLS nén chúng thành một số ít các thành phần mới gọi là "biến tiềm ẩn" (latent components). Quá trình này diễn ra theo cơ chế: Thuật toán chiếu đồng thời cả $X$ và $Y$ vào một không gian thấp chiều hơn. Trong mỗi bước trích xuất, nó tìm kiếm một hướng trong không gian $X$ sao cho khi chiếu dữ liệu lên đó, hướng này không chỉ giải thích được nhiều biến động của $X$ nhất mà còn phải có mối tương quan mạnh nhất với $Y$. Sau khi tìm được các biến tiềm ẩn này, thuật toán thực hiện hồi quy tuyến tính trên chúng để đưa ra dự báo cuối cùng.

**Ý nghĩa của thuật toán:**
PLSR đóng vai trò là giải pháp trung hòa giữa Phân tích thành phần chính (PCA) và Hồi quy đa biến (MLR). Trong khi PCA chỉ quan tâm đến cấu trúc bên trong của $X$ mà bỏ qua $Y$, và MLR dễ bị sụp đổ khi các biến $X$ quá giống nhau, thì PLS lại "nhìn" vào cả hai phía để lọc bỏ nhiễu và chỉ giữ lại những thông tin thực sự có giá trị cho việc dự báo. Nó cho phép mô hình hóa các mối quan hệ phức tạp mà không bị ảnh hưởng bởi hiện tượng quá khớp (overfitting) do có quá nhiều biến đầu vào không cần thiết.

**Kết quả đạt được sau khi dùng thuật toán:**
1. Một bộ hệ số hồi quy ổn định giúp dự báo chính xác giá trị của $Y$ từ dữ liệu $X$ mới.
2. Một tập hợp các biến tiềm ẩn (scores) có số lượng ít hơn nhiều so với số biến gốc, giúp làm gọn mô hình.
3. Các vector trọng số (loadings) giúp nhà nghiên cứu xác định được những biến gốc nào đóng góp quan trọng nhất vào mô hình dự báo.
4. Khả năng giải thích đồng thời sự biến thiên của cả tập biến đầu vào và biến mục tiêu.

**Trường hợp dữ liệu nên áp dụng thuật toán:**
1. Dữ liệu có số lượng đặc trưng (features) nhiều hơn rất nhiều so với số lượng mẫu quan sát ($p > n$).
2. Dữ liệu xảy ra hiện tượng đa cộng tuyến nghiêm trọng (các biến độc lập có tương quan chặt chẽ với nhau).
3. Các lĩnh vực đặc thù như: Hóa học (phân tích phổ), Tin sinh học (dữ liệu gene), hoặc các khảo sát xã hội học có hàng trăm câu hỏi đo lường cùng một khái niệm.
4. Khi cần dự báo đồng thời nhiều biến mục tiêu ($Y$) có liên quan đến nhau từ cùng một tập biến đầu vào $X$.