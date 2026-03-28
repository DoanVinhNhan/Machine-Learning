**Mục tiêu của thuật toán:**
Mục tiêu chính của Vector Autoregression (VAR) là mở rộng mô hình tự hồi quy đơn biến (AR) để dự báo đồng thời một hệ thống nhiều chuỗi thời gian có mối quan hệ tương hỗ. Thay vì chỉ dự báo một biến dựa trên quá khứ của chính nó, VAR hướng tới việc nắm bắt các động lực tương tác phức tạp và sự phụ thuộc lẫn nhau giữa các biến số trong cùng một hệ thống theo thời gian.

**Cơ chế hoạt động của thuật toán (bằng ngôn ngữ tự nhiên):**
VAR hoạt động dựa trên một hệ phương trình tuyến tính, trong đó mỗi biến số trong hệ thống đều được coi là một biến phụ thuộc. Giá trị hiện tại của mỗi biến sẽ được giải thích bằng: (1) các giá trị trong quá khứ (độ trễ) của chính nó và (2) các giá trị trong quá khứ của tất cả các biến số khác có trong mô hình. Thuật toán coi tất cả các biến đều là biến nội sinh, nghĩa là chúng có tác động qua lại lẫn nhau. Quá trình huấn luyện mô hình thực chất là việc xác định số lượng độ trễ tối ưu (lag order) và ước lượng các hệ số trong hệ phương trình sao cho sai số dự báo là nhỏ nhất.

**Ý nghĩa của thuật toán:**
Thuật toán mang ý nghĩa quan trọng trong việc phân tích các hệ thống động lực học mà không cần giả định trước biến nào là "nguyên nhân" và biến nào là "kết quả" một cách cứng nhắc. Nó cho phép các nhà khoa học dữ liệu hiểu được cấu trúc tác động lan tỏa: một cú sốc (thay đổi bất ngờ) ở một biến số sẽ ảnh hưởng như thế nào đến các biến còn lại trong tương lai. Điều này giúp VAR trở thành một công cụ mạnh mẽ để phân tích chính sách và hiểu rõ sự vận hành của các hệ thống đa biến phức tạp.

**Kết quả đạt được sau khi dùng thuật toán:**
- **Giá trị dự báo (Forecasts):** Cung cấp các giá trị dự đoán trong tương lai cho tất cả các biến trong hệ thống đồng thời.
- **Hàm phản ứng xung (Impulse Response Functions - IRF):** Biểu đồ thể hiện phản ứng của một biến trong hệ thống khi có một "cú sốc" bất ngờ xảy ra ở một biến khác.
- **Phân rã phương sai sai số dự báo (Forecast Error Variance Decomposition - FEVD):** Xác định tỷ lệ đóng góp của mỗi biến vào sự biến động của các biến còn lại, giúp xác định tầm quan trọng tương đối giữa các thành phần.
- **Kiểm định nhân quả Granger (Granger Causality):** Xác định liệu các giá trị quá khứ của một biến có thực sự giúp ích cho việc dự báo biến khác hay không.

**Trường hợp dữ liệu nên áp dụng thuật toán:**
- **Tính dừng (Stationarity):** Dữ liệu các chuỗi thời gian phải ở dạng dừng (stationary). Nếu không dừng, cần phải lấy sai phân hoặc sử dụng mô hình VECM (Vector Error Correction Model).
- **Mối quan hệ tương hỗ:** Khi các biến số có sự liên kết chặt chẽ và tác động qua lại (ví dụ: mối quan hệ giữa Lạm phát, Lãi suất và GDP; hoặc giá cổ phiếu của các công ty cùng ngành).
- **Kích thước dữ liệu phù hợp:** Số lượng quan sát theo thời gian cần đủ lớn so với số lượng biến và độ trễ để tránh hiện tượng quá khớp (overfitting), vì số lượng tham số cần ước lượng trong VAR tăng lên rất nhanh theo số biến.