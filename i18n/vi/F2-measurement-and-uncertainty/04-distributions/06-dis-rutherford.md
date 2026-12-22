---
title: Các hạt alpha năm 1910
source: content/F2-measurement-and-uncertainty/04-distributions/06-dis-rutherford.md
source_hash: "810c207c"
translator: agent
reviewed_by: ""
---

Năm 1910, Ernest Rutherford và Hans Geiger đặt câu hỏi: các hạt alpha từ một nguồn phóng xạ bay ra một cách ngẫu nhiên, hay theo từng nhóm [@rutherford1910]? Một nguồn poloni đặt đối diện một màn kẽm sunfua, và mỗi hạt alpha đập vào màn tạo ra một chớp sáng mờ, một sự nhấp nháy. Một người quan sát trong phòng tối nhìn màn qua một kính hiển vi và đóng một tiếp điểm điện ở mỗi chớp sáng. Mỗi lần đóng tạo một vạch trên một băng giấy chạy. Sau đó băng được chia thành các khoảng thời gian bằng một phần tám phút, 7,5 s, và các chớp sáng trong mỗi khoảng được đếm.

Họ đếm được 10 097 hạt trong 2608 khoảng thời gian. Bảng trong bài báo cho biết, với mỗi số hạt $k$, số khoảng thời gian chứa $k$ hạt. Nhà toán học Harry Bateman thêm vào bài báo một ghi chú với định luật mà các lần đến ngẫu nhiên phải tuân theo, chính là @eq:dis-poisson. Bảng này là bộ dữ liệu `rutherford-geiger-1910` của tập sách này.

## Các số đếm so với định luật

Số hạt trung bình trong một khoảng thời gian là $\bar{k} = 10\,097/2608 = 3{,}8715$, với độ bất định chuẩn $\sqrt{\bar{k}/2608} = 0{,}039$ theo @eq:dis-poisson-variance. Định luật Poisson với giá trị trung bình này dự đoán $2608 \times P(k)$ khoảng thời gian có $k$ hạt. Các bảng cho cả hai: các số đếm từ bài báo [@rutherford1910] và các dự đoán $2608 \times P(k)$ với giá trị trung bình 3,8715. @fig:dis-rutherford vẽ chúng.

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| đếm được | 57 | 203 | 383 | 525 | 532 | 408 | 273 | 139 |
| Poisson | 54,3 | 210,3 | 407,1 | 525,3 | 508,4 | 393,7 | 254,0 | 140,5 |

| $k$ | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 trở lên |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| đếm được | 45 | 27 | 10 | 4 | 0 | 1 | 1 | 0 |
| Poisson | 68,0 | 29,2 | 11,3 | 4,0 | 1,3 | 0,4 | 0,1 | 0,04 |

Sự phù hợp là sát qua hai bậc độ lớn của tần số. Mỗi con số đếm được tự nó là một số đếm, nên nó tản quanh dự đoán của nó khoảng căn bậc hai của dự đoán (@eq:dis-sqrt-n). Tính theo đơn vị đó, với $k$ từ 0 đến 11, mọi hiệu trừ một hiệu đều có độ lớn từ 1,2 trở xuống. Hiệu lớn nhất ở $k = 8$: đếm được 45 so với dự đoán 68,0, một hiệu bằng $-2{,}8$ độ lệch chuẩn. Trong khoảng một tá lớp, một hiệu lớn như vậy xuất hiện do ngẫu nhiên trong khoảng 6 phần trăm số bảng như thế. Chương 10 cho một phép kiểm định duy nhất cho mọi lớp cùng một lúc.

::: figure fig:dis-rutherford {fig=f2-04-rutherford width=1}
Các số đếm của Rutherford và Geiger năm 1910. (a) Số khoảng thời gian 7,5 s có $k$ hạt alpha, dưới dạng các cột, và dự đoán Poisson với giá trị trung bình 3,87, dưới dạng các chấm. (b) Hiệu giữa số đếm được và số dự đoán với mỗi $k$ từ 0 đến 11, tính theo đơn vị căn bậc hai của dự đoán, với dải $\pm 2$ được tô màu.
:::

## Phương sai so với giá trị trung bình

Một phép kiểm tra sắc hơn dùng trực tiếp @eq:dis-poisson-variance. Phương sai thực nghiệm của 2608 số đếm là $s^2 = 3{,}696$, nên tỉ số giữa phương sai và giá trị trung bình là
$$ \frac{s^2}{\bar{k}} = \frac{3.696}{3.8715} = 0.955 . $$ {#eq:dis-dispersion}
Với các số đếm Poisson, tỉ số này tản quanh 1 với độ lệch chuẩn gần $\sqrt{2/N} = 0{,}028$ cho $N$ khoảng thời gian. Tỉ số đếm được nằm dưới 1 một khoảng $1{,}6$ độ lệch chuẩn, nên dữ liệu phù hợp với định luật Poisson. Các nhóm hạt sẽ làm tỉ số lớn hơn 1, vì một loạt hạt dồn dập làm đầy một số khoảng thời gian và làm trống các khoảng khác. Một tỉ số dưới 1 sẽ có nghĩa là các sự kiện tránh nhau. Một con mắt chậm, bỏ sót chớp sáng thứ hai ngay sau chớp thứ nhất, sẽ gây ra điều đó. Dữ liệu không cho thấy rõ hiệu ứng nào trong hai hiệu ứng này.

Tốc độ trong thí nghiệm này là 0,52 hạt mỗi giây, khoảng 31 hạt mỗi phút. Đó là phông của một ống đếm Geiger rẻ tiền ngày nay, nên bài thực hành của mục tiếp theo có thể lặp lại phép kiểm tra.

::: example ex:dis-no-alpha (Không có hạt nào)
Theo định luật Poisson với giá trị trung bình của các số đếm, bạn chờ đợi bao nhiêu trong 2608 khoảng thời gian không có hạt alpha nào? So sánh với bảng.

*Ước lượng.* Với giá trị trung bình gần 4, $e^{-4}$ vào khoảng 0,02, nên khoảng 50 khoảng thời gian.

*Giải.* Theo @eq:dis-poisson, $P(0) = e^{-3{,}8715} = 0{,}02083$. Số kì vọng là $2608 \times 0{,}02083 = 54{,}3$ khoảng thời gian. Bảng có 57.

*Kiểm tra.* Số đếm 57 khoảng thời gian tản quanh kì vọng của nó khoảng $\sqrt{54{,}3} = 7{,}4$. Hiệu, 2,7, bằng 0,4 lần con số đó, nằm gọn trong độ tản.
:::
