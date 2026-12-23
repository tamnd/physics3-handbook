---
title: Hạt nhân nguyên tử
source: content/Q1-modern-physics/06-nucleus/index.md
source_hash: "96c9d660"
translator: agent
reviewed_by: ""
---

::: figure fig:rth-opening {fig=q1-06-opening width=1}
Dụng cụ của Geiger và Marsden (1913), vẽ lại thành sơ đồ theo Hình 1 trong bài của họ [@geiger1913]. Nguồn R và lá kim loại F gắn trên ống T, còn ống T được giữ cố định trên giá L. Hộp B quay trên bệ A cùng với kính hiển vi M và màn S, nên màn có thể nhìn lá kim loại từ mọi góc. Các khoảng cách 2,5 cm và 1,6 cm được vẽ đúng tỉ lệ; phần còn lại thì không.
:::

Từ năm 1909 đến năm 1913, Hans Geiger và Ernest Marsden đã ngồi hàng giờ liền trong một phòng tối ở Manchester. Họ nhìn qua kính hiển vi và đếm những chớp sáng nhỏ. Mỗi chớp sáng trên màn kẽm sunfua đánh dấu chỗ một hạt alpha đập vào. Năm 1913, màn được quay quanh một lá vàng, @fig:rth-opening. Họ đếm các hạt alpha bị lá vàng làm lệch những góc từ $5°$ đến $150°$ [@geiger1913]. Phần lớn hạt đi thẳng qua. Một số ít bật ngược về phía nguồn. Về sau Ernest Rutherford kể lại khoảnh khắc ấy [@rutherford1938]. Theo ông, nó "khó tin gần như thể bạn bắn một quả đạn pháo 15 inch vào một tờ giấy lụa, rồi quả đạn bật lại trúng chính bạn".

Câu hỏi của chương này: chiếu các hạt alpha mang năng lượng vài MeV vào lá vàng dày chưa tới một micrômét, và có hạt bật trở lại. Rutherford đã học được gì từ những hạt alpha bật trở lại ấy?

Ông nhận ra rằng điện tích dương của nguyên tử và gần như toàn bộ khối lượng của nguyên tử tập trung trong một hạt nhân nhỏ nằm ở tâm. Hạt alpha đi qua gần hạt nhân chịu một lực mạnh gấp khoảng ba mươi triệu lần lực lớn nhất trong nguyên tử Thomson. Hạt đi theo một đường hypebol, giống như sao chổi khi bay gần Mặt Trời, nhưng ở đây lực đẩy hạt ra xa. Góc của hypebol quyết định tỉ lệ hạt alpha bị lệch theo từng góc. Số đếm của Geiger và Marsden tuân theo đúng tỉ lệ này, và vì thế chúng cho phép đo điện tích và kích thước của hạt nhân.

Mục 1 tính xem nguyên tử Thomson tác động lên hạt alpha ra sao (@sec:rth-thomson-atom). Mỗi nguyên tử chỉ làm hạt lệch chưa tới một phần trăm độ, và nhiều nguyên tử gộp lại cũng không thể làm hạt quay ngược lại. Mục 2 mô tả những góc lệch lớn mà Geiger và Marsden thấy năm 1909 và ý tưởng mà Rutherford đưa ra năm 1911 (@sec:rth-large-angles). Mục 3 giải bài toán quỹ đạo của hạt alpha gần hạt nhân (@sec:rth-orbits). Mục 4 chuyển từ quỹ đạo sang tiết diện tán xạ, đại lượng mà máy đếm đo được (@sec:rth-cross-section). Mục 5 kiểm tra công thức bằng các số đếm năm 1913 (@sec:rth-data). Mục 6 hỏi hạt nhân lớn cỡ nào (@sec:rth-size), và Mục 7 hỏi hạt nhân được cấu tạo từ những gì (@sec:rth-protons-neutrons). Trong thí nghiệm của Mục 8, bạn dùng các viên bi để tìm ra hình dạng bị giấu kín (@sec:rth-marble-lab), và Mục 9 điểm lại sáu quan niệm sai (@sec:rth-misconceptions).

## Mục tiêu

- Ước lượng góc lệch của hạt alpha khi đi qua nguyên tử Thomson, và chỉ ra rằng khi đó góc lệch lớn gần như không thể xảy ra.
- Giải quỹ đạo hypebol trong trường Coulomb đẩy bằng các định luật bảo toàn của cơ học, và liên hệ tham số va chạm với góc lệch.
- Định nghĩa tiết diện tán xạ và tiết diện tán xạ vi phân, rồi suy ra công thức Rutherford cùng các điều kiện áp dụng.
- Kiểm tra công thức bằng số đếm của Geiger và Marsden theo góc lệch, theo bề dày lá kim loại và theo năng lượng.
- Ước lượng kích thước hạt nhân từ khoảng cách tiến gần nhất và từ bán kính điện tích, rồi khớp hệ thức $R = r_0 A^{1/3}$.
- Mô tả hạt nhân như một hệ gồm proton và neutron, và dùng đơn vị khối lượng nguyên tử cùng năng lượng liên kết trên mỗi nucleon.

## Kiến thức cần có

Từ Chương 1, bạn cần tia alpha (@sec:cri-new-rays) và mẫu nguyên tử Thomson (@sec:cri-atoms). Từ Chương 2, bạn cần đơn vị electronvôn (@sec:fst-units). Từ phần cơ học của M1, bạn cần tham số va chạm (@sec:collisions-in-2d), hệ quy chiếu khối tâm và khối lượng rút gọn (@sec:centre-of-mass-frame). Bạn cũng cần biết hình dạng của quỹ đạo (@sec:orbit-shape). Từ E1, bạn cần điện trường của quả cầu tích điện đều (@sec:gau-symmetry). Về toán, bạn cần đạo hàm của các hàm lượng giác (math3:N1, Chương 7) và góc khối (math3:N2, Chương 11).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra lại chúng trong chương.

1. Hạt alpha đi qua khoảng 1900 nguyên tử trong lá vàng mỏng, và mỗi nguyên tử làm nó lệch chưa tới $0{,}01°$. Lá vàng có thể làm hạt lệch $90°$ không?
2. Bạn tăng gấp đôi năng lượng của các hạt alpha. Số hạt bị lệch quá $90°$ tăng lên, giữ nguyên hay giảm đi, và thay đổi bao nhiêu lần?
3. Hai hạt alpha cùng năng lượng bay ngang qua một hạt nhân vàng. Một hạt bị lệch $90°$, còn hạt kia bật thẳng trở lại. Hạt nào tiến gần hạt nhân hơn?
4. Hạt nhân vàng có đường kính khoảng $\qty{14}{fm}$. Diện tích làm hạt alpha $\qty{7.7}{MeV}$ lệch quá $90°$ nhỏ hơn hay lớn hơn diện tích của hạt nhân?
