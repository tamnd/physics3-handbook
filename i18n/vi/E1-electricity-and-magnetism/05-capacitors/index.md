---
title: Vật dẫn, tụ điện và điện môi
source: content/E1-electricity-and-magnetism/05-capacitors/index.md
source_hash: "4c00844b"
translator: agent:e1ch02
reviewed_by: ""
---

::: figure fig:cap-opening {fig=e1-05-opening width=1}
Bên trái: mạch đèn flash của một máy ảnh. Một mạch điện nâng 1,5 V của một pin lên và nạp cho một tụ điện đến khoảng 330 V. Sau đó một công tắc cho tụ điện phóng hết điện qua bóng đèn flash trong khoảng một mili giây. Bên phải: một tụ điện mà bạn có thể làm ở nhà, gồm hai tấm giấy nhôm nhà bếp với các tờ giấy kẹp giữa, được một quyển sách ép phẳng. Bài thí nghiệm của chương này đo $\varepsilon_0$ bằng tụ điện đó.
:::

Một máy ảnh dùng một lần chạy bằng một pin AA 1,5 V, nhưng bóng đèn flash của nó cần vài trăm vôn và một công suất cỡ kilôoát. Trong vài giây trước mỗi lần chụp, một mạch nhỏ nạp cho một tụ điện đến khoảng 330 V. Khi bạn bấm nút, tụ điện phóng hết điện qua bóng đèn trong khoảng một mili giây. Pin không thể cho công suất đó, nhưng nó có thể nạp đầy tụ điện một cách chậm rãi, và tụ điện trả lại năng lượng trong một lần.

Một tụ điện gồm hai vật dẫn đặt gần nhau, với một chất cách điện ở giữa. Chương này bắt đầu với các vật dẫn: điện tích trên một vật dẫn đi về đâu, vì sao điện trường mạnh nhất ở một mũi nhọn, và một điện tích ở gần một tấm kim loại kéo tấm đó như thế nào. Sau đó chương đặt hai vật dẫn cạnh nhau và hỏi chúng giữ được bao nhiêu điện tích cho mỗi vôn, và năng lượng nằm ở đâu. Phần cuối đặt một chất cách điện vào giữa hai vật dẫn. Các phân tử của chất đó quay hoặc giãn ra trong điện trường, và tụ điện giữ được nhiều điện tích hơn ở cùng một hiệu điện thế. Vậy câu hỏi của chương là: vì sao một tụ điện tích trữ năng lượng, và vì sao một tấm nhựa đặt giữa hai bản của nó lại cho nó tích trữ được nhiều hơn?

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu các điều kiện tại bề mặt của một vật dẫn, và dùng phương pháp ảnh điện cho một điện tích ở gần một mặt phẳng dẫn điện;
- tính điện dung của các bản phẳng, các quả cầu và các hình trụ đồng trục, và ghép các tụ điện nối tiếp và song song;
- tính năng lượng của một tụ điện từ điện tích của nó và từ điện trường của nó, và chứng tỏ rằng hai kết quả bằng nhau;
- giải thích sự phân cực ở thang phân tử, định nghĩa $\mathbf{P}$, $\mathbf{D}$ và $\kappa$, và tính điện trường trong một chất điện môi;
- đo $\varepsilon_0$ với sai số khoảng 5 % bằng giấy nhôm nhà bếp và một đồng hồ vạn năng.

## Bạn đã sẵn sàng chưa?

::: check chk:cap-ready
1. Hai bản phẳng song song rộng mang \qty{+2.0}{µC/m^2} và \qty{-2.0}{µC/m^2}. Điện trường giữa hai bản bằng bao nhiêu? Chương 2 suy ra điện trường này.
2. Điện trường giữa hai bản cách nhau \qty{2.0}{mm} là điện trường đều và có độ lớn \qty{5.0e3}{V/m}. Hiệu điện thế giữa hai bản bằng bao nhiêu? Chương 4 cho $\Delta V = Ed$.
3. Tìm $\int_0^Q (q/C)\,\mathrm{d}q$ với $C$ không đổi.
4. Một phân tử nước có mômen lưỡng cực điện \qty{6.2e-30}{C m}. Mômen lực lớn nhất tác dụng lên nó trong một điện trường \qty{2.0e5}{N/C} bằng bao nhiêu? Chương 2 cho mômen lực này.
:::

Đáp số có trong phần lời giải ở cuối chương.

## Dự đoán

::: figure fig:cap-predict {fig=e1-05-predict width=0.8}
Hai bản kim loại nối với một nguồn điện, với một tấm nhựa lấp đầy một nửa khe hở.
:::

@fig:cap-predict cho thấy hai bản kim loại nối với một nguồn điện. Bạn đẩy một tấm nhựa vào khe hở giữa hai bản. Hãy ghi lại câu trả lời của bạn trước khi đọc tiếp. Điện tích trên các bản tăng lên, giảm xuống hay giữ nguyên? Điện trường giữa hai bản có thay đổi không? Bây giờ hãy ngắt nguồn điện trước rồi đẩy tấm nhựa vào lần nữa: hiệu điện thế thay đổi thế nào? @sec:cap-dielectrics trả lời các câu hỏi này trong @ex:cap-predict.
