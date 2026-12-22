---
title: Vì sao có nhiều hình chuông đến vậy
source: content/F2-measurement-and-uncertainty/04-distributions/05-dis-clt.md
source_hash: "c3bce049"
translator: agent
reviewed_by: ""
---

Nhiễu của một gia tốc kế là tổng của nhiều hiệu ứng nhỏ: chuyển động nhiệt của các electron trong mạch, độ rung pha của đồng hồ, sự làm tròn của bộ chuyển đổi. Không hiệu ứng nào trong số đó theo phân bố Gauss. Vậy mà tổng của chúng, trong @fig:dis-opening, là một hình chuông. Tổng của ba sai số làm tròn đã gần với một hình chuông (@sec:dis-uniform). Đây không phải là ngẫu nhiên.

## Định lí giới hạn trung tâm

Cho một đại lượng là tổng của $n$ sai số độc lập $e_1, \ldots, e_n$, với các giá trị trung bình $\mu_i$ và các phương sai hữu hạn $\sigma_i^2$. *Định lí giới hạn trung tâm* nói rằng khi $n$ tăng, phân bố của tổng tiến tới một phân bố Gauss. Phân bố đó có giá trị trung bình $\sum \mu_i$ và phương sai $\sum \sigma_i^2$, miễn là không sai số nào chiếm ưu thế trong phương sai. Các sai số có thể có hình dạng bất kì, và các hình dạng có thể khác nhau. Ba điều kiện làm nên định lí:

- các sai số độc lập;
- mỗi sai số có một phương sai hữu hạn;
- không sai số đơn lẻ nào đóng góp một phần lớn của tổng phương sai, dù $n$ lớn đến đâu.

Định lí không nói gì về việc $n$ phải lớn đến đâu. Điều đó phụ thuộc vào các hình dạng. Các sai số đối xứng có đuôi ngắn, như các sai số làm tròn, cho một hình chuông tốt chỉ với ba hoặc bốn số hạng. Các sai số lệch cần nhiều hơn rất nhiều. @fig:dis-dice-sums cho thấy tổng số chấm khi gieo $n$ con xúc xắc. Một con xúc xắc cho phân bố phẳng, hai con cho một hình tam giác, và năm con đã cho một hình chuông mà phân bố Gauss bám theo trong phạm vi vài phần trăm của đỉnh.

::: figure fig:dis-dice-sums {fig=f2-04-dice-sums width=1 interactive=central-limit}
Các xác suất của tổng số chấm của $n$ con xúc xắc cân đối, tính chính xác, dưới dạng các cột, với $n = 1$, 2, 5 và 20. Phân bố Gauss có giá trị trung bình $3{,}5n$ và phương sai $35n/12$ được vẽ chồng lên các cột với $n = 2$, 5 và 20.
:::

Định lí cũng giải thích vì sao một số đếm của nhiều sự kiện có dạng hình chuông (@fig:dis-poisson-means). Chia thời gian thành nhiều đoạn ngắn; số đếm là tổng các số đếm trong các đoạn, và chúng độc lập với nhau. Vậy một phân bố Poisson có giá trị trung bình lớn thì gần với một phân bố Gauss có $\sigma = \sqrt{\mu}$. Và định lí giải thích Chương 3. Một giá trị trung bình là một tổng chia cho $n$, nên các giá trị trung bình của @fig:rep-root-n gần với phân bố Gauss ngay cả khi các số đọc đơn lẻ thì không.

::: example ex:dis-twenty-dice (Hai mươi con xúc xắc)
Bạn gieo 20 con xúc xắc cân đối. Tìm xác suất để tổng số chấm bằng 80 trở lên, từ phân bố Gauss của định lí giới hạn trung tâm, và so sánh với giá trị chính xác.

*Ước lượng.* Một con xúc xắc có độ lệch chuẩn khoảng 1,7, nên tổng có giá trị trung bình 70 và độ trải khoảng $1{,}7\sqrt{20} \approx 8$. Khi đó 80 nằm xa hơn một độ lệch chuẩn một chút: có lẽ 10 phần trăm.

*Giải.* Một con xúc xắc có giá trị trung bình 3,5 và phương sai $35/12 = 2{,}917$, nên tổng có giá trị trung bình 70 và độ lệch chuẩn $\sqrt{20 \times 2{,}917} = 7{,}64$. Tổng chỉ nhận các giá trị nguyên, nên coi "80 trở lên" là "trên 79,5": $z = (79{,}5 - 70)/7{,}64 = 1{,}24$. Phân bố Gauss cho $P(z > 1{,}24) = 0{,}107$.

*Kiểm tra.* Tổng chính xác trên mọi cách gieo cho 0,1075. Không có nửa bước, phân bố Gauss phía trên $(80 - 70)/7{,}64 = 1{,}31$ cho 0,095, thấp quá 11 phần trăm. Một tổng các số nguyên cần có nửa bước.
:::

## Khi định lí thất bại

Mỗi điều kiện đều có thể không thỏa mãn trong một phép đo. Nếu một sai số lớn hơn nhiều so với các sai số còn lại, tổng mang hình dạng của nó. @fig:dis-no-bell (a) cộng mười sai số chữ nhật nhỏ với một sai số rộng gấp mười lần. Biểu đồ tần số giữ một đỉnh phẳng, vì sai số lớn mang 91 phần trăm phương sai. Điều này xảy ra khi một phép làm tròn thô hơn nhiều so với mọi phần khác của một phép đo.

Nếu các sai số có đuôi nặng, phương sai thậm chí có thể không tồn tại. Phân bố Cauchy có mật độ $1/[\pi\gamma(1 + x^2/\gamma^2)]$ với nửa độ rộng $\gamma$. Nó là hình dạng của một vạch cộng hưởng và của tỉ số của hai sai số theo phân bố Gauss. Tích phân phương sai của nó trong @eq:dis-mean-variance phân kì. Giá trị trung bình của $n$ số đọc Cauchy có cùng phân bố Cauchy như một số đọc: lấy trung bình hoàn toàn không giúp gì (@fig:dis-no-bell (b)). Dữ liệu thật hiếm khi cực đoan như vậy. Nhưng các sơ suất và các sai số lớn thỉnh thoảng xảy ra cho những đuôi nặng hơn phân bố Gauss. Khi đó một giá trị trung bình bị các số đọc ở xa kéo đi nhiều hơn mức định lí gợi ý.

::: figure fig:dis-no-bell {fig=f2-04-no-bell width=1}
Hai tổng không trở thành hình chuông, mỗi tổng mô phỏng 100 000 lần. (a) Mười sai số chữ nhật nhỏ có nửa độ rộng 1 cộng với một sai số có nửa độ rộng 10. Biểu đồ tần số của tổng có đỉnh phẳng và sườn dốc, bên cạnh phân bố Gauss nét đứt có cùng độ lệch chuẩn. (b) Các giá trị trung bình của 1, 10 và 100 số đọc Cauchy có nửa độ rộng 1: ba biểu đồ tần số trùng nhau.
:::
