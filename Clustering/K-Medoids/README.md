**Mục tiêu của thuật toán:**
Mục tiêu chính của thuật toán K-Medoids là phân chia tập hợp 'n' điểm dữ liệu thành 'k' cụm (cluster) sao cho mỗi điểm dữ liệu thuộc về cụm có medoid gần nhất. Thuật toán cố gắng giảm thiểu tổng độ không tương đồng (dissimilarity) giữa các điểm dữ liệu và medoid đại diện của cụm mà chúng thuộc về. Khác với K-Means sử dụng trọng tâm (centroid) là điểm ảo, K-Medoids sử dụng medoid là một điểm dữ liệu thực tế tồn tại trong tập dữ liệu.

**Cơ chế hoạt động của thuật toán (bằng ngôn ngữ tự nhiên):**
K-Medoids hoạt động theo các bước lặp để tìm ra các medoid và gán cụm tối ưu:
1.  **Khởi tạo:** Chọn ngẫu nhiên 'k' điểm dữ liệu từ tập hợp làm các medoid ban đầu.
2.  **Gán cụm (Assignment Step):** Đối với mỗi điểm dữ liệu còn lại, tính khoảng cách (hoặc độ không tương đồng) của nó với tất cả các medoid hiện tại. Gán điểm dữ liệu đó vào cụm có medoid gần nhất.
3.  **Cập nhật medoid (Update Step):** Đối với mỗi cụm, thuật toán xem xét từng điểm dữ liệu *không phải là medoid* trong cụm đó. Nó giả định rằng nếu điểm này trở thành medoid mới, tổng chi phí (tức là tổng khoảng cách từ tất cả các điểm trong cụm đến medoid mới) sẽ thay đổi như thế nào. Nếu việc thay thế medoid hiện tại bằng một điểm dữ liệu khác trong cùng cụm làm giảm tổng chi phí (hoặc tổng độ không tương đồng) cho cụm đó (hoặc cho toàn bộ dữ liệu), thì sự thay thế này sẽ được chấp nhận, và điểm dữ liệu mới đó trở thành medoid.
4.  **Lặp lại:** Các bước Gán cụm và Cập nhật medoid được lặp lại cho đến khi không có medoid nào thay đổi vị trí nữa, hoặc tổng chi phí không thể giảm thêm.

**Ý nghĩa của thuật toán:**
K-Medoids mang ý nghĩa quan trọng trong việc tạo ra các cụm với những ưu điểm nhất định so với K-Means:
*   **Tính mạnh mẽ với nhiễu (outliers):** Vì medoid là một điểm dữ liệu thực tế và là điểm trung tâm nhất của cụm, nó ít bị ảnh hưởng bởi các điểm dữ liệu ngoại lai hoặc nhiễu hơn so với trọng tâm (centroid) của K-Means, vốn là giá trị trung bình cộng và có thể bị kéo lệch bởi các điểm cực đoan.
*   **Tính linh hoạt với độ đo khoảng cách:** K-Medoids có thể sử dụng bất kỳ độ đo khoảng cách hoặc độ không tương đồng nào hợp lệ (ví dụ: Manhattan, Gower, Hamming), không chỉ giới hạn ở khoảng cách Euclidean. Điều này làm cho nó phù hợp với nhiều loại dữ liệu khác nhau, bao gồm cả dữ liệu định tính hoặc hỗn hợp.
*   **Khả năng giải thích:** Các tâm cụm (medoid) là các điểm dữ liệu thực tế, giúp dễ dàng giải thích và hiểu ý nghĩa của từng cụm hơn (ví dụ: "medoid của cụm này là khách hàng A, người đại diện cho đặc điểm của cả nhóm này").

**Kết quả đạt được sau khi dùng thuật toán:**
Sau khi thuật toán K-Medoids hội tụ, chúng ta sẽ nhận được:
*   Một tập hợp 'k' medoid, mỗi medoid là một điểm dữ liệu thực tế đại diện cho một cụm.
*   Sự phân chia của toàn bộ tập dữ liệu thành 'k' cụm riêng biệt, trong đó mỗi điểm dữ liệu được gán vào cụm có medoid gần nhất.
*   Các cụm được hình thành với mục tiêu giảm thiểu tổng độ không tương đồng giữa các điểm dữ liệu và medoid của chúng, cho thấy các cụm có độ chặt chẽ và tách biệt tốt.

**Trường hợp dữ liệu nên áp dụng thuật toán:**
K-Medoids đặc biệt hữu ích trong các trường hợp sau:
*   **Dữ liệu có nhiễu hoặc các điểm ngoại lai (outliers):** Khi dữ liệu có thể chứa các giá trị cực đoan mà bạn không muốn ảnh hưởng quá nhiều đến tâm cụm.
*   **Khi cần sử dụng các độ đo khoảng cách phi-Euclidean:** Ví dụ: Với dữ liệu văn bản (sử dụng độ đo cosine), dữ liệu định tính, hoặc dữ liệu hỗn hợp (sử dụng độ đo Gower), nơi khoảng cách Euclidean không phù hợp.
*   **Khi yêu cầu tâm cụm phải là các điểm dữ liệu thực tế:** Ví dụ, trong các bài toán chọn đại diện (representative) từ một nhóm, hoặc xác định vị trí tối ưu từ các lựa chọn hiện có (ví dụ: chọn một cửa hàng hiện có làm trung tâm phân phối).
*   **Dữ liệu mà trung bình cộng (centroid) có thể không có ý nghĩa:** Chẳng hạn như dữ liệu nhị phân hoặc dữ liệu định danh, nơi việc tính trung bình không mang lại một điểm dữ liệu có ý nghĩa.