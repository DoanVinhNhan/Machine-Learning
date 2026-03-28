**Mục tiêu của thuật toán:**
Mục tiêu chính của thuật toán Multi-layer Perceptron (MLP) trong nhóm Classification là học một ánh xạ phi tuyến tính từ tập dữ liệu đầu vào đến các nhãn lớp đầu ra. Cụ thể, nó nhằm mục đích xây dựng một mô hình có khả năng phân loại các mẫu dữ liệu mới chưa từng thấy vào một trong các lớp đã được định nghĩa trước, bằng cách tìm ra các ranh giới quyết định phức tạp trong không gian đặc trưng. MLP được thiết kế để giải quyết các vấn đề phân loại mà dữ liệu không thể được tách biệt bằng một đường thẳng hoặc mặt phẳng đơn giản (tức là không khả năng tách tuyến tính).

**Cơ chế hoạt động của thuật toán (bằng ngôn ngữ tự nhiên):**
MLP hoạt động như một mạng lưới các "nơ-ron" nhân tạo được tổ chức thành nhiều lớp.
1.  **Lớp đầu vào (Input Layer):** Dữ liệu được đưa vào mạng qua lớp này. Mỗi đặc trưng của mẫu dữ liệu tương ứng với một nơ-ron đầu vào.
2.  **Lớp ẩn (Hidden Layers):** Từ lớp đầu vào, dữ liệu được truyền tới một hoặc nhiều lớp ẩn. Trong mỗi nơ-ron của lớp ẩn, dữ liệu từ các nơ-ron của lớp trước đó được nhân với các "trọng số" (weight) riêng biệt, sau đó cộng lại với một "độ lệch" (bias). Kết quả tổng này sau đó được đưa qua một "hàm kích hoạt" (activation function) phi tuyến tính (ví dụ: ReLU, Sigmoid, Tanh) để tạo ra đầu ra của nơ-ron đó. Chức năng của các lớp ẩn là trích xuất và học các biểu diễn phức tạp, trừu tượng từ dữ liệu đầu vào.
3.  **Lớp đầu ra (Output Layer):** Đầu ra từ lớp ẩn cuối cùng được truyền tới lớp đầu ra. Đối với bài toán phân loại, mỗi nơ-ron ở lớp đầu ra thường đại diện cho một lớp. Các giá trị đầu ra từ lớp này (thường sau khi qua hàm kích hoạt như Softmax cho phân loại đa lớp hoặc Sigmoid cho phân loại nhị phân) biểu thị xác suất mà mẫu dữ liệu thuộc về từng lớp tương ứng.
4.  **Lan truyền tiến (Forward Propagation):** Quá trình dữ liệu di chuyển từ lớp đầu vào, qua các lớp ẩn, đến lớp đầu ra để tạo ra dự đoán được gọi là lan truyền tiến.
5.  **Hàm mất mát (Loss Function):** Sau khi có dự đoán, hàm mất mát (ví dụ: Cross-entropy cho phân loại) được sử dụng để đo lường mức độ sai lệch giữa dự đoán của mạng và nhãn thực tế.
6.  **Lan truyền ngược (Backpropagation):** Đây là trái tim của quá trình học. Dựa trên giá trị mất mát, thuật toán sẽ tính toán "độ dốc" (gradient) của hàm mất mát đối với mỗi trọng số và độ lệch trong mạng. Độ dốc này cho biết hướng và mức độ cần điều chỉnh các trọng số và độ lệch để giảm thiểu mất mát.
7.  **Cập nhật trọng số:** Các trọng số và độ lệch được cập nhật từng chút một theo hướng ngược lại của độ dốc (sử dụng các thuật toán tối ưu như Gradient Descent) để làm cho mạng đưa ra dự đoán chính xác hơn trong lần lặp tiếp theo. Quá trình lan truyền tiến và lan truyền ngược được lặp đi lặp lại hàng ngàn, hàng triệu lần với các tập con dữ liệu (batch) cho đến khi mạng học được cách phân loại hiệu quả.

**Ý nghĩa của thuật toán:**
MLP là nền tảng của nhiều mô hình học sâu hiện đại, đóng vai trò quan trọng trong việc mở đường cho các tiến bộ trong Trí tuệ Nhân tạo. Ý nghĩa chính của nó bao gồm:
*   **Học được mối quan hệ phi tuyến tính:** Khác với các mô hình tuyến tính, MLP có khả năng học và mô hình hóa các mối quan hệ phức tạp, phi tuyến tính trong dữ liệu nhờ việc sử dụng các hàm kích hoạt phi tuyến tính trong các lớp ẩn.
*   **Bộ xấp xỉ hàm phổ quát (Universal Function Approximator):** Với đủ số lượng nơ-ron và lớp ẩn, MLP có khả năng xấp xỉ bất kỳ hàm liên tục nào với độ chính xác mong muốn, khiến nó trở thành một công cụ mạnh mẽ để giải quyết nhiều loại vấn đề.
*   **Tính tổng quát và linh hoạt:** Cấu trúc của MLP rất linh hoạt, có thể điều chỉnh số lượng lớp ẩn và số lượng nơ-ron trong mỗi lớp để phù hợp với độ phức tạp của bài toán.
*   **Khả năng học biểu diễn:** Các lớp ẩn của MLP có thể học các biểu diễn dữ liệu cấp cao hơn, trừu tượng hơn từ các đặc trưng thô ban đầu, điều này rất hữu ích trong nhiều ứng dụng thực tế.

**Kết quả đạt được sau khi dùng thuật toán:**
Sau khi quá trình huấn luyện hoàn tất, thuật toán MLP sẽ cho ra một mô hình đã được "học" (trained model) với các trọng số và độ lệch được tối ưu hóa. Mô hình này có khả năng:
*   **Phân loại dự đoán:** Với một mẫu dữ liệu mới chưa từng thấy, mô hình có thể dự đoán lớp mà mẫu đó thuộc về.
*   **Ranh giới quyết định phức tạp:** Mô hình đã học được một tập hợp các ranh giới quyết định (decision boundaries) trong không gian đặc trưng, cho phép phân tách các lớp dữ liệu một cách hiệu quả, ngay cả khi các ranh giới này là phi tuyến tính và phức tạp.
*   **Chỉ số hiệu suất:** Kết quả của mô hình có thể được đánh giá thông qua các chỉ số như độ chính xác (accuracy), độ chính xác (precision), độ thu hồi (recall), điểm F1-score, và đường cong ROC-AUC, cho biết mức độ hiệu quả của mô hình trong việc phân loại.

**Trường hợp dữ liệu nên áp dụng thuật toán:**
MLP là một lựa chọn mạnh mẽ cho nhiều loại vấn đề phân loại, đặc biệt khi:
*   **Dữ liệu có mối quan hệ phi tuyến tính:** Khi các lớp trong dữ liệu không thể được tách biệt bằng một đường thẳng hoặc mặt phẳng đơn giản. Ví dụ, phân loại hình ảnh dựa trên các đặc trưng phức tạp, hoặc các bài toán phân loại dữ liệu bảng có tương tác phức tạp giữa các đặc trưng.
*   **Cần một bộ phân loại mạnh mẽ và tổng quát:** MLP thường được sử dụng như một mô hình cơ bản hoặc một điểm khởi đầu tốt cho các bài toán phân loại tổng quát trước khi cân nhắc các mô hình học sâu chuyên biệt hơn (như CNN cho hình ảnh, RNN cho chuỗi).
*   **Kích thước dữ liệu vừa phải đến lớn:** MLP có thể hoạt động tốt với lượng dữ liệu đủ lớn để học được các mẫu phức tạp mà không bị quá khớp (overfitting).
*   **Dữ liệu dạng bảng (Tabular Data):** Khi các đặc trưng đã được trích xuất và mã hóa thành dạng số, MLP có thể là một công cụ hiệu quả để phân loại.
*   **Không có cấu trúc không gian/thời gian rõ ràng:** Mặc dù MLP có thể được áp dụng cho dữ liệu hình ảnh hoặc chuỗi bằng cách làm phẳng dữ liệu, nhưng hiệu quả tối ưu hơn khi các đặc trưng đã được trích xuất hoặc khi dữ liệu không có cấu trúc không gian/thời gian vốn có cần được khai thác bởi các kiến trúc chuyên biệt hơn.