---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/04-distributions/08-dis-misconceptions.md
source_hash: "a5775d5d"
translator: agent
reviewed_by: ""
---

Biểu đồ tần số trông đơn giản, và chính vì thế mà sáu ý sai về phân bố lọt vào các báo cáo thực hành. Dưới đây là từng ý, cùng bằng chứng bác bỏ nó.

::: misconception mis:dis-all-gaussian (Mọi sai số đều theo phân bố Gauss)
Một sai số làm tròn theo phân bố chữ nhật, một số đếm theo phân bố Poisson, và một sơ suất không thuộc về quy luật gọn gàng nào (@sec:dis-uniform, @sec:dis-poisson). Phân bố Gauss xuất hiện khi nhiều sai số nhỏ độc lập cộng lại, không sai số nào chiếm ưu thế (@sec:dis-clt). Các số đếm của một phông 0,5 lần mỗi giây, trong @fig:dis-opening (b), hoàn toàn không phải hình chuông. Hãy nhìn hình dạng trước khi bạn dùng các tỉ lệ của phân bố Gauss.
:::

::: misconception mis:dis-two-sigma-wrong (Một số đọc nằm ngoài hai độ lệch chuẩn là sai)
Với các sai số theo phân bố Gauss, cứ 22 số đọc thì có một số nằm ngoài $\pm 2\sigma$ (@sec:dis-gaussian). Trong 20 số đọc tốt, có ít nhất một số nằm xa như thế với xác suất 0,61 (@ex:dis-two-sigma). Một số đọc ở xa là lí do để tìm một nguyên nhân, không phải lí do để bỏ nó. Ngoài $\pm 4\sigma$, phân bố Gauss cho một trên 16 000, và ở đó một số đọc đáng được xem xét kĩ.
:::

::: misconception mis:dis-histogram-is-distribution (Một biểu đồ tần số chính là phân bố)
Một biểu đồ tần số là một ước lượng của mật độ, với độ tản khoảng $\sqrt{n_j}$ trong mỗi khoảng và một hình dạng phụ thuộc vào độ rộng khoảng (@sec:dis-histograms, @fig:dis-bin-widths). Mười nghìn số đọc trong các khoảng hẹp vẫn cho thấy những bước nhảy mà mật độ không có. Các chỗ lồi lõm của một biểu đồ tần số năm mươi số đọc phần lớn là nhiễu.
:::

::: misconception mis:dis-sqrt-n-always (Độ bất định của một số đếm luôn là căn bậc hai của nó)
Quy tắc $u(N) = \sqrt{N}$ đúng với một số đếm các sự kiện độc lập với tốc độ không đổi, được đếm trực tiếp (@eq:dis-sqrt-n). Nó không đúng với một con số đã nhân hệ số, như một màn hiển thị cho mười lần số tiếng tách. Nó cũng không đúng với các sự kiện đến theo nhóm, như các xe ô tô trong một hàng chờ. Nó không đúng với một ống đếm bỏ sót sự kiện ở tốc độ cao. Nó cũng không đúng với một con số hoàn toàn không phải số đếm các sự kiện ngẫu nhiên, như các điểm ảnh nóng của máy ảnh, có mặt trong mọi khung hình. Phép kiểm tra là tỉ số giữa phương sai và giá trị trung bình trong các lần đếm lặp lại (@sec:dis-poisson, @lab:dis-counting).
:::

::: misconception mis:dis-average-gaussian (Lấy trung bình luôn cho một phân bố Gauss)
Định lí giới hạn trung tâm cần các sai số độc lập có phương sai hữu hạn, không sai số nào chiếm ưu thế (@sec:dis-clt). Một sai số làm tròn lớn giữ một đỉnh phẳng trong tổng, và một sai số có đuôi nặng như một sai số Cauchy hoàn toàn không giảm đi khi lấy trung bình (@fig:dis-no-bell). Các số đọc tương quan, như trong Chương 3, phá vỡ điều kiện thứ nhất.
:::

::: misconception mis:dis-wider-worse (Một biểu đồ tần số rộng hơn nghĩa là một dụng cụ tồi hơn)
Độ rộng của một biểu đồ tần số là độ trải của các số đọc đơn lẻ, do nhiễu và các điều kiện quyết định. Một cảm biến được lấy mẫu nhanh hơn cho qua nhiều nhiễu hơn. BMI160 có nhiễu 0,5 mg ở 12,5 Hz và 1,3 mg ở 100 Hz [@bosch2020bmi160]. Vậy mà giá trị trung bình của một giây số đọc có độ bất định gần như nhau, 0,14 mg và 0,13 mg, nếu các số đọc độc lập. Và một biểu đồ tần số rộng từ một đại lượng biến đổi, như một chiếc điện thoại đang dao động, cho thấy đại lượng đó, không phải dụng cụ. Hãy so sánh các dụng cụ bằng độ bất định của kết quả, trong các điều kiện đã nêu (@sec:dis-histograms).
:::
