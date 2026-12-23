---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/notes.md
source_hash: "d678a7fc"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Newton cộng hai lực theo quy tắc hình bình hành trong cuốn *Principia* năm 1687. Nhưng suốt hai thế kỉ sau, các nhà vật lí vẫn viết mỗi vectơ thành ba phương trình riêng, mỗi trục một phương trình. Mặt phẳng phức ra đời trước. Năm 1797, Caspar Wessel, một nhà trắc địa người Na Uy, trình bày một bài báo trước Viện Hàn lâm Đan Mạch, in năm 1799. Trong bài, ông cộng các đoạn thẳng có hướng theo quy tắc nối đuôi, và nhân chúng bằng cách cộng các góc [@wessel1799]. Ít người đọc bài báo đó. Argand năm 1806 và Gauss năm 1831 lại tìm ra chính cách biểu diễn ấy. Euler đã viết $e^{i\varphi} = \cos\varphi + i\sin\varphi$ từ năm 1748 [@euler1748]. Năm 1843 Hamilton đi tìm những số có thể làm trong không gian việc mà số phức làm được trong mặt phẳng, và ông tìm ra các quaternion, có bốn phần. Tích của hai quaternion không có phần thực có một phần thực, bằng trừ tích vô hướng, và một phần vectơ, là tích có hướng. Trong những năm 1880, Gibbs ở Yale và Heaviside ở Anh tách hai tích này ra và bỏ phần còn lại của các quaternion. Cuốn sách về các bài giảng của Gibbs, do học trò ông là Wilson biên soạn năm 1901, đưa ra cách kí hiệu dùng trong chương này, với dấu chấm và dấu nhân chéo [@wilson1901]. Crowe kể toàn bộ câu chuyện [@crowe1967]. Steinmetz đưa biên độ phức vào việc thiết kế các mạch điện xoay chiều năm 1893 [@steinmetz1894], và các kĩ sư dùng cách này từ đó đến nay.
:::

## Đi tiếp về đâu

Mọi chương của cuốn sách này đều dùng vectơ. Chương 2 lập các chuỗi của $e^x$, $\cos x$ và $\sin x$, và từ đó có một cách thứ hai để đến công thức Euler. Chương 5 biến một ngọn đồi thành một trường và định nghĩa gradient, một vectơ gồm ba đạo hàm. Chương 6 đưa vào divergence, tích vô hướng với toán tử $\nabla$, và rôta, tích có hướng với toán tử đó. Các Chương 7 và 8 dùng tích vô hướng cho thông lượng qua một mặt và công dọc theo một đường, và Chương 9 viết các vectơ theo các trục của tọa độ cực và tọa độ cầu. Chương 10 xếp các vectơ thành các cột của một ma trận, và định thức của ba cột là tích hỗn tạp của @sec:vec-three-dimensions. Các Chương 13 và 14 dùng biểu diễn phức cho cộng hưởng và cho tổng của nhiều dao động. Ngoài cuốn sách này, M2 dùng mũi tên quay cho các dao động tử tắt dần và cưỡng bức và cho sóng, và E1 dùng tích có hướng cho lực từ và biên độ phức cho mạch điện.

## Phép quay trong không gian

@sec:vec-complex quay các vectơ trong mặt phẳng bằng phép nhân với $e^{i\varphi}$. Trong không gian, một phép quay cần một trục cũng như một góc, và các phép quay quanh các trục khác nhau không giao hoán, nên một số phức không làm được việc đó. Một công cụ là ma trận ba hàng ba cột, như trong Chương 10. Một công cụ khác là quaternion của Hamilton: phép quay một góc $\varphi$ quanh vectơ đơn vị $\hat{\mathbf{n}}$ là tích $q\mathbf{v}\bar{q}$, với $q = \cos(\varphi/2) + \sin(\varphi/2)\,\hat{\mathbf{n}}$. Các chương trình cho trò chơi, rô bốt và điện thoại dùng quaternion, vì bốn con số lưu được một phép quay và tích của hai quaternion cho hai phép quay liên tiếp. Điện thoại của bạn cũng vậy: hệ điều hành cung cấp hướng của điện thoại cho các ứng dụng dưới dạng một quaternion, tính từ gia tốc kế, con quay hồi chuyển và từ kế.

## Các sách khác

Feynman, Leighton và Sands [@feynman1963, Chapter 11] giới thiệu vectơ bằng tính đối xứng của các định luật vật lí khi quay các trục, và [@feynman1963, Chapter 22] trình bày công thức Euler như "viên ngọc của chúng ta". Crowe [@crowe1967] viết lịch sử của giải tích vectơ. Wilson [@wilson1901], sau hơn một thế kỉ, vẫn là một giáo trình nhập môn tốt về vectơ. Staacks và các đồng nghiệp [@staacks2018] mô tả phyphox, ứng dụng của bài thực hành.
