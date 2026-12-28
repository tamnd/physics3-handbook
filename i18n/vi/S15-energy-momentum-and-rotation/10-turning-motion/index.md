---
title: Chuyển động quay
source: content/S15-energy-momentum-and-rotation/10-turning-motion/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: figure fig:rot-opening {fig=s15-10-opening width=0.9}
Ba vật quay quanh một trục: máy khoan, lồng máy giặt và bánh xe đạp. Mỗi nhãn ghi số vòng quay điển hình trong một phút.
:::

Máy khoan, lồng máy giặt và bánh xe đạp đều quay quanh một trục, @fig:rot-opening. Ở số nhanh, máy khoan quay khoảng 1500 vòng mỗi phút. Khi vắt nước khỏi quần áo, lồng máy giặt quay khoảng 1200 vòng mỗi phút. Khi xe đạp chạy \qty{25}{km/h}, bánh xe chỉ quay khoảng 200 vòng mỗi phút. Tuy vậy, số vòng quay chưa cho biết mỗi điểm của vật chuyển động nhanh đến đâu. Lồng giặt rộng hơn mũi khoan rất nhiều, nên một điểm trên thành lồng đi quãng đường dài hơn trong mỗi vòng. Mép của một cái đĩa đang quay chuyển động nhanh đến đâu?

Ở Chương 9, mômen lực là nguyên nhân làm vật quay. Chương này mô tả chính chuyển động quay, còn Chương 11 nối chuyển động quay với nguyên nhân của nó. @sec:rot-angle đo góc mà vật quay được, bằng một đơn vị mới là radian. @sec:rot-angular-velocity tìm xem góc này tăng nhanh đến đâu, và mỗi điểm của vật chuyển động nhanh đến đâu. @sec:rot-angular-acceleration mô tả chuyển động quay nhanh dần hoặc chậm dần, bằng các phương trình giống như của chuyển động thẳng.

::: note {for=teachers}
Mục tiêu: mọi điểm của vật rắn quay được cùng một góc trong cùng một thời gian, nhưng điểm ở xa trục quay chuyển động nhanh hơn. Các đại lượng góc thuộc về cả vật, còn các đại lượng dài như độ dài cung và tốc độ thuộc về từng điểm. Nhiều học sinh nghĩ rằng mọi điểm của bánh xe đang quay có chung một tốc độ. Cách giúp: cho hai học sinh đi vòng tròn cạnh nhau, một em ở trong và một em ở ngoài, luôn thẳng hàng với tâm. Hỏi em nào đi nhanh hơn, và em nào quay nhanh hơn. Cho học sinh tự đổi số vòng và số độ sang radian bằng tay với $\pi$, trước khi dùng máy tính. Tiến hành phần Dự đoán dưới đây như một thí nghiệm biểu diễn tương tác [@sokoloff1997].
:::

## Mục tiêu

Sau chương này bạn có thể:

- đo góc bằng radian, và đổi số vòng và số độ sang radian;
- tìm vận tốc góc của vật đang quay, theo rad/s và theo vòng/phút;
- dùng $s = r\theta$, $v = \omega r$ và $a_t = \alpha r$;
- dùng các phương trình của chuyển động quay có gia tốc góc không đổi, đặt cạnh các phương trình của chuyển động thẳng.

## Bạn đã sẵn sàng chưa?

Mỗi câu hỏi dưới đây nêu chỗ bạn đã gặp ý của câu đó.

::: check chk:rot-ready
1. Tìm chu vi $2\pi r$ của đường tròn bán kính \qty{0.30}{m}, tức quãng đường đi hết một vòng tròn. (công thức hình học)
2. Một người đi xe đạp được \qty{1.2}{km} trong \qty{4.0}{min}. Tìm tốc độ trung bình theo m/s. (@sec:vel-average)
3. Ô tô đang chạy với vận tốc \qty{12}{m/s} thì hãm phanh với gia tốc \qty{-3.0}{m/s^2}. Tìm thời gian để xe dừng lại. (@sec:acc-equations)
4. Tìm $\cos\qty{60}{°}$, và cho biết máy tính phải đặt ở chế độ nào. (@sec:fan-sine-cosine)
5. Gọi tên đại lượng đo tác dụng làm quay của lực, và cho biết đơn vị của đại lượng đó. (@sec:trq-turning-effect)
:::

## Dự đoán

Một chiếc xe đạp được dựng ngược, và bạn quay bánh xe đều đặn, @fig:rot-predict. Điểm A nằm trên một nan hoa gần trục bánh (moay ơ), còn điểm B nằm trên vành. Mọi điểm của bánh xe có chuyển động với cùng một tốc độ không? Hãy viết câu trả lời cùng lí do. Bạn sẽ tìm thấy đáp án ở @sec:rot-angular-velocity.

::: figure fig:rot-predict {fig=s15-10-predict width=0.45}
Bánh xe đạp quay đều, với điểm A gần moay ơ và điểm B trên vành. Hãy dự đoán điểm nào chuyển động nhanh hơn, hay hai điểm chuyển động với cùng tốc độ.
:::
