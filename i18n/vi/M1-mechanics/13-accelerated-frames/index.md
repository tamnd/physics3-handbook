---
title: Hệ quy chiếu có gia tốc
source: content/M1-mechanics/13-accelerated-frames/index.md
source_hash: "3152198e"
translator: agent:m1ch13
reviewed_by: ""
---

::: figure fig:opening-bus-pendulum {fig=m1-13-opening-bus-pendulum width=1.0}
Một quai treo rủ xuống từ trần một xe buýt. (a) Xe buýt chuyển động sang phải với vận tốc $\mathbf{v}$ và hãm phanh với gia tốc $\mathbf{A}$, hướng về phía sau. Quai treo nghiêng về phía trước một góc $\theta$. (b) Góc của quai treo theo thời gian, từ một mô hình của quai treo dài 0,30 m. Xe buýt hãm với gia tốc 3,0 m/s² từ $t = 0{,}5\ \mathrm{s}$ đến $t = 3{,}5\ \mathrm{s}$, và xe cần \qty{0.3}{s} để bắt đầu hãm và để thôi hãm. Dải tô màu phủ khoảng thời gian này, từ \qty{0.5}{s} đến \qty{3.8}{s}. Quai treo dao động quanh đường nét đứt ở góc $\arctan(A/g) = 17{,}0^\circ$, và không khí cùng trục treo làm tắt dần dao động một cách chậm rãi. Khi xe buýt dừng, quai treo dao động trở lại quanh phương thẳng đứng. Đồ thị này là một mô hình, không phải một phép đo.
:::

Bạn đứng trên xe buýt và nắm một quai treo rủ xuống từ trần xe. Khi xe hãm phanh, quai treo lắc về phía trước, về phía người lái, và bạn cũng ngả về phía trước. @fig:opening-bus-pendulum cho thấy góc của quai treo trong một mô hình của lần dừng xe như vậy. Chừng nào xe còn hãm, quai treo còn dao động quanh một góc nghiêng 17 độ. Khi xe dừng, góc nghiêng mất đi.

Hãy nhìn quai treo từ chỗ ngồi của bạn. Trong xe, nó treo yên ở góc 17 độ, như thể có một lực đẩy nó về phía trước. Nhưng không có gì chạm vào quai treo ngoài trục treo và không khí, và không vật nào kéo nó về phía trước. Bây giờ hãy nhìn chính quai treo ấy từ mặt đường. Không còn gì khó hiểu nữa: quai treo chậm lại cùng với xe, và phải có một lực hướng về phía sau để làm nó chậm lại. Lực căng của quai treo nghiêng tạo ra lực đó.

Vậy hai cách nhìn không thống nhất với nhau về các lực. Các định luật Newton đúng trong một hệ quy chiếu quán tính (Chương 3), và xe buýt đang hãm không phải là một hệ quy chiếu quán tính. Chương này chỉ ra cách dùng định luật 2 Newton trong một hệ quy chiếu có gia tốc hay quay: bạn thêm vào các lực mà không vật nào tác dụng, các lực quán tính. Các lực này tỉ lệ với khối lượng của vật, như trọng lực. Điều đó dẫn đến nguyên lí tương đương và thuyết tương đối rộng. Phần của trọng lực mà nguyên lí tương đương không khử được sinh ra thủy triều. Trong một hệ quy chiếu quay, các lực quán tính là lực quán tính li tâm và lực Coriolis. Lực Coriolis đẩy một hòn đá đang rơi về phía đông, làm gió xoáy quanh một vùng áp thấp, và làm quay mặt phẳng dao động của một con lắc ở Paris. Cuối chương, ta nói cơ học Newton sai ở đâu, và sai bao nhiêu.

## Mục tiêu

Sau chương này, bạn có thể:

- viết định luật 2 Newton trong một hệ quy chiếu chuyển động có gia tốc theo một đường thẳng, và tìm góc nghiêng của một con lắc trong một xe buýt đang hãm, 17,0 độ khi gia tốc là 3,0 m/s²;
- nói một gia tốc kế đo gì, và vì sao một điện thoại đang rơi tự do chỉ số không;
- phát biểu nguyên lí tương đương, và đọc kết quả các phép kiểm tra nó, từ Newton đến MICROSCOPE, phép đo cho thấy titan và bạch kim rơi tự do như nhau đến vài phần $10^{15}$;
- tính gia tốc thủy triều của Mặt Trăng và của Mặt Trời tại Trái Đất, với tỉ số 2,2, và tìm triều cường và triều kém trong số liệu của một trạm đo thủy triều;
- suy ra gia tốc trong một hệ quy chiếu quay, với các số hạng li tâm, Coriolis và Euler, và áp dụng nó cho một bàn xoay và cho Trái Đất;
- tính độ lệch của một hòn đá đang rơi và tốc độ quay của một con lắc Foucault ở mọi vĩ độ, và nói cơ học Newton sai ở đâu và sai bao nhiêu.

## Bạn đã sẵn sàng chưa?

1. Một đoàn tàu chạy với tốc độ 20 m/s trên một đường ray thẳng. Một hành khách đi về phía đầu tàu với tốc độ 1,5 m/s so với tàu. Vận tốc của hành khách so với mặt đất là bao nhiêu? Quy tắc cộng vận tốc trong hai hệ quy chiếu ở Chương 2.
2. Một vectơ có độ dài không đổi 0,50 m quay trong một mặt phẳng với tốc độ góc 2,0 rad/s. Đầu mút của nó chuyển động nhanh bao nhiêu, và theo hướng nào? Đạo hàm của một vectơ quay ở Chương 2.
3. Tìm $\mathbf{a} \times \mathbf{b}$ với $\mathbf{a} = (1, 0, 0)$ và $\mathbf{b} = (0, 2, 0)$. Đọc math3:A1, Chương 1, về tích có hướng.
4. Mặt Trăng có tham số khối lượng $GM = 4{,}90 \times 10^{12}\ \mathrm{m^3/s^2}$ và cách Trái Đất $3{,}844 \times 10^8\ \mathrm{m}$. Tìm gia tốc mà Mặt Trăng truyền cho tâm Trái Đất. Định luật vạn vật hấp dẫn ở Chương 11.

Các đáp án là 21,5 m/s, hướng về phía đầu tàu; 1,0 m/s, vuông góc với vectơ; $(0, 0, 2)$; $3{,}32 \times 10^{-5}\ \mathrm{m/s^2}$, hướng về Mặt Trăng.

## Dự đoán

::: figure fig:predict-tower-drop {fig=m1-13-predict-tower-drop width=0.55}
Một hòn đá được thả không vận tốc đầu từ đỉnh một tháp cao 100 m ở xích đạo. Nó rơi xuống phía tây của điểm ngay bên dưới, đúng điểm đó, hay phía đông của nó?
:::

Hãy nhìn @fig:predict-tower-drop. Bạn thả một hòn đá không vận tốc đầu từ đỉnh một tháp cao 100 m ở xích đạo. Không có gió. Hòn đá rơi đúng ngay dưới điểm thả, lệch một chút về phía đông, hay lệch một chút về phía tây? Hãy viết câu trả lời của bạn và một lí do trước khi đọc tiếp. Mục 13.6 cho câu trả lời và độ lớn của độ lệch.
