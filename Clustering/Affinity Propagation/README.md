**Mục tiêu của thuật toán:**
Mục tiêu chính của Affinity Propagation là tự động xác định các điểm dữ liệu đại diện (gọi là "exemplars") và gán các điểm dữ liệu còn lại vào các exemplar này để hình thành các cụm (clusters). Không giống như nhiều thuật toán phân cụm khác như K-means, Affinity Propagation không yêu cầu người dùng phải chỉ định trước số lượng cụm (k) mà sẽ tự động tìm ra số lượng cụm phù hợp dựa trên dữ liệu.

**Cơ chế hoạt động của thuật toán (bằng ngôn ngữ tự nhiên):**
Affinity Propagation hoạt động dựa trên việc truyền thông điệp (message passing) qua lại giữa tất cả các cặp điểm dữ liệu. Mỗi điểm dữ liệu được coi là một ứng cử viên tiềm năng để trở thành một "exemplar" (một trung tâm cụm đại diện). Thuật toán sử dụng hai loại thông điệp chính:

1.  **Trách nhiệm (Responsibility - `r(i, k)`):** Thông điệp này được gửi từ điểm dữ liệu `i` đến điểm `k`, biểu thị mức độ phù hợp của điểm `k` khi trở thành exemplar cho điểm `i`, có tính đến các exemplar tiềm năng khác cho `i`. Giá trị `r(i, k)` càng cao, điểm `k` càng có khả năng là exemplar tốt cho `i`.
2.  **Khả dụng (Availability - `a(i, k)`):** Thông điệp này được gửi từ điểm dữ liệu `k` đến điểm `i`, biểu thị mức độ phù hợp của việc điểm `i` chọn điểm `k` làm exemplar, có tính đến mức độ phù hợp của `k` làm exemplar cho các điểm khác. Giá trị `a(i, k)` càng cao, điểm `k` càng có sẵn để trở thành exemplar của `i`.

Thuật toán bắt đầu bằng cách tính toán độ tương đồng (`s(i, k)`) giữa tất cả các cặp điểm, thường là bình phương khoảng cách Euclidean âm. Một tham số quan trọng khác là "Preference" (`s(k, k)`), thể hiện mức độ mà một điểm dữ liệu sẵn sàng trở thành exemplar. Giá trị preference càng cao, càng có nhiều điểm trở thành exemplar và số lượng cụm sẽ càng lớn.

Các thông điệp trách nhiệm và khả dụng được cập nhật lặp đi lặp lại cho đến khi các exemplar hội tụ hoặc đạt đến số lượng vòng lặp tối đa. Sau khi hội tụ, mỗi điểm dữ liệu `i` sẽ chọn điểm `k` làm exemplar của mình nếu tổng của `r(i, k)` và `a(i, k)` là lớn nhất. Các điểm dữ liệu tự chọn mình làm exemplar chính là các trung tâm cụm.

**Ý nghĩa của thuật toán:**
Ý nghĩa cốt lõi của Affinity Propagation nằm ở khả năng tự động phát hiện cấu trúc cụm mà không cần thông tin tiên nghiệm về số lượng cụm. Các "exemplar" được chọn là các điểm dữ liệu *thực tế* từ tập dữ liệu, giúp kết quả dễ diễn giải và có ý nghĩa hơn trong nhiều ứng dụng so với các trung tâm cụm trừu tượng. Nó đặc biệt hữu ích khi mục tiêu là tìm ra các điểm đại diện có thể được sử dụng làm "đại diện" cho toàn bộ cụm.

**Kết quả đạt được sau khi dùng thuật toán:**
Sau khi áp dụng Affinity Propagation, chúng ta sẽ thu được:
1.  **Một tập hợp các Exemplar:** Đây là các điểm dữ liệu thực tế từ tập dữ liệu ban đầu, mỗi điểm đại diện cho một cụm.
2.  **Sự phân công cụm:** Mỗi điểm dữ liệu trong tập dữ liệu sẽ được gán cho một trong các exemplar đã được xác định, từ đó hình thành các cụm.
3.  **Số lượng cụm được xác định tự động:** Số lượng cụm (k) không cần phải được chỉ định trước mà được thuật toán tự động xác định dựa trên dữ liệu và tham số preference.

**Trường hợp dữ liệu nên áp dụng thuật toán:**
Affinity Propagation là lựa chọn tốt trong các trường hợp sau:
*   Khi **số lượng cụm (k) không được biết trước** và khó xác định một cách hợp lý.
*   Khi yêu cầu các **trung tâm cụm phải là các điểm dữ liệu thực tế** (exemplars) thay vì các điểm trung bình hoặc tổng hợp. Ví dụ: tìm các khuôn mặt đại diện trong một bộ sưu tập ảnh, tìm các tài liệu tiêu biểu trong một tập văn bản.
*   Khi muốn có một **cách tiếp cận tự động hơn** để phân cụm mà không cần nhiều tinh chỉnh ban đầu.
*   Các tập dữ liệu có **kích thước vừa phải** vì độ phức tạp tính toán của thuật toán là $O(N^2 \log N)$ (trong đó N là số lượng điểm dữ liệu), có thể không hiệu quả với các tập dữ liệu rất lớn.
*   Khi cần phân cụm dựa trên **độ tương đồng** giữa các điểm dữ liệu, mà độ tương đồng này có thể được định nghĩa rõ ràng.