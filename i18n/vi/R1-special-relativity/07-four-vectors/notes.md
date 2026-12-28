---
title: Ghi chú
source: content/R1-special-relativity/07-four-vectors/notes.md
source_hash: "c1cf6a41"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Henri Poincaré đặt tên cho các phép biến đổi Lorentz vào năm 1905 [@poincare1906]. Ông chỉ ra rằng chúng tạo thành một nhóm, tức là hai phép liên tiếp cho một phép thứ ba, và rằng chúng giữ nguyên đại lượng $x^2 + y^2 + z^2 - t^2$, trong hệ đơn vị có $c = 1$. Ông cũng coi $t\sqrt{-1}$ là tọa độ thứ tư, điều này biến một phép chuyển hệ thành một phép quay trong bốn chiều. Tích vô hướng của @sec:fvc-scalar-product và nhóm Lorentz đã có sẵn trong bài báo của ông.
:::

::: note {for=history}
Hermann Minkowski nói về không gian và thời gian tại Köln vào tháng 9 năm 1908 [@minkowski1909]. Ông gọi thời gian của một đồng hồ chuyển động cùng một vật là "Eigenzeit", tức thời gian riêng, với $d\tau = \tfrac{1}{c}\sqrt{c^2\,dt^2 - dx^2 - dy^2 - dz^2}$. Ông chia độ dịch chuyển dọc theo một đường vũ trụ cho $d\tau$ và gọi kết quả là "Bewegungsvektor", vectơ chuyển động, mà các thành phần thỏa mãn $c^2\dot{t}^2 - \dot{x}^2 - \dot{y}^2 - \dot{z}^2 = c^2$. Đó chính là @eq:fvc-u-norm. Ông gọi hai vectơ là "normal", tức vuông góc với nhau, khi $c^2 t t_1 - x x_1 - y y_1 - z z_1 = 0$. Đó là tính trực giao của @sec:fvc-scalar-product. Ông nhận xét rằng bán kính tới một điểm của hypebol vuông góc theo nghĩa ấy với tiếp tuyến tại điểm đó, chính là hình ảnh của @fig:fvc-orthogonal. Đạo hàm của vectơ chuyển động, "Beschleunigungsvektor" của ông, cũng vuông góc theo nghĩa ấy với vectơ chuyển động, như @exr:fvc-acceleration chỉ ra.
:::

::: note {for=history}
Quy tắc lấy tổng theo một chỉ số lặp lại bắt nguồn từ bài báo năm 1916 của Einstein về thuyết tương đối rộng [@einstein1916]. Ông nhận xét rằng một chỉ số cần lấy tổng hầu như luôn xuất hiện hai lần trong một số hạng, nên có thể bỏ dấu tổng mà không làm mất sự rõ ràng. Theo quy tắc của ông, mọi chỉ số xuất hiện hai lần trong một số hạng đều được lấy tổng. Ngày nay các nhà vật lí gọi nó là quy ước lấy tổng Einstein.
:::

## Đi tiếp về đâu

Phần còn lại của chương này dựng động lượng bốn chiều từ vận tốc bốn chiều và khối lượng, dùng chuẩn của nó để giải các phân rã và va chạm, và đọc ra động lượng từ vết của các hạt. Chương 8 tìm động lượng và năng lượng của một vật chuyển động nhanh, còn Chương 9 giải các va chạm và phân rã bằng động lượng bốn chiều. Chương 11 biến đổi điện trường và từ trường qua một phép chuyển hệ và tìm ra hai đại lượng của trường mà mọi hệ quy chiếu đều đồng ý. Thuyết tương đối rộng, trong tập R2, giữ lại các vectơ bốn chiều và tích vô hướng, nhưng để cho mêtric thay đổi từ nơi này sang nơi khác.

## Các sách khác

Taylor và Wheeler [@taylor1992] dựng các vectơ bốn chiều từ khoảng không thời gian và dùng động lượng bốn chiều trong nhiều va chạm. Rindler [@rindler1991] xét các vectơ bốn chiều với chỉ số ngay từ đầu, và bàn về gia tốc bốn chiều cùng hypebol của vận tốc bốn chiều. French [@french1968] đi tới các vectơ bốn chiều qua năng lượng và động lượng. Morin [@morin2017] có một chương về vectơ bốn chiều với nhiều bài toán giải sẵn.
