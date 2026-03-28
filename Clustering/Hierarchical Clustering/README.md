**Mục tiêu của thuật toán:**
Mục tiêu chính của Hierarchical Clustering là xây dựng một cấu trúc phân cấp (hierarchy) của các cụm (clusters) từ dữ liệu, thay vì chỉ tạo ra một tập hợp các cụm phẳng (flat partition). Thuật toán này giúp khám phá các mối quan hệ lồng ghép (nested relationships) giữa các điểm dữ liệu và các cụm ở các mức độ chi tiết khác nhau, cho phép người dùng lựa chọn số lượng cụm phù hợp sau khi quá trình phân cụm đã hoàn tất.

**Cơ chế hoạt động của thuật toán (bằng ngôn ngữ tự nhiên):**
Hãy tưởng tượng bạn có một tập hợp các điểm dữ liệu, mỗi điểm là một "nhóm" riêng biệt ban đầu. Hierarchical Clustering hoạt động theo một trong hai cách chính:
1.  **Phân cụm kết tụ (Agglomerative - Bottom-up):** Đây là cách phổ biến hơn.
    *   Bắt đầu bằng cách coi mỗi điểm dữ liệu là một cụm riêng biệt.
    *   Thuật toán sẽ tìm hai cụm "gần nhau nhất" (dựa trên một tiêu chí khoảng cách như khoảng cách Euclidean và một tiêu chí liên kết như "single-linkage" hoặc "complete-linkage") và hợp nhất chúng thành một cụm mới.
    *   Quá trình hợp nhất này được lặp đi lặp lại. Ở mỗi bước, hai cụm gần nhất sẽ được tìm thấy và hợp nhất, số lượng cụm sẽ giảm đi một.
    *   Quá trình này tiếp tục cho đến khi tất cả các điểm dữ liệu được hợp nhất thành một cụm lớn duy nhất.
    *   Kết quả của quá trình này được biểu diễn bằng một biểu đồ cây gọi là "dendrogram", hiển thị lịch sử của các cụm được hợp nhất.
2.  **Phân cụm phân chia (Divisive - Top-down):** Ngược lại với Agglomerative.
    *   Bắt đầu bằng cách coi tất cả các điểm dữ liệu là một cụm lớn duy nhất.
    *   Thuật toán sẽ chia cụm lớn này thành hai cụm nhỏ hơn dựa trên tiêu chí nào đó.
    *   Quá trình chia tách này lặp đi lặp lại trên các cụm con cho đến khi mỗi điểm dữ liệu trở thành một cụm riêng biệt.

**Ý nghĩa của thuật toán:**
Hierarchical Clustering mang lại ý nghĩa sâu sắc trong việc hiểu cấu trúc tiềm ẩn của dữ liệu. Nó cho phép chúng ta:
*   **Hiểu được mối quan hệ phân cấp:** Thuật toán giúp khám phá cách các đối tượng được nhóm lại với nhau ở các cấp độ trừu tượng khác nhau, từ các cụm nhỏ, chặt chẽ đến các cụm lớn hơn, bao quát hơn.
*   **Không cần xác định trước số cụm:** Không giống như K-Means, người dùng không cần phải chỉ định số lượng cụm 'k' trước khi chạy thuật toán. Số lượng cụm có thể được quyết định sau, bằng cách cắt dendrogram ở một độ cao hoặc mức độ phù hợp.
*   **Khả năng trực quan hóa:** Dendrogram là một công cụ trực quan mạnh mẽ, giúp người dùng dễ dàng diễn giải và phân tích cấu trúc cụm.

**Kết quả đạt được sau khi dùng thuật toán:**
Sau khi áp dụng Hierarchical Clustering, kết quả chính bạn nhận được là:
*   **Một Dendrogram:** Đây là một biểu đồ cây hình thành từ quá trình hợp nhất (hoặc chia tách) các cụm. Trục tung của dendrogram thường biểu thị khoảng cách (hoặc độ tương tự) giữa các cụm khi chúng được hợp nhất, trong khi trục hoành liệt kê các điểm dữ liệu hoặc các cụm con.
*   **Một cấu trúc cụm lồng ghép:** Từ dendrogram, bạn có thể "cắt" cây ở bất kỳ cấp độ nào để tạo ra một tập hợp các cụm không chồng chéo nhau. Mỗi lát cắt ngang trên dendrogram tương ứng với một phân vùng dữ liệu thành một số cụm nhất định.

**Trường hợp dữ liệu nên áp dụng thuật toán:**
Hierarchical Clustering đặc biệt hữu ích trong các trường hợp sau:
*   **Khi số lượng cụm tối ưu không xác định:** Thuật toán này cho phép bạn khám phá số lượng cụm khác nhau bằng cách phân tích dendrogram.
*   **Khi cần hiểu cấu trúc phân cấp của dữ liệu:** Ví dụ như trong phân loại sinh học (phân loại loài), phân tích gen, hoặc tổ chức tài liệu.
*   **Khi kích thước tập dữ liệu không quá lớn:** Mặc dù mạnh mẽ, Hierarchical Clustering có thể tốn kém về mặt tính toán và bộ nhớ ($O(N^3)$ về thời gian và $O(N^2)$ về không gian cho các phương pháp đơn giản nhất) đối với các tập dữ liệu rất lớn.
*   **Khi mong muốn trực quan hóa mối quan hệ giữa các cụm:** Dendrogram cung cấp một cái nhìn sâu sắc trực quan về quá trình phân cụm.