---
title: "Bài tập"
source: content/F1-estimation-scaling-and-dimensional-analysis/05-pi-theorem/exercises.md
source_hash: "34929455"
translator: agent:f1
reviewed_by: ""
---

## Các nhóm và ma trận

::: exercise exr:bpi-spring-matrix {level=1 kind=derivation}
Một vật có khối lượng $m$ treo vào một lò xo có độ cứng $k_\text{s}$ và dao động lên xuống với biên độ $A$ và chu kì $T$. Gia tốc trọng trường $g$ cũng có trong danh sách. (a) Hãy viết ma trận thứ nguyên của $T$, $m$, $k_\text{s}$, $g$ và $A$. (b) Hãy tìm hạng của nó và số nhóm. (c) Hãy tìm một cơ sở của các nhóm, trong đó $T$ chỉ có trong một nhóm.
:::

::: exercise exr:bpi-star {level=1 kind=derivation}
Một ngôi sao có bán kính $R$ và khối lượng riêng trung bình $\rho$ phồng lên và co lại dưới lực hấp dẫn của chính nó với chu kì $T$. (a) Hãy tìm $n$, $r$ và $k$ cho danh sách $T$, $R$, $\rho$, $G$. (b) Hãy viết định luật. Chu kì có phụ thuộc vào bán kính không? (c) Hãy tìm $1/\sqrt{G\rho}$ với $\rho = \qty{1410}{kg/m^3}$, khối lượng riêng trung bình của Mặt Trời, với $G = \const{G}$.
:::

::: exercise exr:bpi-spring-stretch {level=2 kind=derivation}
Một lực $F$ kéo giãn một lò xo có độ cứng $k_\text{s}$ và độ dài tự nhiên $\ell$ thêm một độ dài $x$. (a) Hãy viết ma trận thứ nguyên của $x$, $F$, $k_\text{s}$ và $\ell$. (b) Hãy chứng tỏ rằng hạng của nó bằng 2, và tìm số nhóm. (c) Hãy tìm hai nhóm, và viết định luật Hooke, $x = F/k_\text{s}$, thành một hệ thức giữa chúng.
:::

::: exercise exr:bpi-new-quantity {level=3 kind=derivation}
Một bài toán có $n$ đại lượng và một ma trận thứ nguyên có hạng $r$. Thêm một đại lượng nữa vào danh sách. (a) Hãy chứng tỏ rằng số nhóm tăng thêm 1 nếu cột của đại lượng mới là một tổ hợp của các cột cũ. (b) Hãy chứng tỏ rằng số nhóm không đổi nếu đại lượng mới mang vào một thứ nguyên cơ bản mới mà không đại lượng nào khác có. (c) Hãy thêm nhiệt độ $\Theta$ của không khí vào danh sách của con lắc. Có bao nhiêu nhóm, và $\Theta$ có trong nhóm nào không?
:::

## Chất lưu

::: exercise exr:bpi-pipe-flow {level=2 kind=derivation}
Một chất lỏng có độ nhớt $\eta$ chảy chậm qua một ống thẳng dài có đường kính $D$ và độ dài $l$ (@fig:bpi-exr-pipe). Áp suất giảm từ $p_1$ xuống $p_2$, và $Q$ là thể tích chảy qua mỗi giây. (a) Với danh sách $Q$, $p_1 - p_2$, $l$, $D$, $\eta$, hãy tìm $k$ và hai nhóm. (b) Trong một ống dài, dòng chảy chỉ phụ thuộc vào độ giảm áp suất trên một độ dài, $(p_1 - p_2)/l$. Hãy chứng tỏ rằng $Q = C(p_1 - p_2)D^{4}/(\eta l)$. (c) Lí thuyết đầy đủ cho $C = \pi/128$. Hãy tìm $Q$ cho nước trong một ống 2,0 mm với $(p_1 - p_2)/l = \qty{1000}{Pa/m}$, và tốc độ trung bình $Q/(\pi D^{2}/4)$.
:::

::: figure fig:bpi-exr-pipe {fig=f1-05-exr-pipe width=0.8}
Một ống dài có đường kính $D$ và độ dài $l$, cho @exr:bpi-pipe-flow. Áp suất giảm từ $p_1$ xuống $p_2$, và chất lỏng có độ nhớt $\eta$ chảy với lưu lượng $Q$.
:::

::: exercise exr:bpi-stokes {level=2 kind=context}
Một viên bi thép có đường kính 2,0 mm và khối lượng riêng $\qty{7800}{kg/m^3}$ rơi trong một loại xi-rô có khối lượng riêng $\qty{1400}{kg/m^3}$ và độ nhớt $\qty{10}{Pa.s}$. Ở tốc độ cuối của nó, lực cản của @eq:bpi-stokes bằng trọng lượng trừ lực đẩy, $(\rho_\text{b} - \rho)g\pi D^{3}/6$. (a) Hãy tìm tốc độ cuối. (b) Hãy tìm $\mathrm{Re}$, và cho biết định luật Stokes có đúng không. (c) Viên bi rơi 0,10 m trong bao lâu? Làm thế nào điều này cho ta độ nhớt của một loại xi-rô?
:::

::: exercise exr:bpi-sand {level=3 kind=computation}
Một hạt cát thạch anh có đường kính 0,20 mm và khối lượng riêng $\qty{2650}{kg/m^3}$ chìm trong nước của @ex:bpi-same-re. Hãy tìm tốc độ cuối của nó. Tốc độ của nó là ẩn số, nên hãy dùng nhóm $C_\mathrm{D}\mathrm{Re}^{2}$ của @sec:bpi-choosing và đường cong của @fig:bpi-drag-curve. Hãy so sánh với tốc độ tính theo định luật Stokes.
:::

::: exercise exr:bpi-ship {level=2 kind=context}
Một con tàu có độ dài $L$ tạo ra sóng khi nó chuyển động với tốc độ $v$ (@fig:bpi-exr-ship). Một mô hình ngắn hơn 25 lần được kéo trong một bể thử với tốc độ $v_\text{m}$. Hãy lấy danh sách của công suất $P$ để đẩy thân tàu là $P$, $\rho$, $v$, $L$ và $g$, không có độ nhớt. (a) Hãy tìm hai nhóm, một trong số đó là $v^{2}/(gL)$. (b) Mô hình phải chuyển động với tốc độ nào để sóng có cùng hình dạng? Hãy cho $v_\text{m}$ với $v = \qty{10}{m/s}$. (c) Hãy tìm tỉ số của công suất của mô hình và công suất của con tàu. (d) Mô hình có thể có cùng $\mathrm{Re}$ khi cũng ở trong nước không?
:::

::: figure fig:bpi-exr-ship {fig=f1-05-exr-ship width=1}
Một con tàu có độ dài $L$ ở tốc độ $v$ và mô hình của nó, ngắn hơn 25 lần, ở tốc độ $v_\text{m}$, cho @exr:bpi-ship.
:::

## Vụ nổ

::: exercise exr:bpi-trinity-density {level=1 kind=computation}
Bãi thử ở cao hơn nhiều so với mực nước biển, nên không khí ở đó loãng hơn. (a) Hãy tìm năng lượng trung bình của @ex:bpi-trinity-energy với $\rho_0 = \qty{1.06}{kg/m^3}$ thay cho 1,2. (b) Tất cả các bán kính phải lớn quá bao nhiêu lần để cho cùng một thay đổi của năng lượng?
:::

::: exercise exr:bpi-trinity-time {level=2 kind=data}
Hãy dùng bộ dữ liệu `taylor-trinity`. (a) Hãy tìm năng lượng từ điểm ở 1,93 ms và 48,7 m, với $S = 1$ và $\rho_0 = \qty{1.2}{kg/m^3}$, theo kilôtấn. (b) Hãy dùng @eq:bpi-blast và điểm ở 25,0 ms để dự đoán bán kính ở 100 ms. (c) Hãy nêu một lí do vì sao dự đoán ở 100 ms kém chắc chắn hơn đường khớp từ 0,24 ms đến 62 ms.
:::

::: exercise exr:bpi-supernova {level=2 kind=context}
Một siêu tân tinh đưa khoảng $\qty{1e44}{J}$ vào khí loãng giữa các ngôi sao, có khối lượng riêng khoảng $\qty{1.67e-21}{kg/m^3}$, một nguyên tử hiđrô trong mỗi xentimét khối. Hãy dùng @eq:bpi-blast với $S = 1$. (a) Hãy tìm bán kính của sóng xung kích 1000 năm sau vụ nổ, theo parsec, trong đó một parsec là $\qty{3.086e16}{m}$ và một năm là $\qty{3.156e7}{s}$. (b) Bán kính tăng lên bao nhiêu lần từ 1000 năm đến 10 000 năm? (c) Trong những năm đầu, khí do ngôi sao bắn ra có khối lượng lớn hơn khí mà sóng xung kích đã quét được. Khi đó điều kiện nào của @eq:bpi-blast không còn đúng?
:::

## Tháo nước

::: exercise exr:bpi-tin-data {level=2 kind=data}
Một hộp thiếc có đường kính 100 mm có một lỗ 5 mm ở đáy. Người ta đổ nước vào đến độ cao $H$, và đo thời gian $t$ để nó cạn (@fig:bpi-exr-tin). Đây là các số đọc mô phỏng. Với $H = 0.04$; 0,08; 0,12; 0,16 và 0,20 m, các thời gian là 57,6; 83,1; 100,2; 117,4 và 129,8 s. (a) Hãy dùng @eq:bpi-drain với $h_1 = H$ và $h_2 = 0$. Bạn chờ đợi số mũ nào của $H$ khi $d$ và $D$ không đổi? (b) Hãy tìm độ dốc từ điểm đầu và điểm cuối. (c) Đường khớp cho độ dốc $0.505 \pm 0.007$. Hãy so sánh nó với (a). (d) Hãy tìm $t\sqrt{g/H}$ cho mỗi điểm. Kết quả cho thấy điều gì?
:::

::: figure fig:bpi-exr-tin {fig=f1-05-exr-tin width=0.8}
Thời gian để một hộp thiếc cạn từ năm độ cao, trên các trục log-log, với đường của một phép khớp, cho @exr:bpi-tin-data. Đây là các số đọc mô phỏng.
:::
