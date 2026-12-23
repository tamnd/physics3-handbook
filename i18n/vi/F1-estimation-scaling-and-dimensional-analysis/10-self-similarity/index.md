---
title: Nghiệm tự đồng dạng
source: content/F1-estimation-scaling-and-dimensional-analysis/10-self-similarity/index.md
source_hash: "bf592071"
translator: agent:f1
reviewed_by: ""
---

::: figure fig:ssm-opening {fig=f1-10-opening width=1}
Một đám mây mực trong nước đứng yên tại ba thời điểm, và quả cầu lửa của vụ thử Trinity trong ba khung hình của bảng của Taylor. Hàng trên vẽ mỗi hình theo cùng một thang đo, với một vạch cho chiều dài. Ở hàng dưới, mỗi hình được phóng về cùng một bề rộng. Khi đó ba đám mây giống nhau, và ba quả cầu lửa cũng vậy.
:::

Hãy nhỏ một giọt mực vào một cốc nước đứng yên và quan sát nó trong một phần tư giờ. Mực lan thành một đám mây mềm và lớn dần một cách chậm rãi. @fig:ssm-opening vẽ nó sau một phút, bốn phút và mười sáu phút. Đám mây rộng ra, nhưng hình dạng của nó không thay đổi. Hãy phóng mỗi hình về cùng một bề rộng, và ba hình là như nhau.

Quả cầu lửa của vụ nổ nguyên tử đầu tiên cũng như vậy, trong vài phần nghìn giây. Mặt sóng của nó chạy ra trong không khí, và mỗi khung hình của cuộn phim trông giống khung hình trước, chỉ lớn hơn. Một hình dạng giữ nguyên khi lớn lên được gọi là tự đồng dạng. Cả hai sự lớn lên đều theo một lũy thừa của thời gian. Đám mây mực lớn theo $t^{1/2}$ và quả cầu lửa theo $t^{2/5}$. Các số mũ này từ đâu mà có?

Chúng đến từ một bài toán không có kích thước riêng. Một cốc nước rộng hơn nhiều so với đám mây không cho một chiều dài nào để so sánh, và nước đứng yên không cho một thời gian nào. Khi đó các thứ nguyên của bài toán quyết định đám mây lớn lên thế nào, và hình dạng của nó phải giữ nguyên. Chương này tìm những nghiệm như vậy. Bạn bắt đầu với biến đồng dạng, một nhóm của vị trí và thời gian chứa toàn bộ sự thay đổi. Với nó, bạn tìm nghiệm Gauss của phương trình khuếch tán và độ lan theo căn bậc hai của thời gian. Sau đó bạn tìm dòng chảy phía sau mặt sóng của một vụ nổ. Nó cho hằng số mà Chương 5 không tìm được, và cùng với hằng số đó là năng lượng của vụ thử Trinity từ các bức ảnh của Taylor. Nước leo lên một ống hay một tờ giấy ăn lại tuân theo căn bậc hai của thời gian. Một giọt dầu loang ra theo căn bậc mười. Cuối cùng bạn tìm nơi mỗi nghiệm này kết thúc, và bạn đo sự dâng lên trong một tờ giấy ăn ở nhà.

Chương này dùng định lí pi của Chương 5 và phép khớp một luật lũy thừa của Chương 9. Chương 5 đã tìm ra định luật của sóng nổ chỉ từ các nhóm, với một hằng số được đặt bằng 1. Chương này tìm hằng số đó. Math 3.0 trình bày đạo hàm riêng ở math3:N2, và hàm Gauss cùng tích phân của nó ở math3:N1. Nó đổi biến của một phương trình vi phân ở math3:N4.

## Mục tiêu

Sau chương này, bạn có thể:

- nói khi nào một bài toán không có thang chiều dài hay thang thời gian riêng, và tìm biến đồng dạng của nó, chẳng hạn $x/\sqrt{Dt}$;
- dùng nghiệm Gauss của phương trình khuếch tán, và độ lan theo căn bậc hai của thời gian;
- tìm định luật của sóng nổ, $R = \xi_0 (E t^{2}/\rho_0)^{1/5}$, khớp nó với dữ liệu Trinity, và tìm năng lượng với hằng số của dòng chảy;
- dùng sự dâng lên của một chất lỏng trong một dải giấy, $h \propto \sqrt{t}$, và đo số mũ của nó;
- nói khi nào một nghiệm tự đồng dạng dừng lại, và một số mũ mà phân tích thứ nguyên không cho được có ý nghĩa gì.

## Bạn đã sẵn sàng chưa?

Chương này dùng đạo hàm riêng và các nhóm của định lí pi. Hãy thử các câu hỏi. Nếu sai câu nào, hãy đọc lại @sec:bpi-trinity, và phần về đạo hàm riêng trong math3:N2.

::: check chk:ssm-ready
1. Trong phương trình $\partial u/\partial t = D\,\partial^{2} u/\partial x^{2}$, $x$ là một chiều dài và $t$ là một thời gian. Hãy tìm đơn vị của $D$.
2. $u = x^{2} t$. Hãy tìm $\partial u/\partial t$ và $\partial^{2} u/\partial x^{2}$.
3. Bán kính của một mặt sóng tăng theo $t^{2/5}$. Nó tăng theo thừa số nào khi thời gian tăng theo thừa số 32?
:::

## Dự đoán

Một đám mây mực rộng 2 mm sau một phút kể từ khi giọt mực rơi vào. Hãy đoán bề rộng của nó sau một giờ: khoảng 120 mm, khoảng 15 mm hay khoảng 4 mm? @sec:ssm-diffusion cho đáp án.
