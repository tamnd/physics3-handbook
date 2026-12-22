---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/08-combining-measurements/08-cmb-misconceptions.md
source_hash: "aabe9701"
translator: agent
reviewed_by: ""
---

Gộp các kết quả trông như phép tính số học, và phép tính thì ngắn, nên các sai lầm đến từ các điều kiện. Dưới đây là sáu ý sai hay gặp trong báo cáo thực hành và trên báo chí, mỗi ý kèm bằng chứng bác bỏ nó. Gộp lại, chúng trả lời phần Dự đoán.

::: misconception mis:cmb-plain-mean (Trung bình cộng là cách gộp kết quả công bằng)
Trung bình cộng cho một kết quả kém tiếng nói ngang với một kết quả tốt, và như thế không công bằng với kết quả tốt. Với các trọng số $1/u^2$ của @sec:cmb-weighted-mean, kết quả có độ bất định bằng một nửa được tính gấp bốn. Đây là lời giải cho câu hỏi thứ nhất của phần Dự đoán. Con lắc, 9,81 m/s² với $u = 0{,}02$, và điện thoại nằm yên, 9,78 m/s² với $u = 0{,}04$, gộp lại thành 9,804 m/s², gần con lắc (@exr:cmb-predict-check). Với ba giá trị của $g$, trung bình cộng có $u = \qty{0.0113}{m/s^2}$, kém hơn riêng con lắc của bạn cùng lớp, còn trung bình có trọng số có 0,0091 m/s².
:::

::: misconception mis:cmb-large-u-useless (Một kết quả có độ bất định lớn không đóng góp gì)
Nó đóng góp ít vào giá trị trung bình nhưng nhiều vào phép kiểm tra. Trong trung bình có trọng số của ba giá trị của $g$, điện thoại nằm yên chiếm 6,8 phần trăm trọng số. Vì thế nó dịch giá trị trung bình một chút và hạ $u$ của giá trị trung bình một chút (@sec:cmb-weighted-mean). Giá trị lớn hơn của nó là để kiểm tra các kết quả khác. Một kết quả theo phương pháp khác có các sai số khác, nên việc nó khớp cho thấy các kết quả tốt hơn không mang sai số ẩn lớn nào. Các quả cầu silicon kém chính xác hơn cân Kibble tốt nhất, nhưng chúng làm lộ ra khoảng chênh 3 lần độ bất định chuẩn giữa hai phương pháp (@sec:cmb-planck).
:::

::: misconception mis:cmb-farthest-wrong (Kết quả xa các kết quả khác nhất là kết quả sai)
Một kết quả nằm xa là tín hiệu để đi tìm nguyên nhân, không phải một phán quyết. Kết quả xa có thể đúng, còn các kết quả kia có chung một sai số. Trong hai giá trị xa nhất của $G$, BIPM-14 cao hơn giá trị trung bình 7,75 lần $u$ của nó, còn JILA-18 thấp hơn 6,80 lần. Không ai biết giá trị nào sai, nếu có (@sec:cmb-big-g). Vì thế quy tắc thứ ba của @sec:cmb-consistency nói: chỉ bỏ một kết quả vì một nguyên nhân bạn gọi tên được mà không cần nhìn giá trị của nó. Trong bài thực hành, kết quả xa có nguyên nhân là âm thanh đến muộn, và nó được hiệu chính chứ không bị bỏ (@sec:cmb-free-fall-lab).
:::

::: misconception mis:cmb-u-always-smaller (Gộp các kết quả luôn làm độ bất định nhỏ đi)
@eq:cmb-u-wmean luôn cho một $u$ nhỏ hơn, nhưng chỉ dưới các điều kiện của nó. Đây là lời giải cho câu hỏi thứ ba của phần Dự đoán. Thêm viên bi rơi vào ba giá trị của $g$ làm $u$ theo công thức giảm từ 0,0091 xuống 0,0087 m/s². Thế nhưng bốn giá trị không nhất quán, và $u$ trung thực, mở rộng theo tỉ số Birge, là 0,0207 m/s² (@sec:cmb-consistency). Một sai số chung cũng không nhỏ đi: dù có bao nhiêu kết quả đọc với cùng một cái móc cong, chúng cũng không thể biết $g$ tốt hơn mức cái móc cho phép (@sec:cmb-correlated).
:::

::: misconception mis:cmb-touching-bars (Các thanh cộng trừ u chạm nhau, hoặc không chồng lên nhau, cho thấy sự không khớp)
Phép kiểm tra dựa trên hiệu và độ bất định riêng của hiệu. Đây là lời giải cho câu hỏi thứ hai của phần Dự đoán. Với hai kết quả độc lập có các thanh $\pm u$ chạm nhau ở hai đầu, $\lvert d \rvert = u(x_1) + u(x_2)$, và $\zeta$ tối đa là $\sqrt{2} = 1{,}41$. Chúng tương thích (@sec:cmb-two-results). Các thanh chồng lên nhau vẫn có thể không qua phép kiểm tra nếu các kết quả có chung một sai số, vì phần chung triệt tiêu trong $d$ (@fig:cmb-bars).
:::

::: figure fig:cmb-bars {fig=f2-08-bars width=0.8}
Hai cặp kết quả với các thanh $\pm u$, theo đơn vị tùy bạn chọn. (a) 10,0 với $u = 0{,}3$ và 10,7 với $u = 0{,}4$, độc lập: các thanh chạm nhau ở 10,3, và $\zeta = 1{,}4$, nên hai kết quả tương thích. (b) 10,0 với $u = 0{,}3$ và 10,4 với $u = 0{,}4$, với $r = 0{,}9$: các thanh chồng lên nhau, nhưng $u(d) = 0{,}184$, và $\zeta = 2{,}17$, nên hai kết quả không tương thích. Nếu coi là độc lập, cùng cặp đó sẽ cho $\zeta = 0{,}8$.
:::

::: misconception mis:cmb-correlated-independent (Các kết quả đọc bằng một dụng cụ có thể lấy trung bình như các kết quả độc lập)
Chúng có chung sai số của dụng cụ đó, còn trung bình có trọng số của @eq:cmb-wmean lại tính sai số ấy như thể nó bị trung bình hóa mất. Khi đó $u$ ra quá nhỏ, và giá trị trung bình cũng có thể sai (@sec:cmb-correlated). Ba chiều cao của cái cây ở Chương 6 có chung chiều cao mắt và số không của điện thoại. Nếu coi là độc lập, giá trị trung bình của chúng có $u = \qty{0.101}{m}$; tính cả các hiệp phương sai thì là 0,130 m (@exr:cmb-tree). Với con lắc ngắn và con lắc dài treo trên cùng một cái móc cong, giá trị trung bình thậm chí nằm ngoài cả hai giá trị, và điều đó là đúng.
:::
