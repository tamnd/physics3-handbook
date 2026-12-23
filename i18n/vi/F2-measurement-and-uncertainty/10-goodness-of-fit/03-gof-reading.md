---
title: Đọc khi bình phương
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/03-gof-reading.md
source_hash: "2ed23872"
translator: agent
reviewed_by: ""
---

Một phép khớp cho $\chi^2 = 18$ với 8 bậc tự do. Giá trị kì vọng là 8 và độ tản là 4, nên giá trị này nằm trên giá trị trung bình 2,5 lần độ tản. Phép khớp sai, hay thí nghiệm gặp không may? Xác suất cho câu trả lời, và câu trả lời không bao giờ chỉ là có hoặc không.

## Xác suất của một khi bình phương lớn hơn

Hãy hình dung thí nghiệm được lặp lại nhiều lần, mỗi lần với một mô hình đúng và các độ bất định đúng. Tỉ lệ các lần lặp cho khi bình phương ít nhất lớn bằng giá trị của bạn là
$$ P(\chi^2 \ge \chi^2_\mathrm{obs}) = \int_{\chi^2_\mathrm{obs}}^{\infty} \varphi_\nu(t)\,\mathrm{d}t , $$ {#eq:gof-tail}
trong đó $\varphi_\nu$ là mật độ khi bình phương với $\nu$ bậc tự do. Đó là diện tích của phần đuôi phía sau giá trị quan sát được (@fig:gof-tail). Một bảng tính cho nó bằng hàm `CHISQ.DIST.RT`, và math3:P2, Chương 6, xem các xác suất phần đuôi như thế là những phép kiểm tra.

::: figure fig:gof-tail {fig=f2-10-tail width=0.9 interactive=gof-tail-area}
Mật độ khi bình phương với $\nu = 8$, theo $\chi^2$ từ 0 đến 30. Phần đuôi tô đậm phía sau $\chi^2 = 18$ có diện tích 0,021. Diện tích tô nhạt phía dưới $\chi^2 = 1{,}6$ là 0,009. Các đường nét đứt đánh dấu phân vị thứ 2,5 và phân vị thứ 97,5, là 2,18 và 17,53. Trong hình động, người đọc đặt $\nu$ và kéo hai giá trị quan sát được, và hai diện tích được cập nhật.
:::

::: example ex:gof-tail-18 (Khi bình phương bằng 18 với 8 bậc tự do)
Một đường thẳng qua mười điểm cho $\chi^2 = 18{,}0$. Một mô hình đúng với các độ bất định đúng cho giá trị bằng hoặc lớn hơn thế thường xuyên đến mức nào?

*Ước lượng.* Giá trị trung bình là 8 và độ tản là $\sqrt{16} = 4$. Giá trị này nằm trên giá trị trung bình 2,5 lần độ tản, và phần đuôi dài bên phải làm những giá trị như thế phổ biến hơn một chút so với một phân bố Gauss. Hãy chờ đợi khoảng 2 phần trăm.

*Giải.* Với $\nu = 10 - 2 = 8$, @eq:gof-tail cho $P(\chi^2 \ge 18) = 0{,}021$.

*Kiểm tra.* Phân vị thứ 97,5 với $\nu = 8$ là 17,53, hơi nhỏ hơn 18, nên phần đuôi phía sau 18 phải nhỏ hơn 0,025 một chút. Đúng như vậy.

*Ý nghĩa.* Khoảng một trong 47 phép khớp đúng cho kết quả tệ đến thế. Như vậy là đủ hiếm để đi tìm một nguyên nhân, nhưng chưa đủ hiếm để chắc chắn rằng nguyên nhân đó tồn tại. Hãy xem đồ thị phần dư: một khuôn mẫu ở đó sẽ chỉ ra nguyên nhân, còn độ tản thuần túy sẽ gợi ý sự không may hoặc các độ bất định hơi quá nhỏ.
:::

Không có ranh giới cố định nào chia một phép khớp tốt với một phép khớp tồi, dù nhiều người đánh dấu một phép khớp khi xác suất xuống dưới 0,05 hoặc 0,01. Thế nhưng 3 phần trăm các phép khớp đúng cho xác suất 0,03 hoặc nhỏ hơn, và một phòng thí nghiệm khớp hàng trăm đường thẳng sẽ gặp chúng. Hãy báo cáo giá trị, và để người đọc tự đánh giá.

## Quá lớn

Một khi bình phương lớn hơn nhiều so với $\nu$ có hai loại nguyên nhân: hoặc mô hình sai, hoặc các độ bất định quá nhỏ. Đó là nguyên nhân nào? Riêng khi bình phương không trả lời được, nhưng đồ thị phần dư thường trả lời được. Một mô hình sai để lại một hình dạng trong các phần dư, chẳng hạn hình vòm của dây cao su. Các độ bất định quá nhỏ để lại độ tản thuần túy, chỉ là quá rộng.

@fig:gof-wrong-u cho thấy nguyên nhân thứ hai. Lò xo của @fig:gof-opening có $\chi^2 = 11{,}6$ với 8 bậc tự do khi mỗi chiều dài có $u$ đúng là 1,0 mm. Giả sử học sinh đã nêu $u = \qty{0.5}{mm}$, nửa độ rộng của vạch chia nhỏ nhất. Mọi số hạng tăng 4 lần, và $\chi^2 = 46{,}3$. Xác suất của một giá trị lớn như thế là $2 \times 10^{-7}$, thế nhưng định luật Hooke không hề sai.

::: figure fig:gof-wrong-u {fig=f2-10-wrong-u width=1}
Lò xo mô phỏng của @fig:gof-opening với ba lựa chọn cho $u$ đã nêu, vẽ thành các phần dư theo khối lượng tải $m$, tính bằng mm. Mỗi hình vẽ cùng mười phần dư với các thanh $\pm u$. (a) $u = \qty{0.5}{mm}$, quá nhỏ: chín trong mười thanh không chạm đường không, và $\chi^2 = 46{,}3$ với $\nu = 8$. (b) $u = \qty{1.0}{mm}$, đúng bằng độ tản thật: bốn thanh cắt đường không và sáu thanh kia dừng cách nó chưa tới 0,6 chiều dài thanh, và $\chi^2 = 11{,}6$. (c) $u = \qty{2.5}{mm}$, quá lớn: mọi thanh đều cắt đường không với khoảng dư thừa, và $\chi^2 = 1{,}85$.
:::

## Quá nhỏ

Một khi bình phương nhỏ hơn nhiều so với $\nu$ cũng là một lời cảnh báo. Xác suất của một giá trị ít nhất nhỏ bằng thế là diện tích của phần đuôi bên trái, $P(\chi^2 \le \chi^2_\mathrm{obs})$. Điều gì có thể làm khi bình phương nhỏ đến thế? Các độ bất định đã nêu có thể quá lớn, có lẽ vì một khoảng biến thiên hay một giới hạn sai số đã được dùng làm $u$. Các điểm có thể tương quan, nên chúng tản quanh phép khớp ít hơn so với các điểm độc lập. Hoặc dữ liệu có thể đã bị chọn lọc, làm trơn hay sao chép.

::: example ex:gof-small (Khi bình phương rút gọn bằng 0,2 với mười điểm)
Một bạn cùng lớp khớp một đường thẳng với mười điểm và báo cáo $\chi^2/\nu = 0{,}2$ như một phép khớp xuất sắc. Điều đó gợi ý gì?

*Ước lượng.* Với $\nu = 8$, dải của @fig:gof-reduced-band đi từ 0,27 đến 2,19. Giá trị 0,2 nằm dưới dải này.

*Giải.* Khi bình phương là $0{,}2 \times 8 = 1{,}6$. Xác suất của một giá trị nhỏ bằng thế hoặc nhỏ hơn là $P(\chi^2 \le 1{,}6) = 0{,}009$ với $\nu = 8$ (@fig:gof-tail, diện tích tô nhạt).

*Kiểm tra.* Các độ bất định quá lớn $k$ lần làm $\chi^2$ chia cho $k^2$. Để đưa $\chi^2/\nu$ từ 0,2 lên 1 cần $k = 1/\sqrt{0{,}2} = 2{,}2$.

*Ý nghĩa.* Phép khớp không xuất sắc mà đáng ngờ: chỉ khoảng một trong 110 phép khớp đúng có độ tản nhỏ đến thế. Nguyên nhân khả dĩ nhất là mỗi $u$ đã nêu lớn gấp khoảng hai lần, và khi đó các độ bất định của $A$ và $B$ cũng vậy. Hãy hỏi mỗi $u(y_i)$ đã được tìm ra sao trước khi thu nhỏ nó, vì tương quan giữa các điểm là nguyên nhân thường gặp còn lại.
:::

## Điều khi bình phương không cho biết

Một khi bình phương tốt không phải là bằng chứng rằng mô hình đúng. Một mô hình sai có thể ẩn trong các độ bất định quá lớn, như lò xo của @fig:gof-wrong-u, hình (c), sẽ che giấu một chỗ uốn nhỏ. Khi bình phương cũng không thấy được một sai số mà mọi điểm cùng chịu. Một thước dây đọc dài hơn 1 phần trăm làm mọi chiều dài thay đổi theo cùng một tỉ lệ, đường thẳng vẫn thẳng, và $\chi^2$ hầu như không đổi. Những hiệu ứng hệ thống như thế thuộc về bảng ngân sách độ bất định của Chương 5, không thuộc về phép khớp. Và $\chi^2$ là một con số cho mọi điểm, nên nó không thể chỉ ra điểm hay vùng nào sai; đồ thị phần dư làm việc đó.

::: check chk:gof-reading
1. Một phép khớp cho $\chi^2 = 2{,}0$ với $\nu = 12$. Giá trị đó quá lớn, quá nhỏ hay bình thường? Nêu một nguyên nhân có thể có.
2. Nêu hai loại nguyên nhân của một khi bình phương quá lớn, và cho biết đồ thị phần dư có thể phân biệt chúng ra sao.
3. Vì sao một phép khớp có khi bình phương hoàn hảo vẫn có thể cho một hệ số góc sai?
:::
