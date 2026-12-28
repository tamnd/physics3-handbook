---
title: Lực xuyên tâm và tán xạ
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/index.md
source_hash: "d19f5f81"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:orb-opening {fig=m3-05-opening width=1}
(a) Thiết bị của Geiger và Marsden, nhìn từ trên xuống. Các hạt alpha từ nguồn đập vào một lá vàng mỏng. Một màn huỳnh quang và một kính hiển vi quay quanh lá vàng, và một người quan sát đếm các chớp sáng ở góc $\Theta$. (b) Đường đi của các hạt alpha khi qua một hạt nhân vàng, tính cho một lực đẩy $k/r^2$. Chỉ những hạt đi tới gần mới bị lệch nhiều.
:::

Năm 1909, Hans Geiger và Ernest Marsden bắn các hạt alpha vào một tấm kim loại mỏng. Phần lớn đi xuyên qua và bị lệch chưa tới một độ. Một số ít bật trở lại, khoảng một trên tám nghìn với một tấm platin [@geiger1909]. Về sau Rutherford nói rằng điều đó giống như một quả đạn pháo bắn vào tờ giấy lụa lại bật trở lại và trúng ông [@rutherford1938]. Năm 1911 ông giải thích nó bằng một hạt nhân nhỏ và nặng ở tâm mỗi nguyên tử [@rutherford1911]. Năm 1913 Geiger và Marsden kiểm tra công thức của ông bằng một lá vàng đặt trên một bàn xoay (@fig:orb-opening) [@geiger1913]. Họ đếm từng chớp sáng một trên màn huỳnh quang, qua kính hiển vi, ở các góc từ 5° đến 150°.

Lập luận của Rutherford là một lập luận về quỹ đạo. Một hạt alpha đi qua một hạt nhân chịu một lực dọc theo đường nối giữa chúng, với độ lớn chỉ phụ thuộc vào khoảng cách giữa chúng. Đó là một lực xuyên tâm, cùng loại với lực kéo của Mặt Trời lên một hành tinh, nhưng ngược dấu. Các đường đi trong @fig:orb-opening (b) là các hypebol, giống như đường đi của những sao chổi đi qua Mặt Trời một lần rồi không trở lại.

Chương này xét lực xuyên tâm bằng các phương pháp của Chương 2 và Chương 4. Hai vật trở thành một vật có khối lượng rút gọn, và các phép quay quanh tâm giữ mômen động lượng của nó. Khi đó một thế năng hiệu dụng duy nhất cho các điểm quay lui, các quỹ đạo tròn và tính bền của chúng. Phương trình hình dạng của quỹ đạo cho elip Kepler, và nó cho thấy phần lớn các lực cho những quỹ đạo không khép kín. Một lực thêm nhỏ làm elip quay chậm, và điểm cận nhật của Sao Thủy quay theo cách đó, chủ yếu do lực kéo của các hành tinh khác. Nửa sau của chương trở lại lá vàng: góc lệch, tiết diện tán xạ, các số đếm năm 1913, và cách nhìn từ phòng thí nghiệm.

Chương dùng các lực xuyên tâm của M1: bài toán hai vật (@sec:two-bodies), các điểm quay lui (@sec:turning-points), các quỹ đạo tròn (@sec:circular-orbits), phương trình Binet (@sec:binet) và điểm cận nhật của Sao Thủy (@sec:mercury). Nó cũng dùng phương trình Lagrange (@eq:lag-euler-lagrange), các tọa độ cyclic (@sec:noe-cyclic), và các định luật bảo toàn ứng với phép quay và với thời gian (@sec:noe-rotations, @sec:noe-energy).

## Mục tiêu

Sau chương này bạn có thể:

- đưa bài toán hai vật về một vật có khối lượng rút gọn trong một lực xuyên tâm;
- viết hàm Lagrange của một lực xuyên tâm trong tọa độ cực, cùng hai đại lượng bảo toàn và thế năng hiệu dụng của nó;
- thu được phương trình quỹ đạo và elip Kepler, và nói những lực nào cho quỹ đạo khép kín;
- tính góc quay của một quỹ đạo gần tròn, và tách độ dịch chuyển của điểm cận nhật Sao Thủy thành các phần của nó;
- liên hệ góc tán xạ với tham số va chạm, và tính một tiết diện tán xạ cổ điển;
- khớp các số đếm của Geiger và Marsden với tiết diện tán xạ Rutherford.

## Bạn đã sẵn sàng chưa?

Chương này dùng tọa độ cực, tọa độ cyclic, các quỹ đạo của M1 và định luật ba Kepler. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại @sec:noe-cyclic, @sec:orbit-energy, @sec:turning-points, @sec:binet hoặc @sec:kepler-problem.

::: check chk:orb-ready
1. Viết hàm Lagrange của một hạt khối lượng $m$ trong một mặt phẳng, theo tọa độ cực $r$ và $\phi$, với thế năng $U(r)$. Tọa độ nào là cyclic, và động lượng của nó là gì?
2. Một vệ tinh ở điểm gần của nó, cách tâm Trái Đất \qty{7000}{km}, và chuyển động với tốc độ \qty{8.0}{km/s}. Điểm xa của nó cách tâm \qty{9000}{km}. Tìm tốc độ của nó ở đó, và kiểm tra câu trả lời bằng năng lượng.
3. Tìm cực tiểu của $f(r) = \ell^2/(2mr^2) - \kappa/r$ với $r > 0$, trong đó $\ell$, $m$ và $\kappa$ dương.
4. Giải $u'' + u = c$, trong đó $c$ là một hằng số và dấu phẩy trên là $d/d\phi$, với $u(0) = u_0$ và $u'(0) = 0$.
5. Sao Thủy quay quanh Mặt Trời ở khoảng cách trung bình \qty{0.387}{au}. Tìm chu kì của nó theo ngày.
:::

## Dự đoán

::: figure fig:orb-predict {fig=m3-05-predict width=0.55}
Một hành tinh trên một elip quanh Mặt Trời, bên trong một vành vật chất nằm trong cùng mặt phẳng. Điểm gần của elip, điểm cận nhật, ở bên phải. Nó dịch chuyển vòng theo chiều chuyển động, ngược chiều chuyển động, hay hoàn toàn không dịch chuyển?
:::

Trước khi đọc tiếp, hãy nhìn @fig:orb-predict. Một hành tinh quay quanh Mặt Trời trên một elip, và một vành vật chất nằm quanh nó trong cùng mặt phẳng, ở xa bên ngoài quỹ đạo. Vành tròn, nên lực kéo của nó lên hành tinh hướng thẳng ra xa Mặt Trời và chỉ phụ thuộc vào khoảng cách. Điểm cận nhật của hành tinh dịch tới trước, theo chiều chuyển động, lùi lại, hay đứng yên tại chỗ? Hãy viết ra dự đoán của bạn kèm một lí do. @sec:orb-precession trả lời câu hỏi này.
