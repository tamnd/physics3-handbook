---
title: Quan niệm sai
source: content/F5-computational-physics/05-integration/07-qdr-misconceptions.md
source_hash: "135cb84c"
translator: agent
reviewed_by: ""
---

Ba ý nghĩ sai về tích phân, mỗi ý kèm theo bằng chứng bác bỏ nó.

::: misconception mis:qdr-simpson-better (Quy tắc Simpson luôn tốt hơn quy tắc hình thang)
Quy tắc Simpson có bậc 4, còn quy tắc hình thang có bậc 2. Điều đó đúng với một hàm dưới dấu tích phân có bốn đạo hàm liên tục và không tuần hoàn. Với một hàm trơn, tuần hoàn, lấy trên trọn một chu kì, quy tắc hình thang hội tụ nhanh hơn mọi lũy thừa. Với tích phân lưỡng cực $Z$ và 8 khoảng, sai số của nó là $1{,}3 \times 10^{-6}$, còn của quy tắc Simpson là $-1{,}1 \times 10^{-2}$ (@sec:qdr-romberg). Con lắc ở @sec:qdr-singular cho thấy điều tương tự từ 16 khoảng trở đi. Với $\sqrt{x}$ trên $[0; 1]$, sai số của cả hai quy tắc giảm cùng một thừa số 2,8 mỗi lần chia đôi bước (@sec:qdr-trapezoid). Quy tắc Simpson là một phép ngoại suy, và nó chỉ có ích khi sai số có đúng dạng mà nó khử.
:::

::: misconception mis:qdr-more-points (Thêm điểm luôn có ích)
Thêm điểm có ích theo tốc độ của bậc, và tốc độ đó có thể chậm. Với con lắc ở 170°, theo góc $\theta$, 1000 trung điểm vẫn để lại sai số $-0{,}036$. Theo biến $\varphi$, 16 hình thang để lại $0{,}0025$, và 32 hình thang để lại $7 \times 10^{-6}$ (@sec:qdr-singular). Phép đổi biến làm được nhiều hơn cả việc tăng số điểm lên 60 lần. Với dữ liệu đo, số điểm hoàn toàn không ảnh hưởng tới độ lệch nền. Ghi 1000 số đọc mỗi giây thay vì 100 vẫn để nguyên độ trôi $b t^2/2$ của @eq:qdr-offset-drift. Quá một mức nào đó, tổng của rất nhiều giá trị còn tích lũy sai số làm tròn.
:::

::: misconception mis:qdr-noisy-integral (Tích phân của dữ liệu có nhiễu thì cũng nhiễu)
Một tích phân cộng các số đọc lại, và các sai số ngẫu nhiên của chúng triệt tiêu nhau một phần. Một đạo hàm chia hiệu của chúng cho một bước nhỏ (@sec:drv-noisy-data). Trong chuyển động của chiếc điện thoại, các số đọc có nhiễu bằng 1,3 phần trăm so với gia tốc do ma sát cho một vị trí có nhiễu 0,3 phần trăm (@sec:qdr-twice). Phần ngẫu nhiên của sai số vị trí chỉ tăng theo thời gian như $t^{3/2}$. Độ lệch nền không tự triệt tiêu khi lấy trung bình, và phần của nó tăng như $t^2$. Trong một giờ đứng yên, nhiễu của chiếc điện thoại làm vị trí lệch khoảng 400 m, còn độ lệch nền của nó làm vị trí lệch 106 km. Khi tích phân của dữ liệu cho kết quả sai, trước tiên hãy tìm độ lệch nền.
:::
