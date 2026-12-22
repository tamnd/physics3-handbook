---
title: Ánh sáng giải phóng electron
source: content/Q1-modern-physics/01-problems-of-1900/05-cri-light-electrons.md
source_hash: "64483dd6"
translator: agent
reviewed_by: ""
---

Chiếu ánh sáng tử ngoại vào một tấm kẽm sạch mang điện tích âm, và tấm kẽm mất điện tích trong vài giây. Chiếu ánh sáng đỏ mạnh vào nó, với công suất lớn hơn một nghìn lần, và không có gì xảy ra. Ánh sáng lấy electron ra khỏi kim loại, và cách nó làm việc đó mâu thuẫn với lí thuyết sóng của ánh sáng ở ba điểm. Chương 4 nghiên cứu hiện tượng này một cách chi tiết và đo nó bằng một đèn LED. Mục này trình bày các sự kiện đã biết đến năm 1902 và các dự đoán của lí thuyết sóng.

## Hertz, Hallwachs và Lenard

Năm 1887, trong các thí nghiệm cho thấy sóng điện từ, Heinrich Hertz nhận thấy tia lửa điện nhảy qua một khe dễ hơn khi ánh sáng tử ngoại từ một tia lửa khác chiếu vào khe [@hertz1887]. Một năm sau, Wilhelm Hallwachs cho thấy ánh sáng tử ngoại làm mất điện tích của một tấm kẽm mang điện tích âm nhưng không làm mất điện tích của một tấm mang điện tích dương [@hallwachs1888]. Ánh sáng lấy điện tích âm ra khỏi kim loại. Đến năm 1900, Thomson và Philipp Lenard đã đo tỉ số điện tích trên khối lượng của các hạt tải điện này trong điện trường và từ trường, và tìm được tỉ số của electron (@sec:cri-new-rays).

Năm 1902, Lenard đo năng lượng của các electron này [@lenard1902]. @fig:cri-lenard cho thấy ý tưởng của thiết bị của ông. Ánh sáng từ một hồ quang cacbon đi qua một cửa sổ thạch anh, cửa sổ này cho ánh sáng tử ngoại đi qua, và chiếu vào một tấm kim loại trong chân không. Các electron rời tấm kim loại bay tới một cực thu. Một hiệu điện thế $V$ giữa tấm kim loại và cực thu làm chúng chậm lại. Khi $V$ đủ lớn, ngay cả các electron nhanh nhất cũng quay lại, và dòng điện ngừng. Hiệu điện thế đó cho động năng lớn nhất của các electron, $K_\mathrm{max} = eV$.

::: figure fig:cri-lenard {fig=q1-01-lenard width=0.8}
Ý tưởng của thiết bị của Lenard năm 1902, một hình phác, không phải hình vẽ của ông. Ánh sáng tử ngoại giải phóng electron khỏi tấm kim loại. Một hiệu điện thế $V$ làm cực thu âm sẽ làm các electron chậm lại; dòng điện ngừng khi $eV$ bằng động năng lớn nhất của các electron.
:::

Lenard thay đổi độ sáng của ánh sáng trong một khoảng rộng. Ông tìm được ba kết quả.

1. Dòng điện, tức số electron trong mỗi giây, tỉ lệ với công suất của ánh sáng.
2. Động năng lớn nhất của các electron không phụ thuộc vào công suất của ánh sáng. Lenard ngờ rằng nó phụ thuộc vào màu của ánh sáng; Chương 4 cho thấy nó tăng theo tần số.
3. Các năng lượng cỡ vài electronvôn, cỡ năng lượng liên kết một electron trong kim loại.

@fig:cri-iv-sketch cho thấy các kết quả này dưới dạng một hình phác của dòng điện theo hiệu điện thế.

::: figure fig:cri-iv-sketch {fig=q1-01-iv-sketch width=0.8}
Các kết quả của một thí nghiệm giống thí nghiệm của Lenard dưới dạng một hình phác, không phải số liệu của ông. Ánh sáng mạnh và ánh sáng yếu cùng một màu dừng ở cùng một hiệu điện thế; chỉ có dòng điện khác nhau. Ánh sáng có bước sóng ngắn hơn cần một hiệu điện thế lớn hơn để làm các electron dừng lại. Chương 4 đo các đường cong này.
:::

## Lí thuyết sóng dự đoán gì

Trong lí thuyết sóng, ánh sáng là một trường trải năng lượng của nó trên toàn bộ mặt sóng. Điện trường của sóng làm rung các electron trong kim loại, và một electron rời đi khi nó đã nhận đủ năng lượng từ trường. Bức tranh này đưa ra ba dự đoán.

1. Ánh sáng mạnh hơn có trường mạnh hơn, nên nó làm rung các electron mạnh hơn và cho chúng nhiều năng lượng hơn. Năng lượng lớn nhất phải tăng theo công suất của ánh sáng.
2. Mọi ánh sáng, với mọi màu, đều có thể làm rung một electron cho đến khi nó thoát ra nếu ánh sáng đủ mạnh hoặc chiếu đủ lâu.
3. Trong ánh sáng yếu, một electron cần thời gian để thu đủ năng lượng, nên dòng điện phải bắt đầu một khoảng thời gian sau khi bật ánh sáng.

Cả ba dự đoán đều mâu thuẫn với các phép đo. Năng lượng lớn nhất không phụ thuộc vào công suất (Lenard). Ánh sáng đỏ mạnh không giải phóng electron nào khỏi kẽm, dù nó chiếu lâu đến đâu. Và dòng điện bắt đầu mà không có độ trễ nào mà người ta có thể đo được. Mâu thuẫn thứ ba là rõ rệt nhất, và một phép ước lượng cho thấy độ lớn của nó.

::: estimate est:cri-delay (Một electron sẽ phải chờ bao lâu?)
Giả sử một electron trong kim loại thu năng lượng của ánh sáng chiếu vào diện tích của một nguyên tử, khoảng $\qty{1e-20}{m^2}$. Để rời đi, nó cần khoảng $\qty{2}{eV} = \qty{3.2e-19}{J}$. Nó phải chờ bao lâu trong ánh sáng $\qty{1}{W/m^2}$, cỡ công suất trên một đơn vị diện tích của ánh sáng trong một căn phòng có đèn?

Công suất chiếu vào nguyên tử là $\qty{1}{W/m^2} \times \qty{1e-20}{m^2} = \qty{1e-20}{W}$, nên thời gian là

$$
t = \frac{\qty{3.2e-19}{J}}{\qty{1e-20}{W}} = \qty{32}{s}.
$$

Trong ánh sáng yếu hơn một nghìn lần, thời gian là $\qty{3.2e4}{s}$, khoảng 9 giờ.
:::

Năm 1928, Ernest Lawrence và Jesse Beams bật và tắt ánh sáng trong vài nanô giây và thấy các electron rời đi chưa đến $\qty{3e-9}{s}$ sau khi ánh sáng tới kim loại [@lawrence1928]. Với ánh sáng yếu, dòng điện nhỏ, nhưng nó bắt đầu ngay lập tức. Năng lượng của ánh sáng không đến dưới dạng trải đều trên mặt sóng; một electron nhận cả một phần năng lượng một lần. Chương 4 cho thấy phần đó có năng lượng $h\nu$ và gọi hiện tượng này là hiện tượng quang điện.

::: check chk:cri-light-electrons
1. Hiệu điện thế mà tại đó dòng điện ngừng đo đại lượng gì?
2. Lí thuyết sóng dự đoán gì cho dòng điện và cho năng lượng lớn nhất của các electron khi công suất của ánh sáng tăng gấp đôi? Lenard đã tìm thấy gì?
3. Trong phép ước lượng của @est:cri-delay, electron sẽ phải chờ bao lâu trong ánh sáng $\qty{0.1}{W/m^2}$?
:::
